"""
Project Document Indexer
Vectorizes all project documentation for semantic search
This is the "Project Brain" that makes MARS self-discoverable
Uses lightweight vector store (NumPy + JSON) for Python 3.14+ compatibility
"""

import hashlib
import json
from pathlib import Path
from typing import Any

from .lightweight_store import MARSVectorStore


class ProjectDocument:
    """Represents a document in the project"""

    def __init__(
        self,
        filepath: str,
        content: str,
        doc_type: str,
        metadata: dict | None = None,
    ):
        self.filepath = filepath
        self.content = content
        self.doc_type = doc_type
        self.metadata = metadata or {}
        self.chunk_id = None

    def to_dict(self) -> dict:
        return {
            "filepath": self.filepath,
            "content": self.content[:1000],
            "doc_type": self.doc_type,
            "metadata": self.metadata,
            "chunk_id": self.chunk_id,
        }


class DocumentChunk:
    """A chunk of a document with context"""

    def __init__(
        self,
        content: str,
        source_doc: ProjectDocument,
        chunk_index: int,
        total_chunks: int,
    ):
        self.content = content
        self.source_doc = source_doc
        self.chunk_index = chunk_index
        self.total_chunks = total_chunks
        self.chunk_id = self._generate_id()

    def _generate_id(self) -> str:
        data = f"{self.source_doc.filepath}{self.chunk_index}{self.content[:100]}"
        return hashlib.sha256(data.encode()).hexdigest()[:16]


