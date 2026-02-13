"""
Format parser for raw lyrics files.
"""

import csv
import hashlib
import io
import logging
import re

logger = logging.getLogger(__name__)


class FormatParser:
    """Parser for various lyric formats (.txt, .csv, mixed)."""

    SUPPORTED_EXTENSIONS = [".txt", ".csv"]

    # Header patterns for structured .txt files
    HEADER_PATTERNS = {
        "title": r"^(?:Title|Song Title|Song|Songname|Name):\s*(.+)$",
        "artist": r"^(?:Artist|Singer|Performer|By):\s*(.+)$",
        "era": r"^(?:Era|Decade|Year|Period|Year Released):\s*(.+)$",
        "lyrics": r"^(?:Lyrics|Text|Content|Chords):\s*(.+)$",
    }

    @classmethod
    def detect_and_parse(cls, content: str, filename: str) -> dict:
        """Auto-detect format and parse content."""
        ext = cls._get_extension(filename)

        if ext == "csv":
            return cls.parse_csv(content)
        else:
            return cls.parse_txt(content)

    @classmethod
    def parse_txt(cls, content: str) -> dict:
        """Parse .txt file with optional headers."""
        lines = [line.strip() for line in content.strip().split("\n") if line.strip()]

        result = {
            "title_khmer": "",
            "artist": "",
            "era": "",
            "lyrics_khmer": "",
            "original_format": "txt_unstructured",
        }

        # Check for headers
        header_matches = cls._extract_headers(lines)

        if header_matches:
            result.update(header_matches)
            result["original_format"] = "txt_header"

            # Extract lyrics (everything after lyrics header or after headers)
            lyrics_start = cls._find_lyrics_start(lines, header_matches)
            result["lyrics_khmer"] = (
                "\n".join(lines[lyrics_start:]) if lyrics_start < len(lines) else ""
            )
        else:
            # No headers - assume first line is title, rest is lyrics
            if lines:
                result["title_khmer"] = lines[0]
                result["lyrics_khmer"] = "\n".join(lines[1:]) if len(lines) > 1 else ""

        return result

    @classmethod
    def parse_csv(cls, content: str) -> dict:
        """Parse CSV with flexible headers."""
        reader = csv.DictReader(io.StringIO(content))
        rows = list(reader)

        if not rows:
            return {
                "title_khmer": "",
                "artist": "",
                "era": "",
                "lyrics_khmer": "",
                "original_format": "csv_empty",
            }

        row = rows[0]
        result = {
            "title_khmer": cls._extract_csv_field(
                row, ["title", "song_title", "title_khmer", "song", "name"]
            ),
            "artist": cls._extract_csv_field(
                row, ["artist", "singer", "artist_khmer", "performer", "by"]
            ),
            "era": cls._extract_csv_field(
                row, ["era", "year", "decade", "period", "year_released"]
            ),
            "lyrics_khmer": cls._extract_csv_field(
                row, ["lyrics", "text", "content", "lyrics_khmer", "song_lyrics"]
            ),
            "original_format": "csv",
        }

        return result

    @classmethod
    def _extract_headers(cls, lines: List[str]) -> dict:
        """Extract header fields from lines."""
        headers = {}
        lyrics_indices = []

        for i, line in enumerate(lines):
            for header_name, pattern in cls.HEADER_PATTERNS.items():
                match = re.match(pattern, line, re.IGNORECASE)
                if match:
                    value = match.group(1).strip()
                    if header_name == "lyrics":
                        lyrics_indices.append(i)
                    else:
                        headers[header_name] = value
                    break

        return headers

    @classmethod
    def _find_lyrics_start(cls, lines: List[str], headers: dict) -> int:
        """Find where lyrics actually start."""
        # If lyrics header found, return index after it
        for i, line in enumerate(lines):
            match = re.match(cls.HEADER_PATTERNS["lyrics"], line, re.IGNORECASE)
            if match:
                return i + 1

        # Otherwise, return index after last non-lyrics header
        last_header_idx = 0
        for i, line in enumerate(lines):
            for pattern in cls.HEADER_PATTERNS.values():
                if re.match(pattern, line, re.IGNORECASE):
                    last_header_idx = i

        return last_header_idx + 1

    @classmethod
    def _extract_csv_field(cls, row: dict, possible_keys: List[str]) -> str:
        """Extract field with flexible key names."""
        for key in possible_keys:
            if key in row and row[key].strip():
                return row[key].strip()
        return ""

    @classmethod
    def _get_extension(cls, filename: str) -> str:
        """Get file extension."""
        return filename.split(".")[-1].lower() if "." in filename else "txt"

    @classmethod
    def clean_text(cls, text: str) -> str:
        """Clean and normalize text."""
        # Remove extra newlines (more than 2)
        text = re.sub(r"\n{3,}", "\n\n", text)
        # Remove extra spaces
        text = re.sub(r" {2,}", " ", text)
        # Remove leading/trailing whitespace
        text = text.strip()
        return text

    @classmethod
    def compute_hash(cls, content: str) -> str:
        """Compute SHA-256 hash for duplicate detection."""
        return hashlib.sha256(content.encode("utf-8")).hexdigest()

    @classmethod
    def validate_khmer_script(cls, text: str) -> tuple[bool, int]:
        """Check if text contains Khmer script."""
        khmer_pattern = re.compile(r"[\u1780-\u17FF]+")
        matches = khmer_pattern.findall(text)
        return len(matches) > 0, len(matches)


class LyricsParserError(Exception):
    """Custom exception for parsing errors."""

    pass


def parse_lyrics_file(filepath: str) -> dict:
    """Convenience function to parse a lyrics file."""
    with open(filepath, encoding="utf-8") as f:
        content = f.read()

    filename = filepath.split("/")[-1]
    return FormatParser.detect_and_parse(content, filename)


def parse_lyrics_content(content: str, filename: str = "input.txt") -> dict:
    """Convenience function to parse lyrics content."""
    return FormatParser.detect_and_parse(content, filename)
