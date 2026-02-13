"""
MARS: Multi-Agent RAG System
Top-level package - Full Path A Implementation

Components:
- Memory: Persistent vector storage (Lightweight + ChromaDB fallback)
- Agents: Guardian (AGT-003) for critique and quality scoring
- Orchestrator: Autonomous task coordination
- Self-Improvement: Learning from experience
"""

from .agents.guardian import (
    MARS_SCORE_DIMENSIONS,
    CritiqueEngine,
    GuardianAgent,
    critique_artifact,
)
from .integrations import LCIResult, LCIMCPClient, UnifiedContextService
from .memory import (
    CHROMADB_AVAILABLE,
    AgentMemory,
    ChromaMemoryStore,
    LightweightVectorStore,
    MARSVectorStore,
    MemoryEntry,
    ProjectBrain,
    RAGEngine,
    with_rag,
)
from .orchestrator import MARSOrchestrator, Task, TaskStatus, orchestrate_goal
from .self_improvement import (
    SelfImprovementEngine,
    get_agent_learning_stats,
    improve_agent_prompt,
    record_agent_outcome,
)

__version__ = "1.0.0"

__all__ = [
    # Memory
    "MemoryEntry",
    "AgentMemory",
    "LightweightVectorStore",
    "MARSVectorStore",
    "ChromaMemoryStore",
    "CHROMADB_AVAILABLE",
    "ProjectBrain",
    "RAGEngine",
    "with_rag",
    # Agents
    "GuardianAgent",
    "CritiqueEngine",
    "critique_artifact",
    "MARS_SCORE_DIMENSIONS",
    # Integrations
    "LCIResult",
    "LCIMCPClient",
    "UnifiedContextService",
    # Orchestrator
    "MARSOrchestrator",
    "orchestrate_goal",
    "Task",
    "TaskStatus",
    # Self-Improvement
    "SelfImprovementEngine",
    "record_agent_outcome",
    "get_agent_learning_stats",
    "improve_agent_prompt",
]
