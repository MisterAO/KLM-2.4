# TESTING_FRAMEWORK.md

## **BUGS CAUGHT BEFORE USERS**

**SOP ID:** INF-TEST-001  
**Version:** 1.0.0  
**Classification:** CRITICAL  
**Owner:** Guardian Agent  
**Review Cycle:** Per Sprint

---

## 🎯 PURPOSE

Comprehensive testing strategy to catch bugs before they reach users.

**Success Metrics:**
- Test coverage: > 80%
- Critical path coverage: 100%
- Production bugs: < 1 per week
- Regression rate: < 2%

---

## 🚀 PHASE 1: TEST STRUCTURE

### **Step 1.1: Test Organization**

```
tests/
├── unit/                    # Unit tests
│   ├── test_models.py
│   ├── test_services.py
│   └── test_utils.py
├── integration/             # Integration tests
│   ├── test_api.py
│   ├── test_database.py
│   └── test_external.py
├── e2e/                     # End-to-end tests
│   ├── test_workflows.py
│   └── test_user_journey.py
├── performance/             # Load tests
│   └── test_load.py
└── fixtures/                # Test data
    ├── songs.json
    └── users.json
```

### **Step 1.2: Unit Tests**

```python
# tests/unit/test_models.py
import pytest
from src.models import Song, User

class TestSong:
    def test_song_creation(self):
        song = Song(
            title="Test Song",
            artist="Test Artist",
            lyrics="Test lyrics"
        )
        assert song.title == "Test Song"
        assert song.artist == "Test Artist"
    
    def test_song_validation(self):
        with pytest.raises(ValueError):
            Song(title="", artist="", lyrics="")  # Empty strings
    
    def test_song_duration_calculation(self):
        song = Song(audio_file="test.mp3")
        assert song.duration_seconds > 0

class TestUser:
    def test_password_hashing(self):
        user = User(email="test@test.com", password="secure123")
        assert user.password_hash != "secure123"
        assert user.verify_password("secure123") is True
        assert user.verify_password("wrong") is False
```

### **Step 1.3: Integration Tests**

```python
# tests/integration/test_api.py
import pytest
from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

class TestSongsAPI:
    def test_get_songs(self):
        response = client.get("/api/songs")
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_create_song(self, auth_headers):
        song_data = {
            "title": "New Song",
            "artist": "Artist",
            "lyrics": "Lyrics here"
        }
        response = client.post("/api/songs", json=song_data, headers=auth_headers)
        assert response.status_code == 201
        assert response.json()["title"] == "New Song"
    
    def test_create_song_unauthorized(self):
        song_data = {"title": "New Song"}
        response = client.post("/api/songs", json=song_data)
        assert response.status_code == 401

@pytest.fixture
def auth_headers():
    # Login and get token
    response = client.post("/api/auth/login", json={
        "email": "test@test.com",
        "password": "testpass123"
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
```

### **Step 1.4: E2E Tests**

```python
# tests/e2e/test_user_journey.py
import pytest
from playwright.sync_api import sync_playwright

def test_complete_song_creation():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        
        # Login
        page.goto("https://khmerlyricsmastery.com/login")
        page.fill("[name=email]", "admin@test.com")
        page.fill("[name=password]", "admin123")
        page.click("button[type=submit]")
        
        # Navigate to song creation
        page.click("text=Add Song")
        
        # Fill form
        page.fill("[name=title]", "E2E Test Song")
        page.fill("[name=artist]", "E2E Test Artist")
        page.fill("[name=lyrics]", "Test lyrics for E2E")
        
        # Submit
        page.click("button[type=submit]")
        
        # Verify success
        assert page.is_visible("text=Song created successfully")
        
        browser.close()
```

---

## 🚀 PHASE 2: TEST AUTOMATION

### **Step 2.1: pytest Configuration**

```ini
# pytest.ini
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short --strict-markers
markers =
    unit: Unit tests
    integration: Integration tests
    e2e: End-to-end tests
    slow: Slow tests
```

### **Step 2.2: Run Tests**

```bash
# Run all tests
pytest

# Run specific test types
pytest -m unit
pytest -m integration
pytest -m e2e

# Run with coverage
pytest --cov=src --cov-report=html

# Run in parallel
pytest -n auto

# Run failed tests only
pytest --lf
```

### **Step 2.3: Pre-commit Hooks**

```yaml
# .pre-commit-config.yaml
repos:
  - repo: local
    hooks:
      - id: pytest
        name: pytest
        entry: pytest tests/unit -v
        language: system
        types: [python]
        pass_filenames: false
        always_run: true
      
      - id: lint
        name: lint
        entry: flake8 src tests
        language: system
        types: [python]
      
      - id: type-check
        name: type-check
        entry: mypy src
        language: system
        types: [python]
```

---

## 🚀 PHASE 3: TEST DATA MANAGEMENT

```python
# tests/conftest.py
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.database import Base

# Test database
TEST_DATABASE_URL = "postgresql://test:test@localhost/test_db"

@pytest.fixture(scope="session")
def db_engine():
    engine = create_engine(TEST_DATABASE_URL)
    Base.metadata.create_all(bind=engine)
    yield engine
    Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def db_session(db_engine):
    connection = db_engine.connect()
    transaction = connection.begin()
    session = sessionmaker(bind=connection)()
    
    yield session
    
    session.close()
    transaction.rollback()
    connection.close()

@pytest.fixture
def sample_song():
    return {
        "title": "Test Song",
        "artist": "Test Artist",
        "lyrics": "Test lyrics content",
        "language": "khmer",
        "genre": "pop"
    }
```

---

**Quality is not an act, it is a habit. Test everything.**
