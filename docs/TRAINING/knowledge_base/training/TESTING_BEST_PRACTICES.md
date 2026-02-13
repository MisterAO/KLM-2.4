# Testing Best Practices

> **Purpose:** Guidelines for writing and maintaining tests in KLM V2
> **Audience:** Developers writing tests
> **Last Updated:** 2026-02-11

---

## Overview

This guide covers testing practices for the KLM V2 backend, including:
- Unit tests for API endpoints
- Service layer tests
- Mocking strategies
- Test organization

---

## Test Structure

```
backend/
├── tests/
│   ├── unit/
│   │   ├── test_api/
│   │   ├── test_services/
│   │   └── test_models/
│   ├── integration/
│   │   └── test_api/
│   ├── conftest.py
│   └── fixtures/
```

---

## Unit Tests

### API Endpoint Tests

```python
# tests/unit/test_api/test_songs.py
import pytest
from fastapi.testclient import TestClient


def test_list_songs_empty(client):
    """Test list songs when database is empty."""
    response = client.get("/api/v1/songs")
    assert response.status_code == 200
    data = response.json()
    assert data["data"] == []
    assert data["total"] == 0


def test_list_songs_with_pagination(client, sample_songs):
    """Test pagination works correctly."""
    response = client.get("/api/v1/songs?page=1&page_size=2")
    assert response.status_code == 200
    data = response.json()
    assert len(data["data"]) == 2
    assert data["page"] == 1
    assert data["page_size"] == 2


@pytest.mark.parametrize("difficulty,expected_status", [
    (1, 200),
    (3, 200),
    (5, 200),
    (0, 422),
    (6, 422),
])
def test_difficulty_validation(client, difficulty, expected_status):
    """Test difficulty level validation."""
    response = client.get(f"/api/v1/songs?difficulty={difficulty}")
    assert response.status_code == expected_status


def test_get_song_not_found(client):
    """Test 404 for non-existent song."""
    response = client.get(
        "/api/v1/songs/550e8400-e29b-41d4-a716-446655440000"
    )
    assert response.status_code == 404
```

---

### Service Layer Tests

```python
# tests/unit/test_services/test_gemini.py
import pytest
from unittest.mock import patch, MagicMock


@pytest.fixture
def mock_gemini_client():
    """Mock Gemini API client."""
    with patch("src.services.gemini.genai.Client") as mock:
        yield mock


def test_romanize_success(mock_gemini_client):
    """Test successful romanization."""
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.text = '{"title_roman": "Test", "confidence": 0.95}'
    mock_client.models.generate_content.return_value = mock_response
    mock_gemini_client.return_value = mock_client

    service = GeminiService(api_key="test-key")
    result = service.romanize(
        title_khmer=" ចន្ទន៍",
        artist="Sinn Sisamouth",
        lyrics_khmer="lyrics here"
    )

    assert result["title_roman"] == "Test"
    assert result["confidence"] == 0.95


def test_romanize_retry_on_error(mock_gemini_client):
    """Test retry logic on API failure."""
    mock_client = MagicMock()
    mock_client.models.generate_content.side_effect = [
        Exception("API error"),
        MagicMock(text='{"title_roman": "Test"}'),
    ]
    mock_gemini_client.return_value = mock_client

    service = GeminiService(api_key="test-key")
    result = service.romanize(
        title_khmer="Title",
        artist="Artist",
        lyrics_khmer="lyrics"
    )

    assert result["title_roman"] == "Test"
    assert mock_client.models.generate_content.call_count == 2
```

---

## Fixtures

```python
# tests/conftest.py
import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.services.supabase import get_supabase_client
from unittest.mock import MagicMock


@pytest.fixture
def mock_supabase():
    """Create mock Supabase client."""
    mock = MagicMock()
    mock.table.return_value.select.return_value.execute.return_value.data = []
    return mock


@pytest.fixture
def client(mock_supabase):
    """Create test client with mocked dependencies."""
    def override_supabase():
        return mock_supabase

    app.dependency_overrides[get_supabase_client] = override_supabase

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def sample_songs():
    """Sample songs for testing."""
    return [
        {
            "id": "550e8400-e29b-41d4-a716-446655440001",
            "title": "Song 1",
            "artist": "Artist 1",
            "difficulty_level": 2,
        },
        {
            "id": "550e8400-e29b-41d4-a716-446655440002",
            "title": "Song 2",
            "artist": "Artist 2",
            "difficulty_level": 3,
        },
    ]


@pytest.fixture
def sample_song():
    """Sample song for creation tests."""
    return {
        "title": "Test Song",
        "artist": "Test Artist",
        "lyrics_khmer": "Khmer lyrics",
        "lyrics_roman": "Romanized lyrics",
        "lyrics_english": "English translation",
        "era": "1960s",
        "genre": "pop",
        "difficulty_level": 3,
        "vocabulary": [],
    }
```

