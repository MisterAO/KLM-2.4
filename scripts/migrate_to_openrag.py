#!/usr/bin/env python3
"""
OpenRAG Migration Script

Migrates lyrics data from v2.2 (ChromaDB placeholder) to v2.3 (OpenRAG + Supabase pgvector)

Usage:
    python scripts/migrate_to_openrag.py --dry-run  # Preview without changes
    python scripts/migrate_to_openrag.py            # Execute migration
"""

import argparse
import json
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

from dotenv import load_dotenv
from supabase import create_client, Client


load_dotenv()


class OpenRAGMigration:
    """Handles migration to OpenRAG v2.3"""

    def __init__(self, dry_run: bool = False):
        self.dry_run = dry_run
        self.supabase_url = os.getenv("SUPABASE_URL")
        self.supabase_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")
        self.client: Client = None

        if self.supabase_url and self.supabase_key:
            self.client = create_client(self.supabase_url, self.supabase_key)
        else:
            print(
                "ERROR: SUPABASE_URL and SUPABASE_SERVICE_ROLE_KEY must be set in .env"
            )
            sys.exit(1)

        self.stats = {
            "lyrics_migrated": 0,
            "agent_sessions_migrated": 0,
            "errors": [],
            "started_at": datetime.utcnow().isoformat(),
        }

    def run_migrations(self) -> dict[str, Any]:
        """Execute SQL migrations in order"""
        migrations_dir = (
            Path(__file__).parent.parent / "backend" / "supabase" / "migrations"
        )
        migration_files = sorted(
            [f for f in migrations_dir.glob("*.sql") if f.name.endswith(".sql")]
        )

        print(f"\n{'[DRY RUN] ' if self.dry_run else ''}Running migrations...")
        print(f"Migrations directory: {migrations_dir}")
        print(f"Found {len(migration_files)} migration files\n")

        for migration_file in migration_files:
            print(f"  Executing: {migration_file.name}")
            if self.dry_run:
                print(
                    f"    [DRY RUN] Would execute: {migration_file.read_text()[:100]}..."
                )
            else:
                try:
                    sql = migration_file.read_text()
                    self.client.rpc("exec_sql", {"query": sql}).execute()
                    print(f"    ✓ Success")
                except Exception as e:
                    error_msg = f"Failed to execute {migration_file.name}: {e}"
                    print(f"    ✗ Error: {error_msg}")
                    self.stats["errors"].append(error_msg)

        return self.stats

    def migrate_lyrics(self, source_path: str = "assets/raw_lyrics") -> dict[str, Any]:
        """Migrate lyrics from raw files to Supabase pgvector"""
        lyrics_dir = Path(source_path)

        if not lyrics_dir.exists():
            print(f"\n[INFO] Lyrics directory not found: {source_path}")
            print("Skipping lyrics migration (no source files)")
            return self.stats

        print(f"\n{'[DRY RUN] ' if self.dry_run else ''}Migrating lyrics...")
        print(f"Source directory: {lyrics_dir}")

        lyrics_files = list(lyrics_dir.glob("**/*.json")) + list(
            lyrics_dir.glob("**/*.txt")
        )

        for lyrics_file in lyrics_files:
            print(f"  Processing: {lyrics_file.name}")
            if self.dry_run:
                print(f"    [DRY RUN] Would migrate {lyrics_file}")
            else:
                try:
                    self._migrate_single_lyrics(lyrics_file)
                except Exception as e:
                    error_msg = f"Failed to migrate {lyrics_file}: {e}"
                    print(f"    ✗ Error: {error_msg}")
                    self.stats["errors"].append(error_msg)

        return self.stats

    def _migrate_single_lyrics(self, file_path: Path) -> None:
        """Migrate a single lyrics file"""
        content = file_path.read_text(encoding="utf-8")

        if file_path.suffix == ".json":
            data = json.loads(content)
            title = data.get("title", file_path.stem)
            artist = data.get("artist", "Unknown")
            lyrics_content = data.get("lyrics", content)
        else:
            title = file_path.stem
            artist = "Unknown"
            lyrics_content = content

        metadata = {
            "source": str(file_path),
            "file_name": file_path.name,
            "language": self._detect_language(lyrics_content),
        }

        doc_id = f"lyrics_{file_path.stem}"

        try:
            self.client.table("lyrics").upsert(
                {
                    "id": doc_id,
                    "title": title,
                    "artist": artist,
                    "content": lyrics_content,
                    "metadata": metadata,
                    "created_at": datetime.utcnow().isoformat(),
                }
            ).execute()
            self.stats["lyrics_migrated"] += 1
            print(f"    ✓ Migrated: {title} - {artist}")
        except Exception as e:
            raise Exception(f"Database insert failed: {e}")

    def _detect_language(self, text: str) -> str:
        """Simple language detection"""
        khmer_ranges = [(0x1780, 0x17FF), (0x19E0, 0x19FF)]
        korean_ranges = [(0xAC00, 0xD7AF), (0x1100, 0x11FF)]

        for start, end in korean_ranges:
            if any(ord(c) in range(start, end + 1) for c in text):
                return "korean"

        for start, end in khmer_ranges:
            if any(ord(c) in range(start, end + 1) for c in text):
                return "khmer"

        return "english"

    def create_search_function(self) -> dict[str, Any]:
        """Create the match_lyrics RPC function for vector search"""
        sql = """
        CREATE OR REPLACE FUNCTION match_lyrics(
            query_embedding vector(3072),
            match_threshold float,
            match_count int
        )
        RETURNS TABLE (
            id text,
            title text,
            artist text,
            content text,
            language text,
            metadata jsonb,
            similarity float
        )
        LANGUAGE plpgsql
        AS $$
        BEGIN
            RETURN QUERY
            SELECT
                l.id,
                l.title,
                l.artist,
                l.content,
                l.language,
                l.metadata,
                1 - (l.embedding <=> query_embedding) AS similarity
            FROM lyrics l
            WHERE 1 - (l.embedding <=> query_embedding) > match_threshold
            ORDER BY l.embedding <=> query_embedding
            LIMIT match_count;
        END;
        $$;
        """

        print(
            f"\n{'[DRY RUN] ' if self.dry_run else ''}Creating match_lyrics function..."
        )
        if self.dry_run:
            print(f"    [DRY RUN] Would create RPC function")
        else:
            try:
                self.client.rpc("exec_sql", {"query": sql}).execute()
                print("    ✓ Function created")
            except Exception as e:
                print(f"    ✗ Error: {e}")
                self.stats["errors"].append(f"Failed to create match_lyrics: {e}")

        return self.stats

    def generate_report(self) -> dict[str, Any]:
        """Generate migration report"""
        self.stats["completed_at"] = datetime.utcnow().isoformat()
        self.stats["duration_seconds"] = (
            datetime.fromisoformat(self.stats["completed_at"])
            - datetime.fromisoformat(self.stats["started_at"])
        ).total_seconds()

        report = {
            "migration_version": "v2.3",
            "status": "completed"
            if not self.stats["errors"]
            else "completed_with_errors",
            "stats": self.stats,
            "dry_run": self.dry_run,
        }

        report_path = (
            Path(__file__).parent.parent / "logs" / "openrag_migration_report.json"
        )
        report_path.parent.mkdir(exist_ok=True)

        if self.dry_run:
            print(f"\n[DRY RUN] Migration report preview:")
        else:
            print(f"\nMigration report saved to: {report_path}")

        print(json.dumps(report, indent=2, default=str))

        return report


def main():
    parser = argparse.ArgumentParser(description="OpenRAG v2.3 Migration Script")
    parser.add_argument(
        "--dry-run", action="store_true", help="Preview migration without changes"
    )
    parser.add_argument(
        "--source", default="assets/raw_lyrics", help="Source directory for lyrics"
    )
    parser.add_argument(
        "--skip-migrations", action="store_true", help="Skip SQL migrations"
    )
    parser.add_argument(
        "--skip-lyrics", action="store_true", help="Skip lyrics migration"
    )
    args = parser.parse_args()

    print("=" * 60)
    print("OpenRAG v2.3 Migration Script")
    print("=" * 60)
    print(f"Dry run: {args.dry_run}")

    migration = OpenRAGMigration(dry_run=args.dry_run)

    if not args.skip_migrations:
        migration.run_migrations()
        migration.create_search_function()

    if not args.skip_lyrics:
        migration.migrate_lyrics(source_path=args.source)

    migration.generate_report()

    if migration.stats["errors"]:
        print(f"\n⚠️  Migration completed with {len(migration.stats['errors'])} errors")
        sys.exit(1)
    else:
        print("\n✓ Migration completed successfully!")
        sys.exit(0)


if __name__ == "__main__":
    main()
