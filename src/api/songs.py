"""
API routes for song endpoints.
"""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from src.models.song import (
    SongCreate,
    SongFilters,
    SongListResponse,
    SongResponse,
)
from src.services.song_service import SongService
from src.services.supabase import get_supabase_client

router = APIRouter(prefix="/songs", tags=["songs"])


def get_song_service() -> SongService:
    """Dependency to get song service with Supabase client."""
    supabase = get_supabase_client()
    return SongService(supabase)


@router.get(
    "",
    response_model=SongListResponse,
    summary="List songs",
    description="Get a paginated list of songs with optional filtering.",
    responses={
        200: {
            "description": "Successful response with paginated songs",
            "model": SongListResponse,
        }
    },
)
async def list_songs(
    difficulty: int | None = Query(
        None, ge=1, le=5, description="Filter by difficulty level (1-5)"
    ),
    era: str | None = Query(None, description="Filter by era (e.g., '1960s')"),
    genre: str | None = Query(None, description="Filter by genre"),
    artist: str | None = Query(None, description="Search by artist name"),
    search: str | None = Query(None, description="Search in title"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    service: SongService = Depends(get_song_service),
) -> SongListResponse:
    """List all published songs with filtering and pagination.

    Args:
        difficulty: Filter by difficulty level (1-5)
        era: Filter by era (e.g., "1960s", "Golden Age")
        genre: Filter by music genre
        artist: Search by artist name (partial match)
        search: Search in song title (partial match)
        page: Page number (1-based)
        page_size: Number of items per page (max 100)
        service: Injected song service

    Returns:
        SongListResponse: Paginated list of songs
    """
    filters = SongFilters(
        difficulty_level=difficulty,
        era=era,
        genre=genre,
        artist=artist,
        search=search,
        is_published=True,
    )

    return await service.get_songs(filters, page=page, page_size=page_size)


@router.get(
    "/{song_id}",
    response_model=SongResponse,
    summary="Get song by ID",
    description="Get detailed information about a specific song.",
    responses={
        200: {
            "description": "Song found",
            "model": SongResponse,
        },
        404: {
            "description": "Song not found",
        },
    },
)
async def get_song(
    song_id: UUID,
    service: SongService = Depends(get_song_service),
) -> SongResponse:
    """Get a single song by its ID.

    Args:
        song_id: UUID of the song
        service: Injected song service

    Returns:
        SongResponse: Song details

    Raises:
        HTTPException: 404 if song not found
    """
    song = await service.get_song_by_id(song_id)

    if not song:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Song with ID {song_id} not found",
        )

    return song


@router.post(
    "",
    response_model=SongResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create song",
    description="Create a new song (admin only).",
    responses={
        201: {
            "description": "Song created successfully",
            "model": SongResponse,
        },
        403: {
            "description": "Not authorized (admin only)",
        },
    },
)
async def create_song(
    song: SongCreate,
    service: SongService = Depends(get_song_service),
) -> SongResponse:
    """Create a new song.

    Note: This endpoint requires admin privileges (enforced by RLS).

    Args:
        song: Song creation data
        service: Injected song service

    Returns:
        SongResponse: Created song
    """
    # Note: Actual admin check is done by Supabase RLS policies
    # We rely on the database to enforce permissions
    return await service.create_song(song)
