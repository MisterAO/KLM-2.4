"""OpenRAG Service - Precision Retrieval and Hybrid Search Layer

OpenRAG serves as the "Head Librarian" for the KLM V2 Unified Nervous System.
It handles:
- Hybrid search (SQL filters + Vector similarity)
- Query expansion and rewriting
- Precision reranking
- Context optimization for agents
"""

import os
import json
import hashlib
from datetime import datetime
from typing import Any
from supabase import create_client, Client
from openai import OpenAI
import numpy as np


class OpenRAGService:
    """OpenRAG - Precision Retrieval for Agent Context"""

    def __init__(self):
        self.supabase_url = os.getenv("SUPABASE_URL")
        self.supabase_key = os.getenv("SUPABASE_SERVICE_ROLE_KEY")
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.embedding_model = os.getenv(
            "OPENRAG_EMBEDDING_MODEL", "text-embedding-3-large"
        )
        self.match_threshold = float(os.getenv("OPENRAG_MATCH_THRESHOLD", "0.7"))
        self.match_count = int(os.getenv("OPENRAG_MATCH_COUNT", "10"))
        self.query_expansion = (
            os.getenv("OPENRAG_QUERY_EXPANSION", "true").lower() == "true"
        )

        self.client: Client = None
        self.openai_client = None

        self._initialize_clients()

    def _initialize_clients(self) -> None:
        """Initialize Supabase and OpenAI clients"""
        if self.supabase_url and self.supabase_key:
            self.client = create_client(self.supabase_url, self.supabase_key)

        if self.openai_api_key:
            self.openai_client = OpenAI(api_key=self.openai_api_key)

    def _generate_embedding(self, text: str) -> list[float]:
        """Generate embedding for text using OpenAI"""
        if not self.openai_client:
            raise ValueError("OpenAI client not initialized - missing OPENAI_API_KEY")

        response = self.openai_client.embeddings.create(
            model=self.embedding_model, input=text
        )
        return response.data[0].embedding

    def _expand_query(self, query: str) -> list[str]:
        """Expand query with synonyms and related terms for better retrieval"""
        expansions = [query]

        synonym_map = {
            "song": ["track", "lyric", "music"],
            "artist": ["singer", "performer", "band"],
            "lyrics": ["words", "text", "verse", "chorus"],
            "album": ["record", "release", "collection"],
            "search": ["find", "lookup", "query", "get"],
            "korean": ["hangul", "romanized", "kr", "kor"],
            "khmer": ["cambodian", "km", "cam"],
        }

        words = query.lower().split()
        for word in words:
            if word in synonym_map:
                expansions.extend(synonym_map[word])

        return list(set(expansions))

    def _hybrid_search(
        self,
        query: str,
        table: str = "lyrics",
        filters: dict | None = None,
        vector_column: str = "embedding",
        metadata_columns: list | None = None,
    ) -> list[dict]:
        """Perform hybrid search combining vector similarity with SQL filters"""
        if not self.client:
            raise ValueError("Supabase client not initialized")

        embedding = self._generate_embedding(query)

        query_builder = self.client.rpc(
            "match_lyrics",
            {
                "query_embedding": embedding,
                "match_threshold": self.match_threshold,
                "match_count": self.match_count,
            },
        )

        if filters:
            for key, value in filters.items():
                if isinstance(value, list):
                    query_builder = query_builder.filter(f"{table}.{key}", "in", value)
                else:
                    query_builder = query_builder.filter(f"{table}.{key}", "eq", value)

        response = query_builder.execute()

        if hasattr(response, "data"):
            return response.data
        return response.get("data", [])

    def _rerank_results(
        self, query: str, results: list[dict], rerank_model: str = "gpt-4o"
    ) -> list[dict]:
        """Rerank results using LLM for precision"""
        if not results:
            return []

        if len(results) <= 5:
            return results

        context = "\n\n---\n\n".join(
            [
                f"[{i + 1}] {json.dumps(r, ensure_ascii=False)}"
                for i, r in enumerate(results[:20])
            ]
        )

        rerank_prompt = f"""You are a precision search expert. Given a user query and candidate results, rerank the results by relevance.

Query: {query}

Candidates:
{context}

Return ONLY a JSON array of the indices [1, 2, 3, ...] in order of relevance (most relevant first). Example: [3, 1, 4, 2]"""

        if self.openai_client:
            try:
                response = self.openai_client.chat.completions.create(
                    model=rerank_model,
                    messages=[{"role": "user", "content": rerank_prompt}],
                    temperature=0,
                )

                content = response.choices[0].message.content
                indices = json.loads(content)

                reranked = []
                for idx in indices:
                    if 1 <= idx <= len(results):
                        reranked.append(results[idx - 1])

                return reranked[: self.match_count]
            except Exception:
                pass

        return results[: self.match_count]

    def search(
        self,
        query: str,
        filters: dict | None = None,
        use_query_expansion: bool = True,
        use_reranking: bool = True,
        max_results: int = 10,
    ) -> dict[str, Any]:
        """Main search entry point - the "Head Librarian" interface

        Args:
            query: User query string
            filters: Optional SQL filters (e.g., {"artist": "IU", "language": "korean"})
            use_query_expansion: Enable query expansion
            use_reranking: Enable LLM reranking
            max_results: Maximum results to return

        Returns:
            Dictionary with search results and metadata
        """
        start_time = datetime.utcnow()

        if use_query_expansion and self.query_expansion:
            expanded_queries = self._expand_query(query)
        else:
            expanded_queries = [query]

        all_results = []
        for q in expanded_queries:
            try:
                results = self._hybrid_search(q, filters=filters)
                all_results.extend(results)
            except Exception as e:
                continue

        seen_ids = set()
        unique_results = []
        for r in all_results:
            doc_id = r.get("id") or r.get("document_id")
            if doc_id and doc_id not in seen_ids:
                seen_ids.add(doc_id)
                unique_results.append(r)

        if use_reranking:
            unique_results = self._rerank_results(query, unique_results)

        elapsed_ms = (datetime.utcnow() - start_time).total_seconds() * 1000

        return {
            "query": query,
            "expanded_queries": expanded_queries,
            "results": unique_results[:max_results],
            "total_found": len(unique_results),
            "elapsed_ms": round(elapsed_ms, 2),
            "reranked": use_reranking,
            "expanded": use_query_expansion,
        }

    def index_document(
        self, content: str, metadata: dict[str, Any], document_id: str | None = None
    ) -> dict[str, Any]:
        """Index a new document into the vector store"""
        if not self.client:
            raise ValueError("Supabase client not initialized")

        if document_id is None:
            content_hash = hashlib.md5(content.encode()).hexdigest()
            document_id = f"doc_{content_hash}"

        embedding = self._generate_embedding(content)

        doc_data = {
            "id": document_id,
            "content": content,
            "embedding": embedding,
            "metadata": metadata,
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat(),
        }

        response = self.client.table("lyrics").upsert(doc_data).execute()

        return {"id": document_id, "status": "indexed", "embedding_dim": len(embedding)}

    def delete_document(self, document_id: str) -> dict[str, str]:
        """Delete a document from the vector store"""
        if not self.client:
            raise ValueError("Supabase client not initialized")

        self.client.table("lyrics").delete().eq("id", document_id).execute()

        return {"id": document_id, "status": "deleted"}

    def get_stats(self) -> dict[str, Any]:
        """Get statistics about the vector store"""
        if not self.client:
            return {"status": "not_initialized"}

        try:
            lyrics_count = (
                self.client.table("lyrics").select("id", count="exact").execute()
            )
            total_docs = lyrics_count.count or 0

            return {
                "total_documents": total_docs,
                "embedding_model": self.embedding_model,
                "match_threshold": self.match_threshold,
                "match_count": self.match_count,
                "query_expansion": self.query_expansion,
            }
        except Exception as e:
            return {"status": "error", "error": str(e)}


openrag_service = OpenRAGService()
