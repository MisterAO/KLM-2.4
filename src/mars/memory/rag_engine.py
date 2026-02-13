"""
RAG Integration Layer
Retrieval Augmented Generation for MARS agents
"""

from dataclasses import dataclass
from typing import Any

from .lightweight_store import MARSVectorStore
from .project_brain import query_project_brain


@dataclass
class RAGContext:
    """Context retrieved for RAG"""

    relevant_docs: list[dict[str, Any]]
    similar_decisions: list[dict[str, Any]]
    agent_memories: list[dict[str, Any]]

    def to_prompt(self) -> str:
        """Convert to prompt format for LLM"""
        sections = []

        if self.relevant_docs:
            sections.append("## Project Documentation\n")
            for doc in self.relevant_docs[:3]:
                sections.append(
                    f"From {doc.get('filepath', 'unknown')}:\n"
                    f"{doc.get('content', '')[:800]}\n"
                )

        if self.similar_decisions:
            sections.append("\n## Related Decisions\n")
            for dec in self.similar_decisions[:2]:
                sections.append(f"- {dec.get('content', '')[:200]}...")

        return "\n".join(sections)


class RAGEngine:
    """
    RAG Engine for MARS agents

    Before any agent responds, retrieves:
    1. Relevant project documentation
    2. Similar past decisions
    3. Agent's previous memories
    """

    def __init__(self, project_root: str = None):
        self.project_root = project_root
        self.vector_store = MARSVectorStore()

    async def retrieve_context(
        self, query: str, agent_id: str, task_type: str | None = None
    ) -> RAGContext:
        """Retrieve comprehensive context for a query"""
        # 1. Query project documentation
        doc_types = self._get_relevant_doc_types(task_type)
        relevant_docs = await query_project_brain(query, doc_types, n_results=5)

        # 2. Find similar past decisions
        similar_decisions = await query_project_brain(
            query, doc_types=["decisions"], n_results=3
        )

        # 3. Get agent's memories (simplified - in production, use Supabase)
        agent_memories = []

        return RAGContext(
            relevant_docs=relevant_docs,
            similar_decisions=similar_decisions,
            agent_memories=agent_memories,
        )

    async def augment_prompt(
        self,
        query: str,
        agent_id: str,
        base_prompt: str,
        task_type: str | None = None,
    ) -> str:
        """Augment a prompt with retrieved context"""
        context = await self.retrieve_context(query, agent_id, task_type)

        context_text = context.to_prompt() if context.relevant_docs else ""

        augmented = f"""{base_prompt}

## Context from Project Memory

{context_text}

## Current Task

{query}

## Instructions

Consider the patterns and decisions from project documentation above.
Follow established conventions. Be consistent with past approaches.
Document any new decisions you make.

Your response:"""

        return augmented

    async def store_interaction(
        self,
        agent_id: str,
        query: str,
        response: str,
        task_type: str,
        metadata: dict | None = None,
    ):
        """Store an agent interaction for future retrieval"""
        # Add to vector store
        await self.vector_store.index_document(
            filepath=f"agent_interactions/{agent_id}",
            doc_type="agent_memories",
            content=f"Q: {query}\nA: {response[:1000]}",
            metadata={"agent_id": agent_id, "task_type": task_type, **(metadata or {})},
        )

    def _get_relevant_doc_types(self, task_type: str | None) -> list[str]:
        """Determine which document types are relevant"""
        if not task_type:
            return ["sops", "playbooks", "decisions"]

        mapping = {
            "code": ["sops", "playbooks", "code"],
            "docs": ["sops", "documentation", "playbooks"],
            "decision": ["decisions", "playbooks"],
            "architecture": ["playbooks", "decisions"],
            "security": ["sops", "playbooks"],
            "infrastructure": ["sops", "playbooks", "documentation"],
        }

        return mapping.get(task_type, ["sops", "playbooks", "decisions"])


# Global RAG engine instance
_rag_engine: RAGEngine | None = None


def get_rag_engine(project_root: str = None) -> RAGEngine:
    """Get or create RAG engine singleton"""
    global _rag_engine
    if _rag_engine is None:
        _rag_engine = RAGEngine(project_root)
    return _rag_engine


async def with_rag(
    agent_id: str, query: str, base_prompt: str, task_type: str | None = None
) -> str:
    """
    Convenience function to augment a prompt with RAG context

    Usage:
        augmented = await with_rag(
            agent_id="AGT-002",
            query="How do I implement auth?",
            base_prompt="You are a helpful coding assistant.",
            task_type="code"
        )
    """
    engine = get_rag_engine()
    return await engine.augment_prompt(query, agent_id, base_prompt, task_type)