class ProjectBrain:
    """
    The project's semantic memory - indexes all documentation
    Allows agents to query: "What was the decision about X?"
    Uses lightweight vector store (NumPy + JSON) for compatibility
    """

    def __init__(
        self, project_root: str = None, persist_directory: str = "./mars_vectors"
    ):
        # Find project root
        if project_root is None:
            self.project_root = self._find_project_root()
        else:
            self.project_root = Path(project_root)

        # Initialize lightweight vector store
        self.vector_store = MARSVectorStore(persist_directory)

        # Index status tracking
        self.index_status_file = Path(persist_directory) / "index_status.json"
        self.indexed_files = self._load_index_status()

        print(f"Project Brain initialized at: {self.project_root}")

    def _find_project_root(self) -> Path:
        """Find the project root by looking for AGENTS.md"""
        current = Path(__file__).resolve()
        for _ in range(10):
            if (current / "AGENTS.md").exists() or (current / ".git").exists():
                return current
            current = current.parent
        return Path.cwd()

    def _load_index_status(self) -> dict:
        """Load which files have been indexed"""
        if self.index_status_file.exists():
            with open(self.index_status_file) as f:
                return json.load(f)
        return {}

    def _save_index_status(self):
        """Save index status"""
        self.index_status_file.parent.mkdir(parents=True, exist_ok=True)
        with open(self.index_status_file, "w") as f:
            json.dump(self.indexed_files, f, indent=2)

    def _chunk_document(
        self, content: str, chunk_size: int = 1000, overlap: int = 100
    ) -> list[str]:
        """Split document into overlapping chunks"""
        chunks = []
        start = 0

        while start < len(content):
            end = start + chunk_size
            chunk = content[start:end]
            chunks.append(chunk)
            start = end - overlap

        return chunks

    def _get_doc_type(self, filepath: Path) -> str:
        """Determine document type from path"""
        path_str = str(filepath).lower()

        if "40-sops/agents" in path_str or "agent-" in path_str:
            return "sops"
        elif "80-sessions" in path_str:
            return "sessions"
        elif "decision" in path_str or "decisions" in path_str:
            return "decisions"
        elif "playbook" in path_str or "roadmap" in path_str:
            return "playbooks"
        elif "60-resources" in path_str or "70-training" in path_str:
            return "documentation"
        elif filepath.suffix in [".py", ".js", ".ts"]:
            return "code"
        else:
            return "documentation"

    def _should_index(self, filepath: Path) -> bool:
        """Determine if file should be indexed"""
        skip_patterns = [
            "__pycache__",
            ".git",
            "node_modules",
            "venv",
            ".env",
            ".png",
            ".jpg",
            ".jpeg",
            ".gif",
            ".ico",
            ".svg",
            ".woff",
            ".woff2",
            ".ttf",
            ".eot",
            ".db",
            ".sqlite",
            "package-lock.json",
            "yarn.lock",
            "Pipfile.lock",
        ]

        path_str = str(filepath).lower()
        for pattern in skip_patterns:
            if pattern in path_str:
                return False

        allowed_exts = [".md", ".txt", ".py", ".js", ".ts", ".json", ".yml", ".yaml"]
        if filepath.suffix.lower() not in allowed_exts:
            return False

        return True

    def _get_file_hash(self, filepath: Path) -> str:
        """Get hash of file for change detection"""
        try:
            with open(filepath, "rb") as f:
                return hashlib.md5(f.read()).hexdigest()
        except:
            return ""

    async def index_project(self, force_reindex: bool = False) -> int:
        """Index the entire project"""
        print(f"Indexing project at: {self.project_root}")

        files_to_index = []
        for ext in ["*.md", "*.txt", "*.py"]:
            files_to_index.extend(self.project_root.rglob(ext))

        print(f"Found {len(files_to_index)} files to process")

        indexed_count = 0
        skipped_count = 0

        for filepath in files_to_index:
            if not self._should_index(filepath):
                skipped_count += 1
                continue

            file_hash = self._get_file_hash(filepath)
            rel_path = str(filepath.relative_to(self.project_root))

            if not force_reindex and rel_path in self.indexed_files:
                if self.indexed_files[rel_path] == file_hash:
                    skipped_count += 1
                    continue

            try:
                await self._index_file(filepath)
                self.indexed_files[rel_path] = file_hash
                indexed_count += 1

                if indexed_count % 20 == 0:
                    print(f"  Indexed {indexed_count} files...")

            except Exception as e:
                print(f"  Error indexing {filepath}: {e}")

        self._save_index_status()

        print("\nIndexing complete!")
        print(f"   Indexed: {indexed_count} files")
        print(f"   Skipped: {skipped_count} files")

        return indexed_count

    async def _index_file(self, filepath: Path):
        """Index a single file"""
        try:
            with open(filepath, encoding="utf-8") as f:
                content = f.read()
        except:
            return

        if len(content) < 50:
            return

        doc_type = self._get_doc_type(filepath)
        rel_path = str(filepath.relative_to(self.project_root))

        # Chunk the document
        chunks = self._chunk_document(content)

        # Index each chunk
        for i, chunk in enumerate(chunks):
            metadata = {
                "filepath": rel_path,
                "doc_type": doc_type,
                "chunk_index": i,
                "total_chunks": len(chunks),
                "file_size": len(content),
            }

            await self.vector_store.index_document(
                filepath=rel_path, doc_type=doc_type, content=chunk, metadata=metadata
            )

    async def query(
        self, query: str, doc_types: list[str] | None = None, n_results: int = 10
    ) -> list[dict[str, Any]]:
        """
        Query the project brain

        Examples:
        - "What was the decision about authentication?"
        - "How do I implement the MARS orchestrator?"
        """
        results = await self.vector_store.search_project(query, doc_types)
        return results[:n_results]

    async def query_with_context(
        self, query: str, doc_types: list[str] | None = None
    ) -> str:
        """Query and return formatted context"""
        results = await self.query(query, doc_types, n_results=5)

        if not results:
            return "No relevant context found."

        context_parts = []
        for r in results:
            context_parts.append(
                f"From {r.get('filepath', 'unknown')} "
                f"(relevance: {r.get('similarity', 0):.2f}):\n"
                f"{r.get('content', '')[:600]}...\n"
            )

        return "\n---\n".join(context_parts)

    async def get_stats(self) -> dict[str, Any]:
        """Get indexing statistics"""
        return self.vector_store.get_stats()

    async def update_document(self, filepath: Path):
        """Update a specific document"""
        rel_path = str(filepath.relative_to(self.project_root))

        # Remove old chunks (simplified - in production, track chunk IDs)
        self.indexed_files.pop(rel_path, None)

        # Re-index
        await self._index_file(filepath)

        # Update status
        self.indexed_files[rel_path] = self._get_file_hash(filepath)
        self._save_index_status()


# Module-level convenience functions
_brain: ProjectBrain | None = None


def get_project_brain() -> ProjectBrain:
    """Get or create Project Brain singleton"""
    global _brain
    if _brain is None:
        _brain = ProjectBrain()
    return _brain


async def query_project_brain(
    query: str, doc_types: list[str] | None = None, n_results: int = 5
) -> list[dict[str, Any]]:
    """Query the project brain - use this in agents"""
    brain = get_project_brain()
    return await brain.query(query, doc_types, n_results)


async def get_context_for_task(task_description: str) -> str:
    """Get relevant project context for a task"""
    brain = get_project_brain()

    results = await brain.query(
        task_description, doc_types=["sops", "decisions", "playbooks"], n_results=5
    )

    if not results:
        return "No relevant context found."

    context_parts = []
    for r in results:
        context_parts.append(
            f"From {r.get('filepath', 'unknown')} "
            f"(relevance: {r.get('similarity', 0):.2f}):\n"
            f"{r.get('content', '')[:400]}...\n"
        )

    return "\n---\n".join(context_parts)
