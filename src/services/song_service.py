"""
Song service layer - business logic for song operations.
"""

from uuid import UUID

from src.models.song import SongCreate, SongFilters, SongListResponse, SongResponse
from src.services.supabase import SupabaseHTTPClient


class SongService:
    """Service class for song operations."""

    def __init__(self, supabase: SupabaseHTTPClient):
        """Initialize with Supabase client.

        Args:
            supabase: Configured Supabase client
        """
        self.supabase = supabase
        self.table = "songs"

    async def get_songs(
        self, filters: SongFilters, page: int = 1, page_size: int = 20
    ) -> SongListResponse:
        """Get paginated list of songs with optional filtering.

        Args:
            filters: Query filters (difficulty, era, search, etc.)
            page: Page number (1-based)
            page_size: Number of items per page (max 100)

        Returns:
            SongListResponse: Paginated list of songs
        """
        # Start building query
        query = self.supabase.table(self.table).select("*", count="exact")

        # Apply filters
        if filters.difficulty_level is not None:
            query = query.eq("difficulty_level", filters.difficulty_level)

        if filters.era:
            query = query.eq("era", filters.era)

        if filters.genre:
            query = query.eq("genre", filters.genre)

        if filters.artist:
            query = query.ilike("artist", f"%{filters.artist}%")

        if filters.is_published is not None:
            query = query.eq("is_published", filters.is_published)

        if filters.search:
            # Search in title (can extend to lyrics later)
            query = query.ilike("title", f"%{filters.search}%")

        # Only show published songs to public
        query = query.eq("is_published", True)

        # Calculate offset
        offset = (page - 1) * page_size

        # Execute query with pagination
        response = await query.range(offset, offset + page_size - 1).execute()

        # Calculate pagination info
        total = response.count or 0
        pages = (total + page_size - 1) // page_size

        # Convert to Pydantic models
        songs = [SongResponse(**song) for song in response.data]

        return SongListResponse(
            items=songs, total=total, page=page, page_size=page_size, pages=pages
        )

    async def get_song_by_id(self, song_id: UUID) -> SongResponse | None:
        """Get a single song by ID.

        Args:
            song_id: UUID of the song

        Returns:
            SongResponse if found, None otherwise
        """
        response = await (
            self.supabase.table(self.table)
            .select("*")
            .eq("id", str(song_id))
            .eq("is_published", True)
            .single()
            .execute()
        )

        if not response.data:
            return None

        return SongResponse(**response.data)

    async def create_song(self, song: SongCreate) -> SongResponse:
        """Create a new song (admin only).

        Args:
            song: Song creation data

        Returns:
            SongResponse: Created song
        """
        # Convert Pydantic model to dict, excluding None values
        song_data = song.model_dump(exclude_none=True)

        # Convert HttpUrl objects to strings
        for key in ["audio_url", "video_url", "cover_art_url"]:
            if key in song_data and song_data[key] is not None:
                song_data[key] = str(song_data[key])

        response = self.supabase.table(self.table).insert(song_data).execute()

        return SongResponse(**response.data[0])
