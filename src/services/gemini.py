# Gemini Service for Lyrics Processing
#
# Provides AI-powered Khmer language processing including:
# - Romanization of Khmer text to Latin script
# - Translation to English with cultural context
# - Vocabulary extraction with definitions
# - Semantic embeddings for search
#
# Reference: AGENTS.md, backend/src/services/ patterns

import json
import logging
import os
import time
from typing import Any

from google import genai

logger = logging.getLogger(__name__)

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
GEMINI_EMBEDDING_MODEL = os.getenv("GEMINI_EMBEDDING_MODEL", "text-embedding-004")
GEMINI_MAX_RETRIES = int(os.getenv("GEMINI_MAX_RETRIES", "3"))
GEMINI_RETRY_DELAY = float(os.getenv("GEMINI_RETRY_DELAY", "1"))


class GeminiService:
    """Service for Gemini API calls with retry logic and error handling.

    Provides methods for:
    - Romanization of Khmer text
    - Translation to English
    - Vocabulary extraction
    - Semantic embeddings

    Attributes:
        client: Gemini API client instance
        model: Model name for content generation
        embedding_model: Model name for embeddings
        max_retries: Maximum retry attempts for failed requests
        retry_delay: Base delay between retries (seconds)
    """

    def __init__(self, api_key: str | None = None) -> None:
        """Initialize Gemini service with API key.

        Args:
            api_key: Gemini API key. Falls back to GEMINI_API_KEY env var.

        Raises:
            ValueError: If no API key is provided or configured.
        """
        api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not set in .env")
        self.client = genai.Client(api_key=api_key)
        self.model = GEMINI_MODEL
        self.embedding_model = GEMINI_EMBEDDING_MODEL
        self.max_retries = GEMINI_MAX_RETRIES
        self.retry_delay = GEMINI_RETRY_DELAY
        logger.info(f"GeminiService initialized with model: {self.model}")

    async def romanize(self, title_khmer: str, artist: str, lyrics_khmer: str) -> dict:
        """Romanize Khmer text to Latin script."""
        prompt = f"""You are a Khmer language expert. Romanize this song.

Title (Khmer): {title_khmer}
Artist: {artist}
Lyrics:
{lyrics_khmer}

Output JSON:
{{
    "title_roman": "romanized title",
    "artist_roman": "romanized artist", 
    "lyrics_roman": "romanized lyrics with line breaks",
    "pronunciation_notes": ["note1", "note2"],
    "confidence": 0.95
}}

Output JSON only. No markdown. Use standard Khmer romanization system."""

        return await self._call_gemini(prompt, "romanization")

    async def translate(self, title_khmer: str, artist: str, lyrics_khmer: str) -> dict:
        """Translate lyrics to English."""
        prompt = f"""You are a Khmer cultural consultant. Translate this song.

Title: {title_khmer}
Artist: {artist}
Lyrics:
{lyrics_khmer}

Output JSON:
{{
    "lyrics_english": "translated lyrics with line breaks",
    "cultural_notes": ["note1", "note2"],
    "translation_notes": "context about choices made",
    "confidence": 0.92
}}

Output JSON only. No markdown. Preserve emotional meaning."""

        return await self._call_gemini(prompt, "translation")

    async def extract_vocab(self, lyrics_khmer: str, lyrics_roman: str) -> dict:
        """Extract vocabulary in order of appearance."""
        prompt = f"""You are a Khmer language teacher. Extract vocabulary in ORDER OF APPEARANCE.

Lyrics (Romanized):
{lyrics_roman}

Lyrics (Khmer):
{lyrics_khmer}

Extract ALL unique words in order. For each word provide:
- Khmer spelling
- Romanization
- English definition
- Part of speech
- Usage context in this song

Output JSON:
{{
    "vocabulary": [
        {{
            "order_index": 1,
            "word_km": "khmer word",
            "romanization": "pronunciation",
            "definition": "english meaning",
            "part_of_speech": "noun/verb/adjective/etc",
            "usage_context": "how used in this song",
            "confidence": 0.95
        }}
    ],
    "total_unique": 42,
    "extraction_notes": "observations"
}}

Process EVERY word. Output JSON only. No markdown."""

        return await self._call_gemini(prompt, "vocabulary")

    async def generate_embeddings(self, text: str) -> list[float]:
        """Generate embeddings for semantic search."""
        # Note: Requires embedding-capable model
        try:
            response = self.client.models.embed_content(
                model="text-embedding-004", content=text
            )
            return response.embedding
        except Exception as e:
            logger.error(f"Embedding generation failed: {e}")
            return []

    async def _call_gemini(self, prompt: str, task_type: str) -> dict[str, Any]:
        """Internal method to call Gemini API with retry logic.

        Args:
            prompt: The prompt to send to Gemini.
            task_type: Type of task (romanization, translation, vocabulary).

        Returns:
            Dict containing result or error information.

        Note:
            Includes retry logic with exponential backoff.
            Handles JSON parsing errors and API failures.
        """
        start_time = time.time()
        last_error: Exception | None = None

        for attempt in range(self.max_retries):
            try:
                response = self.client.models.generate_content(
                    model=self.model, contents=prompt
                )

                if not response.text:
                    raise ValueError("Empty response from Gemini API")

                duration_ms = int((time.time() - start_time) * 1000)

                result = self._parse_response(response.text)
                result["processing_duration_ms"] = duration_ms
                result["task_type"] = task_type
                result["attempt"] = attempt + 1

                logger.info(
                    f"Gemini {task_type} completed in {duration_ms}ms "
                    f"(attempt {attempt + 1}/{self.max_retries})"
                )
                return result

            except json.JSONDecodeError as e:
                last_error = e
                logger.warning(
                    f"JSON parse error for {task_type} (attempt {attempt + 1}): {e}"
                )
                if attempt < self.max_retries - 1:
                    sleep_time = self.retry_delay * (2**attempt)
                    time.sleep(sleep_time)

            except Exception as e:
                last_error = e
                logger.warning(
                    f"API call failed for {task_type} (attempt {attempt + 1}): {e}"
                )
                if attempt < self.max_retries - 1:
                    sleep_time = self.retry_delay * (2**attempt)
                    time.sleep(sleep_time)

        duration_ms = int((time.time() - start_time) * 1000)
        error_msg = str(last_error) if last_error else "Unknown error"

        logger.error(
            f"All {self.max_retries} retries failed for {task_type}: {error_msg}"
        )

        return {
            "error": error_msg,
            "task_type": task_type,
            "processing_duration_ms": duration_ms,
            "retries": self.max_retries,
            "success": False,
        }

    def _parse_response(self, text: str) -> dict:
        """Parse JSON from Gemini response."""
        # Try direct parse first
        try:
            return json.loads(text)
        except json.JSONDecodeError:
            pass

        # Try cleaning markdown
        cleaned = text.strip()
        if cleaned.startswith("```json"):
            cleaned = cleaned[7:]
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3]
        cleaned = cleaned.strip()

        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            # Return as-is with error
            return {
                "raw_response": text,
                "parse_error": "Could not parse JSON",
                "text_preview": text[:500],
            }


