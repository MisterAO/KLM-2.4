"""
User Pydantic Models

Defines request/response models for authentication and user API endpoints.
"""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    """Base user model with common attributes."""

    email: EmailStr = Field(..., description="User email address")
    full_name: str | None = Field(None, max_length=255, description="User's full name")
    avatar_url: str | None = Field(None, description="URL to user avatar image")
    native_language: str | None = Field(
        None, max_length=10, description="ISO language code"
    )
    target_language: str | None = Field(
        None, max_length=10, description="ISO language code"
    )


class UserCreate(UserBase):
    """Model for creating a new user (registration)."""

    password: str = Field(
        ..., min_length=8, max_length=128, description="User password"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "email": "alex@example.com",
                "full_name": "Alexander Oung",
                "password": "securepassword123",
                "native_language": "en",
                "target_language": "km",
            }
        }


class UserLogin(BaseModel):
    """Model for user login."""

    email: EmailStr = Field(..., description="User email address")
    password: str = Field(..., description="User password")

    class Config:
        json_schema_extra = {
            "example": {
                "email": "alex@example.com",
                "password": "securepassword123",
            }
        }


class UserUpdate(BaseModel):
    """Model for updating user profile."""

    full_name: str | None = Field(None, max_length=255)
    avatar_url: str | None = None
    native_language: str | None = Field(None, max_length=10)
    target_language: str | None = Field(None, max_length=10)


class UserResponse(UserBase):
    """Model for user API response (includes database fields)."""

    id: UUID = Field(..., description="Unique user identifier")
    is_active: bool = Field(default=True, description="Whether user account is active")
    is_admin: bool = Field(
        default=False, description="Whether user has admin privileges"
    )
    songs_completed: int = Field(
        default=0, ge=0, description="Number of songs completed"
    )
    total_points: int = Field(default=0, ge=0, description="Total learning points")
    streak_days: int = Field(default=0, ge=0, description="Current learning streak")
    created_at: datetime | None = Field(
        None, description="When user account was created"
    )
    updated_at: datetime | None = Field(None, description="When user was last updated")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": "123e4567-e89b-12d3-a456-426614174000",
                "email": "alex@example.com",
                "full_name": "Alexander Oung",
                "is_active": True,
                "is_admin": False,
                "songs_completed": 5,
                "total_points": 150,
                "streak_days": 3,
                "created_at": "2026-02-11T10:00:00Z",
                "updated_at": "2026-02-11T10:00:00Z",
            }
        }


class TokenResponse(BaseModel):
    """Model for authentication token response."""

    access_token: str = Field(..., description="JWT access token")
    refresh_token: str | None = Field(None, description="JWT refresh token")
    token_type: str = Field(default="bearer", description="Token type")
    expires_in: int = Field(..., description="Token expiration time in seconds")

    class Config:
        json_schema_extra = {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "expires_in": 3600,
            }
        }


class RefreshTokenRequest(BaseModel):
    """Model for refresh token request."""

    refresh_token: str = Field(..., description="JWT refresh token")


class MessageResponse(BaseModel):
    """Generic message response model."""

    message: str = Field(..., description="Response message")

    class Config:
        json_schema_extra = {
            "example": {
                "message": "User registered successfully",
            }
        }
