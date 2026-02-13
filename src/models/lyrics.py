"""
Pydantic models for raw lyrics ingestion.
"""

from datetime import datetime
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, Field


class LyricsStatus(str, Enum):
    """Lyrics processing status."""

    IMPORTED = "IMPORTED"
    PROCESSING = "PROCESSING"
    REVIEW = "REVIEW"
    LOCKED = "LOCKED"


class SourceType(str, Enum):
    """Source type for lyrics."""

    FILE = "file"
    DASHBOARD = "dashboard"
    GOOGLE_DRIVE = "google_drive"


class PartOfSpeech(str, Enum):
    """Part of speech for vocabulary."""

    NOUN = "noun"
    VERB = "verb"
    ADJECTIVE = "adjective"
    ADVERB = "adverb"
    PRONOUN = "pronoun"
    PREPOSITION = "preposition"
    CONJUNCTION = "conjunction"
    INTERJECTION = "interjection"
    OTHER = "other"


class LyricsBase(BaseModel):
    """Base model with shared fields."""

    title_khmer: str = Field(..., min_length=1, max_length=200)
    title_roman: str | None = None
    artist: str = Field(..., min_length=1, max_length=100)
    era: str | None = Field(None, max_length=20)
    lyrics_khmer: str
    lyrics_roman: str
    lyrics_english: str


class LyricsCreate(LyricsBase):
    """Model for creating new lyrics."""

    source_type: SourceType = SourceType.DASHBOARD
    source_file: str | None = None


class LyricsUpdate(BaseModel):
    """Model for updating lyrics."""

    title_khmer: str | None = Field(None, min_length=1, max_length=200)
    title_roman: str | None = None
    artist: str | None = Field(None, min_length=1, max_length=100)
    era: str | None = Field(None, max_length=20)
    lyrics_khmer: str | None = None
    lyrics_roman: str | None = None
    lyrics_english: str | None = None
    status: LyricsStatus | None = None
    review_notes: str | None = None


class LyricsResponse(BaseModel):
    """Model for API responses."""

    id: UUID
    owner_id: UUID
    source_type: str
    source_file: str | None
    content_hash: str | None
    cover_of_id: UUID | None
    gemini_model: str
    processed_at: datetime | None
    processing_duration_ms: int | None
    title_khmer: str
    title_roman: str | None
    artist: str
    era: str | None
    lyrics_khmer: str
    lyrics_roman: str
    lyrics_english: str
    lyrics_embedding: list[float] | None
    title_embedding: list[float] | None
    romanization_confidence: float | None
    translation_confidence: float | None
    vocab_confidence: float | None
    quality_score: float | None
    status: LyricsStatus
    review_notes: str | None
    is_forced_import: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
        use_enum_values = True


class LyricsListResponse(BaseModel):
    """Paginated list response."""

    items: list[LyricsResponse]
    total: int
    page: int
    page_size: int
    pages: int


class VocabularyItem(BaseModel):
    """Vocabulary item for extraction."""

    word_km: str
    romanization: str
    definition: str
    part_of_speech: str | None = None
    usage_context: str | None = None
    order_index: int
    confidence: float


class VocabularyResponse(BaseModel):
    """Vocabulary list response."""

    lyrics_id: UUID
    items: list[VocabularyItem]
    total: int


class ProcessRequest(BaseModel):
    """Request to process lyrics with Gemini."""

    romanize: bool = True
    translate: bool = True
    extract_vocab: bool = True
    generate_embeddings: bool = True


class ProcessResponse(BaseModel):
    """Response from Gemini processing."""

    lyrics_id: UUID
    romanization_confidence: float | None = None
    translation_confidence: float | None = None
    vocab_confidence: float | None = None
    vocab_count: int
    embeddings_generated: bool
    processing_duration_ms: int


class DuplicateCheckResult(BaseModel):
    """Result of duplicate check."""

    status: str  # NEW, DUPLICATE_HASH, POTENTIAL_COVER
    existing_id: UUID | None = None
    message: str | None = None


class DuplicateLogResponse(BaseModel):
    """Duplicate detection log entry."""

    id: UUID
    source_file: str
    content_hash: str
    existing_lyrics_id: UUID | None
    skipped_at: datetime
    reason: str


class CoverLinkResponse(BaseModel):
    """Response when linking cover songs."""

    original_id: UUID
    cover_id: UUID
    message: str


class ImportFromFileRequest(BaseModel):
    """Request to import lyrics from file."""

    source_file: str
    force_import: bool = False


class GeminiProcessingResult(BaseModel):
    """Result from Gemini processing."""

    title_roman: str | None = None
    artist_roman: str | None = None
    lyrics_roman: str
    lyrics_english: str
    romanization_confidence: float
    translation_confidence: float
    vocabulary: list[VocabularyItem]
    embeddings: list[float] | None = None
    processing_duration_ms: int