---

## Mocking External Services

### Supabase Mock

```python
from unittest.mock import MagicMock, patch


def test_create_song_with_mock(client, sample_song):
    """Test song creation with mocked Supabase."""
    mock_response = MagicMock()
    mock_response.data = [{**sample_song, "id": "new-id"}]

    with patch("src.services.supabase.get_supabase_client") as mock_get:
        mock_client = MagicMock()
        mock_client.table.return_value.insert.return_value.execute.return_value = mock_response
        mock_get.return_value = mock_client

        response = client.post("/api/v1/songs", json=sample_song)

        assert response.status_code == 201
        mock_client.table.return_value.insert.assert_called_once()
```

### Gemini Service Mock

```python
def test_lyrics_processing_with_mock():
    """Test lyrics processing with mocked Gemini."""
    from src.services.gemini import GeminiService

    mock_response = MagicMock()
    mock_response.text = json.dumps({
        "title_roman": "Test Title",
        "lyrics_roman": "Test lyrics",
        "confidence": 0.95,
    })

    with patch("src.services.gemini.genai.Client") as mock_client:
        mock_client.return_value.models.generate_content.return_value = mock_response

        service = GeminiService(api_key="test-key")
        result = service.romanize(
            title_khmer="Title",
            artist="Artist",
            lyrics_khmer="Lyrics"
        )

        assert result["title_roman"] == "Test Title"
```

---

## Running Tests

```bash
# Run all tests
pytest backend/tests

# Run with verbose output
pytest backend/tests -v

# Run specific test file
pytest backend/tests/unit/test_api/test_songs.py

# Run specific test
pytest backend/tests -k "test_list_songs"

# Run with coverage
pytest --cov=backend/src backend/tests

# Run unit tests only
pytest backend/tests/unit

# Run integration tests only
pytest backend/tests/integration
```

---

## Test Categories

### Fast Tests (Unit)
- Run in < 1 second
- No external dependencies
- Mock everything
- Use for CI pipeline

### Slow Tests (Integration)
- Test real integrations
- Require running services
- Use for pre-deployment validation

---

## Test Coverage Guidelines

| Component | Target Coverage | Notes |
|-----------|-----------------|-------|
| API Endpoints | > 90% | All paths tested |
| Service Layer | > 80% | Core logic tested |
| Models | > 90% | Validation tested |
| Utilities | > 80% | Helper functions |

---

## Common Patterns

### Testing Error Responses

```python
def test_create_song_unauthorized(client, sample_song):
    """Test 403 when not authorized."""
    response = client.post("/api/v1/songs", json=sample_song)
    assert response.status_code == 403


def test_create_song_validation_error(client):
    """Test 422 for invalid data."""
    response = client.post("/api/v1/songs", json={
        "title": "",  # Empty title
        "artist": "Artist",
    })
    assert response.status_code == 422
    errors = response.json()["detail"]
    assert any(e["loc"] == ["body", "title"] for e in errors)
```

### Testing Authentication

```python
def test_protected_endpoint_without_auth(client):
    """Test 401/403 for unauthenticated request."""
    response = client.get("/api/v1/auth/me")
    assert response.status_code in [401, 403]


def test_protected_endpoint_with_valid_token(client, auth_headers):
    """Test 200 with valid token."""
    response = client.get("/api/v1/auth/me", headers=auth_headers)
    assert response.status_code == 200


@pytest.fixture
def auth_headers():
    """Valid authentication headers."""
    return {"Authorization": "Bearer test-token"}
```

---

## Continuous Integration

```yaml
# .github/workflows/tests.yml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: |
          pip install -e ".[dev]"

      - name: Run linters
        run: |
          black --check backend/src
          ruff check backend/src
          mypy backend/src

      - name: Run tests
        run: |
          pytest backend/tests -v --cov=backend/src

      - name: Upload coverage
        uses: codecov/codecov-action@v3
```

---

## Related Documents

| Document | Purpose |
|----------|---------|
| [07-TIPS_TRICKS.md](../../../../60-Resources/PLAYBOOK/07-TIPS_TRICKS.md) | Testing tips |
| [BEST_PRACTICES.md](./BEST_PRACTICES.md) | General best practices |
| [TROUBLESHOOTING.md](../operations/TROUBLESHOOTING.md) | Debugging tests |

---

*Last Updated: 2026-02-11*
*Part of KLM V2 Knowledge Base*
