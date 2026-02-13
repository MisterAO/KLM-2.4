"""
ChromaDB Vector Memory Store
Long-term memory with semantic search
"""

from typing import Any

import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

from .schemas import AgentMemory, MemoryEntry, MemoryStore, generate_memory_id


class ChromaMemoryStore(MemoryStore):
    """ChromaDB-based vector memory for long-term storage"""

    def __init__(
        self,
        persist_directory: str = "./chroma_db",
        embedding_model: str = "all-MiniLM-L6-v2",
    ):
        self.persist_directory = persist_directory

        # Initialize ChromaDB
        self.client = chromadb.Client(
            Settings(persist_directory=persist_directory, anonymized_telemetry=False)
        )

        # Get or create collections for each memory type
        self.collections = {}
        for memory_type in ["long_term", "episodic"]:
            self.collections[memory_type] = self.client.get_or_create_collection(
                name=f"mars_{memory_type}", metadata={"hnsw:space": "cosine"}
            )

        # Initialize embedding model
        self.embedding_model = SentenceTransformer(embedding_model)

        # Agent memory collection
        self.agent_collection = self.client.get_or_create_collection(
            name="mars_agents", metadata={"hnsw:space": "cosine"}
        )

    async def store(self, entry: MemoryEntry) -> str:
        """Store a memory entry with embeddings"""
        memory_id = generate_memory_id(entry.content, entry.timestamp)

        # Generate embedding
        embedding = self.embedding_model.encode(entry.content).tolist()

        # Get appropriate collection
        collection = self.collections.get(entry.memory_type)
        if not collection:
            raise ValueError(f"Unknown memory type: {entry.memory_type}")

        # Store in ChromaDB
        collection.add(
            ids=[memory_id],
            embeddings=[embedding],
            metadatas=[
                {
                    "agent_id": entry.agent_id,
                    "timestamp": entry.timestamp.isoformat(),
                    "memory_type": entry.memory_type,
                    **entry.metadata,
                }
            ],
            documents=[entry.content],
        )

        entry.embedding_id = memory_id
        return memory_id

    async def retrieve(
        self,
        query: str,
        agent_id: str | None = None,
        memory_type: str | None = None,
        limit: int = 10,
    ) -> list[MemoryEntry]:
        """Retrieve relevant memories using semantic search"""
        # Generate query embedding
        query_embedding = self.embedding_model.encode(query).tolist()

        results = []

        # Search in specified or all collections
        collections_to_search = (
            [memory_type] if memory_type else self.collections.keys()
        )

        for mem_type in collections_to_search:
            collection = self.collections.get(mem_type)
            if not collection:
                continue

            # Build where clause
            where_clause = {}
            if agent_id:
                where_clause["agent_id"] = agent_id

            # Query ChromaDB
            query_results = collection.query(
                query_embeddings=[query_embedding],
                n_results=min(limit, 10),
                where=where_clause if where_clause else None,
            )

            # Convert to MemoryEntry objects
            for i, doc in enumerate(query_results["documents"][0]):
                metadata = query_results["metadatas"][0][i]
                entry = MemoryEntry(
                    content=doc,
                    memory_type=mem_type,
                    agent_id=metadata["agent_id"],
                    timestamp=__import__("datetime").datetime.fromisoformat(
                        metadata["timestamp"]
                    ),
                    metadata={
                        k: v
                        for k, v in metadata.items()
                        if k not in ["agent_id", "timestamp", "memory_type"]
                    },
                    embedding_id=query_results["ids"][0][i],
                )
                results.append(entry)

        # Sort by relevance (distance) and return top results
        results.sort(key=lambda x: x.timestamp, reverse=True)
        return results[:limit]

    async def get_agent_memory(self, agent_id: str) -> AgentMemory | None:
        """Get complete memory state for an agent"""
        try:
            result = self.agent_collection.get(
                ids=[agent_id], include=["metadatas", "documents"]
            )

            if result["metadatas"]:
                metadata = result["metadatas"][0]
                return AgentMemory.from_dict(metadata)
            return None
        except Exception:
            return None

    async def update_agent_memory(self, memory: AgentMemory) -> bool:
        """Update agent memory state"""
        try:
            # Delete existing if present
            try:
                self.agent_collection.delete(ids=[memory.agent_id])
            except:
                pass

            # Store updated memory
            self.agent_collection.add(
                ids=[memory.agent_id],
                metadatas=[memory.to_dict()],
                documents=[f"Agent {memory.agent_name} memory state"],
            )
            return True
        except Exception as e:
            print(f"Error updating agent memory: {e}")
            return False

    async def delete(self, memory_id: str, memory_type: str = "long_term") -> bool:
        """Delete a memory entry"""
        try:
            collection = self.collections.get(memory_type)
            if collection:
                collection.delete(ids=[memory_id])
                return True
            return False
        except Exception:
            return False

    async def search_by_pattern(
        self, pattern: str, agent_id: str | None = None, limit: int = 20
    ) -> list[dict[str, Any]]:
        """Search for patterns in memory"""
        # This is useful for finding similar past decisions
        return await self.retrieve(pattern, agent_id, limit=limit)

    async def get_recent_memories(
        self, agent_id: str, hours: int = 24, memory_type: str | None = None
    ) -> list[MemoryEntry]:
        """Get recent memories for an agent"""
        from datetime import datetime, timedelta

        cutoff = datetime.now() - timedelta(hours=hours)

        results = []
        collections_to_search = (
            [memory_type] if memory_type else self.collections.keys()
        )

        for mem_type in collections_to_search:
            collection = self.collections.get(mem_type)
            if not collection:
                continue

            # Get all entries for agent
            all_results = collection.get(where={"agent_id": agent_id})

            for i, metadata in enumerate(all_results["metadatas"]):
                timestamp = datetime.fromisoformat(metadata["timestamp"])
                if timestamp >= cutoff:
                    entry = MemoryEntry(
                        content=all_results["documents"][i],
                        memory_type=mem_type,
                        agent_id=agent_id,
                        timestamp=timestamp,
                        metadata={
                            k: v
                            for k, v in metadata.items()
                            if k not in ["agent_id", "timestamp", "memory_type"]
                        },
                        embedding_id=all_results["ids"][i],
                    )
                    results.append(entry)

        results.sort(key=lambda x: x.timestamp, reverse=True)
        return results
