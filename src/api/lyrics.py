"""
Lyrics API Endpoints for raw lyrics ingestion.
"""

import hashlib
import time
from datetime import datetime
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from src.api.dependencies import get_current_user
from src.models.lyrics import (
    DuplicateCheckResult,
    ImportFromFileRequest,
    LyricsCreate,
    LyricsListResponse,
    LyricsResponse,
    LyricsUpdate,
    ProcessRequest,
    ProcessResponse,
    VocabularyResponse,
)
from src.services.gemini import get_gemini_service
from src.services.supabase import get_supabase
from src.utils.format_parser import FormatParser

router = APIRouter(prefix="/api/v1/lyrics", tags=["Lyrics"])


@router.get("", response_model=LyricsListResponse)
async def list_lyrics(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    status: str | None = None,
    era: str | None = None,
    artist: str | None = None,
    search: str | None = None,
    current_user: dict = Depends(get_current_user),
):
    """List user's lyrics with filtering and pagination."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    # Build query
    query = (
        supabase.table("lyrics_raw").select("*", count="exact").eq("owner_id", owner_id)
    )

    if status:
        query = query.eq("status", status)
    if era:
        query = query.eq("era", era)
    if artist:
        query = query.ilike("artist", f"%{artist}%")
    if search:
        query = query.or_(f"title_khmer.ilike.%{search}%,lyrics_khmer.ilike.%{search}%")

    # Pagination
    offset = (page - 1) * page_size
    query = query.range(offset, offset + page_size - 1)
    query = query.order("created_at", desc=True)

    result = query.execute()

    items = []
    for row in result.data:
        # Convert embeddings to list if present
        row_copy = row.copy()
        if row_copy.get("lyrics_embedding"):
            row_copy["lyrics_embedding"] = list(row_copy["lyrics_embedding"])
        items.append(LyricsResponse(**row_copy))

    return LyricsListResponse(
        items=items,
        total=result.count or 0,
        page=page,
        page_size=page_size,
        pages=(result.count or 0 + page_size - 1) // page_size,
    )


@router.post("", response_model=LyricsResponse)
async def create_lyrics(
    lyrics: LyricsCreate,
    current_user: dict = Depends(get_current_user),
):
    """Create new lyrics entry."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    data = lyrics.model_dump()
    data["owner_id"] = owner_id
    data["status"] = "IMPORTED"

    # Compute content hash
    content_hash = hashlib.sha256(
        f"{lyrics.title_khmer}{lyrics.artist}{lyrics.lyrics_khmer}".encode()
    ).hexdigest()
    data["content_hash"] = content_hash

    result = supabase.table("lyrics_raw").insert(data).execute()

    return LyricsResponse(**result.data[0])


@router.get("/{lyrics_id}", response_model=LyricsResponse)
async def get_lyrics(
    lyrics_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Get single lyrics by ID."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    result = (
        supabase.table("lyrics_raw")
        .select("*")
        .eq("id", lyrics_id)
        .eq("owner_id", owner_id)
        .execute()
    )

    if not result.data:
        raise HTTPException(status_code=404, detail="Lyrics not found")

    row = result.data[0].copy()
    if row.get("lyrics_embedding"):
        row["lyrics_embedding"] = list(row["lyrics_embedding"])

    return LyricsResponse(**row)


