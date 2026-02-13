"""
Lightweight Vector Store for MARS
Works with Python 3.14+ without ChromaDB compatibility issues
Uses NumPy for vector storage and similarity search
"""

import hashlib
import json
from datetime import datetime
from pathlib import Path
from typing import Any

import numpy as np
from sentence_transformers import SentenceTransformer


class LightweightVectorStore:
    """
    Simple vector store using NumPy + JSON

    Stores:
    - vectors: .npy files (embeddings)
    - metadata: .json files (content + metadata)
    - index: .json (id mapping)
    """

    def __init__(self, persist_directory: str = "./mars_vectors"):
        self.persist_dir = Path(persist_directory)
        self.persist_dir.mkdir(parents=True, exist_ok=True)

        # Vectors storage
        self.vectors_dir = self.persist_dir / "vectors"
        self.vectors_dir.mkdir(exist_ok=True)

        # Metadata storage
        self.metadata_dir = self.persist_dir / "metadata"
        self.metadata_dir.mkdir(exist_ok=True)

        # Index file
        self.index_file = self.persist_dir / "index.json"
        self.index = self._load_index()

        # Embedding model
        print("Loading embedding model...")
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        print("Embedding model ready.")

        # Collection names
        self.collections: dict[str, dict] = {}

    def _load_index(self) -> dict:
        """Load or create index"""
        if self.index_file.exists():
            with open(self.index_file) as f:
                return json.load(f)
        return {"memories": {}, "collections": {}}

    def _save_index(self):
        """Save index"""
        with open(self.index_file, "w") as f:
            json.dump(self.index, f, indent=2)

    def create_collection(self, name: str):
        """Create a new collection"""
        self.collections[name] = {"name": name, "ids": [], "count": 0}
        if name not in self.index["collections"]:
            self.index["collections"][name] = self.collections[name]
            self._save_index()

    async def add(
        self,
        collection: str,
        content: str,
        metadata: dict | None = None,
        agent_id: str | None = None,
    ) -> str:
        """Add a document to collection"""
        # Generate ID
        timestamp = datetime.now().isoformat()
        data = f"{content}{timestamp}"
        memory_id = hashlib.sha256(data.encode()).hexdigest()[:16]

        # Generate embedding
        embedding = self.model.encode(content).astype(np.float32)

        # Save vector
        vector_path = self.vectors_dir / f"{memory_id}.npy"
        np.save(vector_path, embedding)

        # Save metadata
        meta = {
            "id": memory_id,
            "content": content,
            "content_preview": content[:500],
            "collection": collection,
            "agent_id": agent_id or "",
            "timestamp": timestamp,
            "metadata": metadata or {},
        }

        meta_path = self.metadata_dir / f"{memory_id}.json"
        with open(meta_path, "w") as f:
            json.dump(meta, f, indent=2)

        # Update index
        if "memories" not in self.index:
            self.index["memories"] = {}
        self.index["memories"][memory_id] = {
            "vector_path": str(vector_path),
            "metadata_path": str(meta_path),
            "collection": collection,
        }

        if collection not in self.index["collections"]:
            self.create_collection(collection)

        self.index["collections"][collection]["ids"].append(memory_id)
        self.index["collections"][collection]["count"] += 1
        self._save_index()

        return memory_id

    async def search(
        self, collection: str, query: str, limit: int = 10
    ) -> list[dict[str, Any]]:
        """Search collection with query"""
        if collection not in self.index["collections"]:
            return []

        # Generate query embedding
        query_embedding = self.model.encode(query).astype(np.float32)

        # Compare with all vectors
        results = []

        collection_data = self.index["collections"].get(collection, {})
        for memory_id in collection_data.get("ids", []):
            memory_info = self.index["memories"].get(memory_id)
            if not memory_info:
                continue

            # Load vector
            vector_path = memory_info["vector_path"]
            if not Path(vector_path).exists():
                continue

            doc_embedding = np.load(vector_path)

            # Calculate cosine similarity
            similarity = np.dot(query_embedding, doc_embedding) / (
                np.linalg.norm(query_embedding) * np.linalg.norm(doc_embedding) + 1e-8
            )

            # Load metadata
            meta_path = memory_info["metadata_path"]
            if Path(meta_path).exists():
                with open(meta_path) as f:
                    metadata = json.load(f)

                results.append(
                    {
                        "id": memory_id,
                        "content": metadata["content"],
                        "content_preview": metadata["content_preview"],
                        "similarity": float(similarity),
                        "metadata": metadata.get("metadata", {}),
                        "agent_id": metadata.get("agent_id", ""),
                        "timestamp": metadata.get("timestamp", ""),
                    }
                )

        # Sort by similarity
        results.sort(key=lambda x: x["similarity"], reverse=True)

        return results[:limit]

    async def search_all(self, query: str, limit: int = 10) -> dict[str, list[dict]]:
        """Search all collections"""
        query_embedding = self.model.encode(query).astype(np.float32)

        all_results = {}

        for collection_name, collection_data in self.index.get(
            "collections", {}
        ).items():
            results = []

            for memory_id in collection_data.get("ids", []):
                memory_info = self.index["memories"].get(memory_id)
                if not memory_info:
                    continue

                vector_path = memory_info["vector_path"]
                if not Path(vector_path).exists():
                    continue

                doc_embedding = np.load(vector_path)

                similarity = np.dot(query_embedding, doc_embedding) / (
                    np.linalg.norm(query_embedding) * np.linalg.norm(doc_embedding)
                    + 1e-8
                )

                meta_path = memory_info["metadata_path"]
                if Path(meta_path).exists():
                    with open(meta_path) as f:
                        metadata = json.load(f)

                    results.append(
                        {
                            "id": memory_id,
                            "content": metadata["content"],
                            "similarity": float(similarity),
                            "timestamp": metadata.get("timestamp", ""),
                        }
                    )

            results.sort(key=lambda x: x["similarity"], reverse=True)
            all_results[collection_name] = results[:limit]

        return all_results

    async def get(self, memory_id: str) -> dict | None:
        """Get a memory by ID"""
        memory_info = self.index.get("memories", {}).get(memory_id)
        if not memory_info:
            return None

        meta_path = memory_info["metadata_path"]
        if Path(meta_path).exists():
            with open(meta_path) as f:
                return json.load(f)
        return None

    async def delete(self, memory_id: str) -> bool:
        """Delete a memory"""
        memory_info = self.index.get("memories", {}).get(memory_id)
        if not memory_info:
            return False

        # Delete files
        vector_path = Path(memory_info["vector_path"])
        meta_path = Path(memory_info["metadata_path"])

        if vector_path.exists():
            vector_path.unlink()
        if meta_path.exists():
            meta_path.unlink()

        # Update index
        collection = memory_info.get("collection", "")
        if collection and collection in self.index.get("collections", {}):
            if memory_id in self.index["collections"][collection]["ids"]:
                self.index["collections"][collection]["ids"].remove(memory_id)
                self.index["collections"][collection]["count"] -= 1

        del self.index["memories"][memory_id]
        self._save_index()

        return True

    def get_stats(self) -> dict:
        """Get store statistics"""
        stats = {
            "total_memories": len(self.index.get("memories", {})),
            "collections": {},
        }

        for name, data in self.index.get("collections", {}).items():
            stats["collections"][name] = {"count": data.get("count", 0)}

        return stats


