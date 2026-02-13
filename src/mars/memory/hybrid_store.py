"""
Hybrid Memory Store: Supabase + ChromaDB
Best of both worlds: Structured data in Supabase, vectors in ChromaDB
"""

import os
from datetime import datetime

from supabase import Client, create_client

from .chroma_store import ChromaMemoryStore
from .schemas import AgentMemory, MemoryEntry, MemoryStore


class HybridMemoryStore(MemoryStore):
    """
    Hybrid storage: Supabase for metadata, ChromaDB for vectors

    Architecture:
    - Supabase: agent_memory table (structured data, queryable)
    - ChromaDB: vector embeddings (semantic search)
    - They sync via embedding_id
    """

    def __init__(
        self,
        supabase_url: str = None,
        supabase_key: str = None,
        chroma_persist_dir: str = "./chroma_db",
    ):
        # Initialize Supabase
        self.supabase_url = supabase_url or os.getenv("SUPABASE_URL")
        self.supabase_key = supabase_key or os.getenv("SUPABASE_KEY")

        if self.supabase_url and self.supabase_key:
            self.supabase: Client = create_client(self.supabase_url, self.supabase_key)
            self._ensure_tables()
        else:
            self.supabase = None
            print("⚠️ Supabase not configured, using ChromaDB only")

        # Initialize ChromaDB
        self.chroma = ChromaMemoryStore(persist_directory=chroma_persist_dir)

    def _ensure_tables(self):
        """Ensure required Supabase tables exist"""
        # Note: Run the SQL in migrations/001_mars_memory.sql first
        pass

    async def store(self, entry: MemoryEntry) -> str:
        """
        Store in both Supabase and ChromaDB

        Flow:
        1. Store vector in ChromaDB (gets embedding_id)
        2. Store metadata in Supabase (with embedding_id reference)
        """
        # Store in ChromaDB first (generates embedding_id)
        embedding_id = await self.chroma.store(entry)
        entry.embedding_id = embedding_id

        # Store in Supabase if available
        if self.supabase:
            try:
                data = {
                    "embedding_id": embedding_id,
                    "agent_id": entry.agent_id,
                    "content_preview": entry.content[:500],
                    "memory_type": entry.memory_type,
                    "metadata": entry.metadata,
                    "created_at": entry.timestamp.isoformat(),
                }

                self.supabase.table("mars_memories").insert(data).execute()
            except Exception as e:
                print(f"Supabase store error: {e}")

        return embedding_id

    async def retrieve(
        self,
        query: str,
        agent_id: str | None = None,
        memory_type: str | None = None,
        limit: int = 10,
    ) -> list[MemoryEntry]:
        """
        Retrieve using ChromaDB (semantic search)
        Can filter by Supabase metadata if needed
        """
        # Use ChromaDB for semantic search
        return await self.chroma.retrieve(query, agent_id, memory_type, limit)

    async def get_agent_memory(self, agent_id: str) -> AgentMemory | None:
        """Get agent memory from Supabase (structured) + ChromaDB (vectors)"""
        # Try ChromaDB first
        memory = await self.chroma.get_agent_memory(agent_id)

        if memory and self.supabase:
            # Enrich with Supabase data
            try:
                result = (
                    self.supabase.table("mars_agents")
                    .select("*")
                    .eq("agent_id", agent_id)
                    .execute()
                )

                if result.data:
                    # Merge data
                    db_data = result.data[0]
                    memory.working_memory.update(db_data.get("working_memory", {}))
            except Exception as e:
                print(f"Supabase enrich error: {e}")

        return memory

    async def update_agent_memory(self, memory: AgentMemory) -> bool:
        """Update in both stores"""
        # Update ChromaDB
        chroma_success = await self.chroma.update_agent_memory(memory)

        # Update Supabase
        if self.supabase:
            try:
                data = {
                    "agent_id": memory.agent_id,
                    "agent_name": memory.agent_name,
                    "working_memory": memory.working_memory,
                    "last_updated": memory.last_updated.isoformat(),
                }

                # Upsert (insert or update)
                self.supabase.table("mars_agents").upsert(
                    data, on_conflict="agent_id"
                ).execute()

                return True
            except Exception as e:
                print(f"Supabase update error: {e}")
                return chroma_success

        return chroma_success

    async def query_by_metadata(
        self,
        agent_id: str | None = None,
        memory_type: str | None = None,
        date_from: datetime | None = None,
        date_to: datetime | None = None,
        limit: int = 50,
    ) -> list[dict]:
        """
        Query using Supabase (structured filters)
        This is where Supabase shines!
        """
        if not self.supabase:
            print("Supabase not available")
            return []

        query = self.supabase.table("mars_memories").select("*")

        # Apply filters
        if agent_id:
            query = query.eq("agent_id", agent_id)
        if memory_type:
            query = query.eq("memory_type", memory_type)
        if date_from:
            query = query.gte("created_at", date_from.isoformat())
        if date_to:
            query = query.lte("created_at", date_to.isoformat())

        # Execute
        result = query.order("created_at", desc=True).limit(limit).execute()

        return result.data if result.data else []

    async def get_recent_decisions(self, agent_id: str, hours: int = 24) -> list[dict]:
        """Get recent decisions using Supabase time queries"""
        from datetime import timedelta

        date_from = datetime.now() - timedelta(hours=hours)

        return await self.query_by_metadata(
            agent_id=agent_id, date_from=date_from, limit=20
        )

    async def get_memory_stats(self, agent_id: str | None = None) -> dict:
        """Get memory statistics using Supabase aggregations"""
        if not self.supabase:
            return await self.chroma.get_stats()

        try:
            query = self.supabase.table("mars_memories").select("*", count="exact")

            if agent_id:
                query = query.eq("agent_id", agent_id)

            result = query.execute()

            return {
                "total_memories": result.count,
                "chroma_stats": await self.chroma.get_stats(),
            }
        except Exception as e:
            print(f"Stats error: {e}")
            return await self.chroma.get_stats()

    async def delete(self, memory_id: str, memory_type: str = "long_term") -> bool:
        """Delete from both stores"""
        # Delete from ChromaDB
        chroma_success = await self.chroma.delete(memory_id, memory_type)

        # Delete from Supabase
        if self.supabase:
            try:
                self.supabase.table("mars_memories").delete().eq(
                    "embedding_id", memory_id
                ).execute()
                return True
            except Exception as e:
                print(f"Supabase delete error: {e}")

        return chroma_success

    async def sync_to_supabase(self, agent_id: str):
        """
        Sync agent's ChromaDB memories to Supabase
        Useful for backup or migration
        """
        if not self.supabase:
            print("Supabase not available")
            return

        # Get all memories from ChromaDB
        # This is a placeholder - implement based on your needs
        print(f"Syncing {agent_id} memories to Supabase...")


