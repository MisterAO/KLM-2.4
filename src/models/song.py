"""
Song Pydantic Models

Defines request/response models for song API endpoints.
"""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field, HttpUrl


class SongBase(BaseModel):
    """Base song model with common attributes."""

    title: str = Field(
        ..., min_length=1, max_length=255, description="Song title in English"
    )
    title_khmer: str | None = Field(
        None, max_length=255, description="Song title in Khmer script"
    )
    artist: str | None = Field(
        None, max_length=255, description="Artist name in English"
    )
    artist_khmer: str | None = Field(
        None, max_length=255, description="Artist name in Khmer"
    )
    lyrics: str | None = Field(
        None, description="Song lyrics in English/Romanized Khmer"
    )
    lyrics_khmer: str | None = Field(None, description="Song lyrics in Khmer script")
    meaning_overview: str | None = Field(
        None, description="Brief explanation of song meaning"
    )
    cultural_context: str | None = Field(
        None, description="Historical/cultural context"
    )
    era: str | None = Field(
        None, max_length=50, description="Era e.g., '1960s', 'Golden Age'"
    )
    genre: str | None = Field(None, max_length=100, description="Music genre")
    difficulty_level: int = Field(
        default=1, ge=1, le=5, description="Learning difficulty 1-5"
    )
    duration_seconds: int | None = Field(
        None, ge=0, description="Song duration in seconds"
    )


class SongCreate(SongBase):
    """Model for creating a new song."""

    audio_url: HttpUrl | None = Field(None, description="URL to audio file")
    video_url: HttpUrl | None = Field(None, description="URL to video file")
    cover_art_url: HttpUrl | None = Field(None, description="URL to cover art image")

    class Config:
        json_schema_extra = {
            "example": {
                "title": "Champa Battambang",
                "title_khmer": "ចំប៉ាបាត់ដំបង",
                "artist": "Sinn Sisamouth",
                "artist_khmer": "ស៊ីន ស៊ីសាមុត",
                "lyrics": "Champa Battambang, my beloved...",
                "lyrics_khmer": "ចំប៉ាបាត់ដំបង ស្នេហ៍ខ្ញុំ...",
                "era": "1960s",
                "genre": "Romantic",
                "difficulty_level": 2,
            }
        }


class SongUpdate(BaseModel):
    """Model for updating an existing song (all fields optional)."""

    title: str | None = Field(None, min_length=1, max_length=255)
    title_khmer: str | None = Field(None, max_length=255)
    artist: str | None = Field(None, max_length=255)
    artist_khmer: str | None = Field(None, max_length=255)
    lyrics: str | None = None
    lyrics_khmer: str | None = None
    meaning_overview: str | None = None
    cultural_context: str | None = None
    era: str | None = Field(None, max_length=50)
    genre: str | None = Field(None, max_length=100)
    difficulty_level: int | None = Field(None, ge=1, le=5)
    duration_seconds: int | None = Field(None, ge=0)
    audio_url: HttpUrl | None = None
    video_url: HttpUrl | None = None
    cover_art_url: HttpUrl | None = None
    is_published: bool | None = None


class SongResponse(SongBase):
    """Model for song API response (includes database fields)."""

    id: UUID = Field(..., description="Unique song identifier")
    audio_url: str | None = Field(None, description="URL to audio file")
    video_url: str | None = Field(None, description="URL to video file")
    cover_art_url: str | None = Field(None, description="URL to cover art")
    is_published: bool = Field(
        default=False, description="Whether song is publicly visible"
    )
    view_count: int = Field(default=0, ge=0, description="Number of times viewed")
    created_at: datetime = Field(..., description="When song was created")
    updated_at: datetime = Field(..., description="When song was last updated")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "title": "Champa Battambang",
                "title_khmer": "ចំប៉ាបាត់ដំបង",
                "artist": "Sinn Sisamouth",
                "difficulty_level": 2,
                "is_published": True,
                "view_count": 150,
                "created_at": "2026-02-11T10:00:00Z",
                "updated_at": "2026-02-11T10:00:00Z",
            }
        }


class SongListResponse(BaseModel):
    """Model for paginated song list response."""

    items: list[SongResponse] = Field(..., description="List of songs")
    total: int = Field(..., ge=0, description="Total number of songs matching query")
    page: int = Field(..., ge=1, description="Current page number")
    page_size: int = Field(..., ge=1, le=100, description="Number of items per page")
    pages: int = Field(..., ge=0, description="Total number of pages")

    class Config:
        json_schema_extra = {
            "example": {
                "items": [],
                "total": 100,
                "page": 1,
                "page_size": 20,
                "pages": 5,
            }
        }


class SongFilters(BaseModel):
    """Model for song query filters."""

    difficulty_level: int | None = Field(None, ge=1, le=5)
    era: str | None = None
    genre: str | None = None
    artist: str | None = None
    is_published: bool | None = Field(default=True)
    search: str | None = Field(None, description="Search in title/lyrics")

    class Config:
        json_schema_extra = {
            "example": {
                "difficulty_level": 2,
                "era": "1960s",
                "is_published": True,
                "search": "love",
            }
        }