class MARSVectorStore(LightweightVectorStore):
    """MARS-specific vector store with pre-defined collections"""

    COLLECTIONS = [
        "sops",
        "sessions",
        "decisions",
        "playbooks",
        "documentation",
        "code",
        "agent_memories",
    ]

    def __init__(self, persist_directory: str = "./mars_vectors"):
        super().__init__(persist_directory)

        # Create default collections
        for coll in self.COLLECTIONS:
            self.create_collection(coll)

    async def index_document(
        self,
        filepath: str,
        doc_type: str,
        content: str,
        metadata: dict | None = None,
    ):
        """Index a document"""
        collection = doc_type if doc_type in self.COLLECTIONS else "documentation"
        meta = {"filepath": filepath, "doc_type": doc_type, **(metadata or {})}
        return await self.add(collection, content, meta)

    async def search_project(
        self, query: str, doc_types: list[str] | None = None
    ) -> list[dict]:
        """Search project documentation"""
        results = []

        collections_to_search = doc_types or self.COLLECTIONS

        for coll_name in collections_to_search:
            if coll_name in self.index.get("collections", {}):
                coll_results = await self.search(coll_name, query, limit=5)
                for r in coll_results:
                    r["collection"] = coll_name
                    results.append(r)

        # Sort by similarity
        results.sort(key=lambda x: x.get("similarity", 0), reverse=True)
        return results[:20]


# Standalone function for quick search
async def quick_search(query: str, doc_types: list[str] | None = None) -> list[dict]:
    """Quick search across project"""
    store = MARSVectorStore()
    return await store.search_project(query, doc_types)