# Migration SQL for Supabase
MIGRATION_SQL = """
-- Enable pgvector extension (if using Supabase for vectors too)
-- create extension if not exists vector;

-- Memories table (metadata + reference to ChromaDB)
create table if not exists mars_memories (
    id bigint generated always as identity primary key,
    embedding_id text unique not null,  -- Reference to ChromaDB
    agent_id text not null,
    content_preview text,
    memory_type text not null,
    metadata jsonb default '{}',
    created_at timestamp with time zone default timezone('utc'::text, now()),
    
    -- Indexes for fast queries
    constraint valid_memory_type check (memory_type in ('working', 'short_term', 'long_term', 'episodic'))
);

-- Agent state table
create table if not exists mars_agents (
    agent_id text primary key,
    agent_name text not null,
    working_memory jsonb default '{}',
    last_updated timestamp with time zone default timezone('utc'::text, now())
);

-- Indexes
create index if not exists idx_memories_agent on mars_memories(agent_id);
create index if not exists idx_memories_type on mars_memories(memory_type);
create index if not exists idx_memories_created on mars_memories(created_at desc);
create index if not exists idx_memories_embedding on mars_memories(embedding_id);

-- RLS policies (Row Level Security)
alter table mars_memories enable row level security;
alter table mars_agents enable row level security;

-- Allow all access for now (update for production)
create policy "Allow all" on mars_memories for all using (true);
create policy "Allow all" on mars_agents for all using (true);
"""


def print_migration_sql():
    """Print SQL to run in Supabase SQL Editor"""
    print("Run this SQL in Supabase SQL Editor:")
    print("=" * 60)
    print(MIGRATION_SQL)
    print("=" * 60)
