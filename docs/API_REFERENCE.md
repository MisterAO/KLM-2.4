# API Reference

> **Version:** 2.4.0  
> **Status:** PRODUCTION  
> **Last Updated:** 2026-02-12

---

## Context API

OpenRAG-powered context retrieval for agents.

### POST /api/v1/context/search

Search for context using OpenRAG.

**Request:**
```json
{
  "query": "IU songs about love",
  "filters": { "artist": "IU" },
  "use_query_expansion": true,
  "use_reranking": true,
  "max_results": 10
}
```

**Response:**
```json
{
  "query": "IU songs about love",
  "expanded_queries": ["IU", "songs", "love", "track", "lyric"],
  "results": [...],
  "total_found": 5,
  "elapsed_ms": 45.2,
  "reranked": true,
  "expanded": true
}
```

### POST /api/v1/context/index

Index a new document.

**Request:**
```json
{
  "content": "Lyrics content here...",
  "metadata": { "artist": "IU", "album": "Palette" },
  "document_id": "optional-custom-id"
}
```

**Response:**
```json
{
  "id": "doc_abc123",
  "status": "indexed",
  "embedding_dim": 3072
}
```

### DELETE /api/v1/context/document/{document_id}

Delete a document from the index.

**Response:**
```json
{
  "id": "doc_abc123",
  "status": "deleted"
}
```

### GET /api/v1/context/stats

Get OpenRAG statistics.

**Response:**
```json
{
  "total_documents": 1250,
  "embedding_model": "text-embedding-3-large",
  "match_threshold": 0.7,
  "match_count": 10
}
```

---

## Lyrics API

### GET /api/v1/lyrics

List all lyrics with pagination.

**Query Parameters:**
- `page` (default: 1)
- `per_page` (default: 20, max: 100)
- `artist` (filter)
- `language` (filter)

**Response:**
```json
{
  "data": [...],
  "meta": {
    "page": 1,
    "per_page": 20,
    "total": 100
  }
}
```

### POST /api/v1/lyrics

Create a new lyric.

**Request:**
```json
{
  "title": "Song Title",
  "artist": "Artist Name",
  "album": "Album Name",
  "lyrics": "Original lyrics..."
}
```

### GET /api/v1/lyrics/{id}

Get a specific lyric.

### DELETE /api/v1/lyrics/{id}

Delete a lyric.

---

## Health API

### GET /health

Check API health.

**Response:**
```json
{
  "status": "healthy",
  "version": "2.4.0",
  "timestamp": "2026-02-12T18:00:00Z"
}
```

---

## Authentication

All API endpoints (except `/health`) require authentication via Supabase.

**Headers:**
```
Authorization: Bearer <supabase_token>
```

---

## Error Codes

| Code | Description |
|------|-------------|
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Invalid token |
| 404 | Not Found - Resource doesn't exist |
| 422 | Validation Error - Invalid data |
| 500 | Internal Server Error |

---

## Rate Limiting

- 60 requests per minute per IP
- Rate limit headers included in response
