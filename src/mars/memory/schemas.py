"""
MARS: Multi-Agent RAG System
Memory management for autonomous agents
"""

import hashlib
from dataclasses import dataclass
from datetime import datetime
from typing import Any


@dataclass
class MemoryEntry:
    """A single memory entry"""

    content: str
    memory_type: str  # 'working', 'short_term', 'long_term', 'episodic'
    agent_id: str
    timestamp: datetime
    metadata: dict[str, Any]
    embedding_id: str | None = None

    def to_dict(self) -> dict:
        return {
            "content": self.content,
            "memory_type": self.memory_type,
            "agent_id": self.agent_id,
            "timestamp": self.timestamp.isoformat(),
            "metadata": self.metadata,
            "embedding_id": self.embedding_id,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "MemoryEntry":
        return cls(
            content=data["content"],
            memory_type=data["memory_type"],
            agent_id=data["agent_id"],
            timestamp=datetime.fromisoformat(data["timestamp"]),
            metadata=data["metadata"],
            embedding_id=data.get("embedding_id"),
        )


@dataclass
class AgentMemory:
    """Complete memory state for an agent"""

    agent_id: str
    agent_name: str
    working_memory: dict[str, Any]  # Current task context
    decisions: list[dict]  # Decision history
    critiques_received: list[dict]  # Feedback history
    patterns: list[dict]  # Learned patterns
    last_updated: datetime

    def to_dict(self) -> dict:
        return {
            "agent_id": self.agent_id,
            "agent_name": self.agent_name,
            "working_memory": self.working_memory,
            "decisions": self.decisions,
            "critiques_received": self.critiques_received,
            "patterns": self.patterns,
            "last_updated": self.last_updated.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "AgentMemory":
        return cls(
            agent_id=data["agent_id"],
            agent_name=data["agent_name"],
            working_memory=data["working_memory"],
            decisions=data["decisions"],
            critiques_received=data["critiques_received"],
            patterns=data["patterns"],
            last_updated=datetime.fromisoformat(data["last_updated"]),
        )


class MemoryStore:
    """Abstract base class for memory storage"""

    async def store(self, entry: MemoryEntry) -> str:
        """Store a memory entry, return ID"""
        raise NotImplementedError

    async def retrieve(
        self,
        query: str,
        agent_id: str | None = None,
        memory_type: str | None = None,
        limit: int = 10,
    ) -> list[MemoryEntry]:
        """Retrieve relevant memories"""
        raise NotImplementedError

    async def get_agent_memory(self, agent_id: str) -> AgentMemory | None:
        """Get complete memory for an agent"""
        raise NotImplementedError

    async def update_agent_memory(self, memory: AgentMemory) -> bool:
        """Update agent memory state"""
        raise NotImplementedError

    async def delete(self, memory_id: str) -> bool:
        """Delete a memory entry"""
        raise NotImplementedError


def generate_memory_id(content: str, timestamp: datetime) -> str:
    """Generate unique memory ID"""
    data = f"{content}{timestamp.isoformat()}"
    return hashlib.sha256(data.encode()).hexdigest()[:16]


# Memory type definitions
MEMORY_TYPES = {
    "working": {
        "description": "Current task state and context",
        "retention": "session",
        "priority": "high",
    },
    "short_term": {
        "description": "Recent decisions and actions",
        "retention": "30_days",
        "priority": "medium",
    },
    "long_term": {
        "description": "Persistent knowledge and patterns",
        "retention": "permanent",
        "priority": "high",
    },
    "episodic": {
        "description": "Session logs and experiences",
        "retention": "permanent",
        "priority": "low",
    },
}