@router.put("/{lyrics_id}", response_model=LyricsResponse)
async def update_lyrics(
    lyrics_id: str,
    lyrics: LyricsUpdate,
    current_user: dict = Depends(get_current_user),
):
    """Update lyrics."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    data = {k: v for k, v in lyrics.model_dump().items() if v is not None}
    data["updated_at"] = datetime.utcnow().isoformat()

    result = (
        supabase.table("lyrics_raw")
        .update(data)
        .eq("id", lyrics_id)
        .eq("owner_id", owner_id)
        .execute()
    )

    if not result.data:
        raise HTTPException(status_code=404, detail="Lyrics not found")

    return LyricsResponse(**result.data[0])


@router.delete("/{lyrics_id}", status_code=204)
async def delete_lyrics(
    lyrics_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Delete lyrics."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    supabase.table("lyrics_raw").delete().eq("id", lyrics_id).eq(
        "owner_id", owner_id
    ).execute()


@router.post("/{lyrics_id}/process", response_model=ProcessResponse)
async def process_lyrics(
    lyrics_id: str,
    request: ProcessRequest,
    current_user: dict = Depends(get_current_user),
):
    """Process lyrics with Gemini."""
    supabase = get_supabase()
    gemini = get_gemini_service()
    owner_id = current_user["id"]

    # Get lyrics
    result = (
        supabase.table("lyrics_raw")
        .select("*")
        .eq("id", lyrics_id)
        .eq("owner_id", owner_id)
        .execute()
    )
    if not result.data:
        raise HTTPException(status_code=404, detail="Lyrics not found")

    lyrics = result.data[0]
    total_start = time.time()

    # Update status
    supabase.table("lyrics_raw").update({"status": "PROCESSING"}).eq(
        "id", lyrics_id
    ).execute()

    # Process
    romanization_confidence = None
    translation_confidence = None
    vocab_confidence = None
    vocab_count = 0

    if request.romanize:
        roman_result = await gemini.romanize(
            lyrics["title_khmer"], lyrics["artist"], lyrics["lyrics_khmer"]
        )
        supabase.table("lyrics_raw").update(
            {
                "title_roman": roman_result.get("title_roman"),
                "artist_roman": roman_result.get("artist_roman"),
                "lyrics_roman": roman_result.get("lyrics_roman"),
                "romanization_confidence": roman_result.get("confidence"),
                "processing_duration_ms": roman_result.get("processing_duration_ms", 0),
            }
        ).eq("id", lyrics_id).execute()
        romanization_confidence = roman_result.get("confidence")

    if request.translate:
        trans_result = await gemini.translate(
            lyrics["title_khmer"], lyrics["artist"], lyrics["lyrics_khmer"]
        )
        supabase.table("lyrics_raw").update(
            {
                "lyrics_english": trans_result.get("lyrics_english"),
                "translation_confidence": trans_result.get("confidence"),
            }
        ).eq("id", lyrics_id).execute()
        translation_confidence = trans_result.get("confidence")

    if request.extract_vocab:
        vocab_result = await gemini.extract_vocab(
            lyrics["lyrics_khmer"], lyrics.get("lyrics_roman", "")
        )
        vocab_items = vocab_result.get("vocabulary", [])
        vocab_confidence = vocab_result.get("confidence", 0)
        vocab_count = len(vocab_items)

        # Insert vocabulary
        vocab_records = []
        for item in vocab_items:
            vocab_records.append(
                {
                    "lyrics_id": lyrics_id,
                    "owner_id": owner_id,
                    "word_km": item.get("word_km"),
                    "romanization": item.get("romanization"),
                    "definition": item.get("definition"),
                    "part_of_speech": item.get("part_of_speech"),
                    "usage_context": item.get("usage_context"),
                    "order_index": item.get("order_index"),
                    "gemini_confidence": item.get("confidence"),
                }
            )

        if vocab_records:
            supabase.table("lyrics_vocab").insert(vocab_records).execute()

    if request.generate_embeddings:
        text = f"{lyrics['title_khmer']}\n{lyrics['artist']}\n{lyrics['lyrics_khmer']}"
        embeddings = await gemini.generate_embeddings(text)
        if embeddings:
            supabase.table("lyrics_raw").update({"lyrics_embedding": embeddings}).eq(
                "id", lyrics_id
            ).execute()

    # Calculate quality score
    confidences = [
        c
        for c in [romanization_confidence, translation_confidence, vocab_confidence]
        if c
    ]
    quality_score = sum(confidences) / len(confidences) if confidences else 0

    # Finalize
    total_duration = int((time.time() - total_start) * 1000)

    supabase.table("lyrics_raw").update(
        {
            "status": "REVIEW",
            "processed_at": datetime.utcnow().isoformat(),
            "processing_duration_ms": total_duration,
            "vocab_confidence": vocab_confidence,
            "quality_score": quality_score,
        }
    ).eq("id", lyrics_id).execute()

    return ProcessResponse(
        lyrics_id=UUID(lyrics_id),
        romanization_confidence=romanization_confidence or 0,
        translation_confidence=translation_confidence or 0,
        vocab_confidence=vocab_confidence or 0,
        vocab_count=vocab_count,
        embeddings_generidence=request.generate_embeddings and bool(embeddings),
        processing_duration_ms=total_duration,
    )


@router.get("/{lyrics_id}/vocabulary", response_model=VocabularyResponse)
async def get_vocabulary(
    lyrics_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Get vocabulary for lyrics."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    # Verify ownership
    result = (
        supabase.table("lyrics_raw")
        .select("id")
        .eq("id", lyrics_id)
        .eq("owner_id", owner_id)
        .execute()
    )
    if not result.data:
        raise HTTPException(status_code=404, detail="Lyrics not found")

    vocab_result = (
        supabase.table("lyrics_vocab")
        .select("*")
        .eq("lyrics_id", lyrics_id)
        .order("order_index")
        .execute()
    )

    items = [
        {
            "word_km": row["word_km"],
            "romanization": row["romanization"],
            "definition": row["definition"],
            "part_of_speech": row["part_of_speech"],
            "usage_context": row["usage_context"],
            "order_index": row["order_index"],
            "confidence": row["gemini_confidence"],
        }
        for row in vocab_result.data
    ]

    return VocabularyResponse(lyrics_id=UUID(lyrics_id), items=items, total=len(items))


@router.post("/check-duplicate")
async def check_duplicate(
    title_khmer: str,
    artist: str,
    content: str,
    current_user: dict = Depends(get_current_user),
):
    """Check for duplicate lyrics."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    # Compute hash
    content_hash = hashlib.sha256(content.encode()).hexdigest()

    # Check exact hash
    hash_result = (
        supabase.table("lyrics_raw")
        .select("id,title_khmer,artist")
        .eq("content_hash", content_hash)
        .eq("owner_id", owner_id)
        .execute()
    )

    if hash_result.data:
        return DuplicateCheckResult(
            status="DUPLICATE_HASH",
            existing_id=UUID(hash_result.data[0]["id"]),
            message="Exact duplicate found",
        )

    # Check fuzzy match
    fuzzy_result = (
        supabase.table("lyrics_raw")
        .select("id,title_khmer,artist")
        .eq("owner_id", owner_id)
        .execute()
    )

    for row in fuzzy_result.data:
        if row["title_khmer"] == title_khmer and row["artist"] != artist:
            return DuplicateCheckResult(
                status="POTENTIAL_COVER",
                existing_id=UUID(row["id"]),
                message=f"Same song by different artist: {row['artist']}",
            )

    return DuplicateCheckResult(status="NEW")