class GeminiPromptTemplates:
    """Reusable prompt templates for Gemini calls."""

    ROMANIZATION = """
You are a Khmer language expert. Romanize this song.

Title (Khmer): {{title_khmer}}
Artist: {{artist}}
Lyrics:
{{lyrics_khmer}}

Output JSON:
{
    "title_roman": "romanized title",
    "artist_roman": "romanized artist", 
    "lyrics_roman": "romanized lyrics with line breaks",
    "pronunciation_notes": ["note1", "note2"],
    "confidence": 0.95
}

Output JSON only. No markdown. Use standard Khmer romanization system.
"""

    TRANSLATION = """
You are a Khmer cultural consultant. Translate this song.

Title: {{title_khmer}}
Artist: {{artist}}
Lyrics:
{{lyrics_khmer}}

Output JSON:
{
    "lyrics_english": "translated lyrics with line breaks",
    "cultural_notes": ["note1", "note2"],
    "translation_notes": "context about choices made",
    "confidence": 0.92
}

Output JSON only. No markdown. Preserve emotional meaning.
"""

    VOCABULARY = """
You are a Khmer language teacher. Extract vocabulary in ORDER OF APPEARANCE.

Lyrics (Romanized):
{{lyrics_roman}}

Lyrics (Khmer):
{{lyrics_khmer}}

Extract ALL unique words in order. Output JSON:
{
    "vocabulary": [
        {
            "order_index": 1,
            "word_km": "khmer word",
            "romanization": "pronunciation",
            "definition": "english meaning",
            "part_of_speech": "noun/verb/adjective/etc",
            "usage_context": "how used in this song",
            "confidence": 0.95
        }
    ],
    "total_unique": 42,
    "extraction_notes": "observations"
}

Process EVERY word. Output JSON only.
"""


# Singleton instance
_gemini_service: GeminiService | None = None


def get_gemini_service() -> GeminiService:
    """Get or create Gemini service instance."""
    global _gemini_service
    if _gemini_service is None:
        _gemini_service = GeminiService()
    return _gemini_service


def reset_gemini_service():
    """Reset the singleton instance (for testing)."""
    global _gemini_service
    _gemini_service = None
