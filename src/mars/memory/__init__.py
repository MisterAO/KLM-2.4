"""
MARS: Multi-Agent RAG System
Memory management for autonomous agents
"""

from .schemas import AgentMemory, MemoryEntry, MemoryStore

try:
    from .chroma_store import ChromaMemoryStore

    CHROMADB_AVAILABLE = True
except Exception as e:
    print(f"ChromaDB not available: {e}")
    ChromaMemoryStore = None
    CHROMADB_AVAILABLE = False

from .lightweight_store import LightweightVectorStore, MARSVectorStore
from .project_brain import ProjectBrain, get_context_for_task, query_project_brain
from .rag_engine import RAGEngine, get_rag_engine, with_rag

__all__ = [
    "MemoryEntry",
    "AgentMemory",
    "MemoryStore",
    "LightweightVectorStore",
    "MARSVectorStore",
    "ChromaMemoryStore",
    "CHROMADB_AVAILABLE",
    "ProjectBrain",
    "query_project_brain",
    "get_context_for_task",
    "RAGEngine",
    "with_rag",
    "get_rag_engine",
]