@router.post("/import-file")
async def import_from_file(
    request: ImportFromFileRequest,
    current_user: dict = Depends(get_current_user),
):
    """Import lyrics from file in raw_lyrics folder."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    # Read file
    import os

    filepath = f"assets/raw_lyrics/{request.source_file}"

    if not os.path.exists(filepath):
        raise HTTPException(status_code=404, detail="File not found")

    with open(filepath, encoding="utf-8") as f:
        content = f.read()

    # Parse content
    parsed = FormatParser.detect_and_parse(content, request.source_file)

    # Compute hash
    content_hash = FormatParser.compute_hash(content)

    # Check duplicates
    if not request.force_import:
        check = (
            supabase.table("lyrics_raw")
            .select("id")
            .eq("content_hash", content_hash)
            .eq("owner_id", owner_id)
            .execute()
        )
        if check.data:
            raise HTTPException(status_code=409, detail="Duplicate file detected")

    # Create record
    data = {
        "owner_id": owner_id,
        "source_type": "file",
        "source_file": request.source_file,
        "original_content": content,
        "content_hash": content_hash,
        "title_khmer": parsed["title_khmer"],
        "artist": parsed["artist"],
        "era": parsed.get("era"),
        "lyrics_khmer": parsed["lyrics_khmer"],
        "lyrics_roman": "",
        "lyrics_english": "",
        "status": "IMPORTED",
        "is_forced_import": request.force_import,
    }

    result = supabase.table("lyrics_raw").insert(data).execute()

    return LyricsResponse(**result.data[0])


@router.post("/{lyrics_id}/force-import")
async def force_import_cover(
    lyrics_id: str,
    original_id: str,
    current_user: dict = Depends(get_current_user),
):
    """Mark lyrics as cover of original."""
    supabase = get_supabase()
    owner_id = current_user["id"]

    # Verify both exist and user owns them
    supabase.table("lyrics_raw").update(
        {"cover_of_id": original_id, "is_forced_import": True}
    ).eq("id", lyrics_id).eq("owner_id", owner_id).execute()

    return {"message": "Cover link created"}
