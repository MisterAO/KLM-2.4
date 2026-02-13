# API Documentation Guide

> **Purpose:** How to document and understand AOKhmer API endpoints
> **Audience:** Developers working with the API
> **Last Updated:** 2026-02-11

---

## Overview

The AOKhmer API is built with FastAPI and provides endpoints for:
- **Songs:** CRUD operations for Khmer songs
- **Authentication:** User auth via Supabase
- **Lyrics Processing:** AI-powered romanization and translation

All endpoints are prefixed with `/api/v1` and documented at:
- Swagger UI: `/docs`
- ReDoc: `/redoc`

---

## Endpoint Structure

### Standard Response Format

```json
{
    "data": {...},
    "message": "Success message",
    "status": 200
}
```

### Error Response Format

```json
{
    "detail": "Error description",
    "status_code": 400,
    "type": "validation_error"
}
```

---

## Songs Endpoints

### GET /api/v1/songs

List all published songs with filtering and pagination.

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `difficulty` | int | No | Filter by difficulty level (1-5) |
| `era` | str | No | Filter by era (e.g., "1960s") |
| `genre` | str | No | Filter by music genre |
| `artist` | str | No | Search by artist name |
| `search` | str | No | Search in song title |
| `page` | int | No | Page number (default: 1) |
| `page_size` | int | No | Items per page (default: 20, max: 100) |

**Response:**

```json
{
    "data": [
        {
            "id": "uuid",
            "title": "Song Title",
            "artist": "Artist Name",
            "era": "1960s",
            "genre": "pop",
            "difficulty_level": 3,
            "is_published": true
        }
    ],
    "total": 100,
    "page": 1,
    "page_size": 20,
    "total_pages": 5
}
```

**Example:**

```bash
curl "http://localhost:8000/api/v1/songs?difficulty=3&page=1&page_size=10"
```

---

### GET /api/v1/songs/{song_id}

Get detailed information about a specific song.

**Response:** `SongResponse` model with all fields

**Errors:**
- `404` - Song not found

**Example:**

```bash
curl "http://localhost:8000/api/v1/songs/550e8400-e29b-41d4-a716-446655440000"
```

---

### POST /api/v1/songs

Create a new song (admin only).

**Request Body:** `SongCreate` model

```json
{
    "title": "Song Title",
    "artist": "Artist Name",
    "lyrics_khmer": "Khmer lyrics here...",
    "lyrics_roman": "Romanized lyrics...",
    "lyrics_english": "English translation...",
    "era": "1960s",
    "genre": "pop",
    "difficulty_level": 3,
    "vocabulary": [
        {
            "word_km": "Khmer word",
            "romanization": "pronunciation",
            "definition": "English meaning",
            "part_of_speech": "noun"
        }
    ]
}
```

**Response:** `201` - Created song

**Errors:**
- `403` - Not authorized (admin only)
- `422` - Validation error

---

## Authentication Endpoints

### POST /api/v1/auth/signup

Register a new user.

**Request Body:**

```json
{
    "email": "user@example.com",
    "password": "securepassword"
}
```

**Response:** User object with token

---

### POST /api/v1/auth/login

Login and get token.

**Request Body:**

```json
{
    "email": "user@example.com",
    "password": "securepassword"
}
```

**Response:**

```json
{
    "access_token": "jwt-token",
    "token_type": "bearer",
    "expires_in": 3600
}
```

---

### GET /api/v1/auth/me

Get current user info.

**Headers:** `Authorization: Bearer <token>`

**Response:** User object

---

## Health Endpoints

### GET /health

Health check for monitoring.

**Response:**

```json
{
    "status": "healthy",
    "service": "aokhmer-api",
    "version": "2.0.0"
}
```

---

## Testing Endpoints

### Using curl

```bash
# Health check
curl http://localhost:8000/health

# List songs with filters
curl "http://localhost:8000/api/v1/songs?difficulty=2&era=1960s"

# Get single song
curl http://localhost:8000/api/v1/songs/550e8400-e29b-41d4-a716-446655440000

# With authentication
curl -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/v1/auth/me
```

### Using httpie

```bash
# Install: pip install httpie

http GET localhost:8000/api/v1/songs
http POST localhost:8000/auth/login email=user@example.com password=pass
```

---

## OpenAPI Schema

The full OpenAPI schema is available at `/openapi.json` for:
- Auto-generating client SDKs
- Importing into API testing tools
- Generating documentation

---

## Rate Limiting

| Endpoint | Requests/Minute |
|----------|-----------------|
| GET /api/v1/songs | 60 |
| GET /api/v1/songs/{id} | 60 |
| POST /api/v1/songs | 20 |
| Auth endpoints | 20 |

---

## Related Documentation

| Document | Purpose |
|----------|---------|
| [BEST_PRACTICES.md](../training/BEST_PRACTICES.md) | Code and development best practices |
| [TROUBLESHOOTING.md](../operations/TROUBLESHOOTING.md) | Common issues and solutions |
| [07-TIPS_TRICKS.md](../../../../60-Resources/PLAYBOOK/07-TIPS_TRICKS.md) | FastAPI tips and patterns |

---

*Last Updated: 2026-02-11*
*Part of KLM V2 Knowledge Base*
