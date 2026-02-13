"""Unified Context API - Agent Interface to OpenRAG

This module provides a unified API for agents to query context
from the OpenRAG retrieval layer.
"""

from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from backend.src.services.openrag_service import openrag_service


router = APIRouter(prefix="/context", tags=["context"])


class SearchRequest(BaseModel):
    query: str
    filters: dict[str, Any] | None = None
    use_query_expansion: bool = True
    use_reranking: bool = True
    max_results: int = 10


class IndexRequest(BaseModel):
    content: str
    metadata: dict[str, Any]
    document_id: str | None = None


class SearchResponse(BaseModel):
    query: str
    results: list[dict[str, Any]]
    total_found: int
    elapsed_ms: float
    expanded_queries: list[str] | None = None


@router.post("/search")
async def search(request: SearchRequest) -> SearchResponse:
    """Search for context using OpenRAG"""
    try:
        result = openrag_service.search(
            query=request.query,
            filters=request.filters,
            use_query_expansion=request.use_query_expansion,
            use_reranking=request.use_reranking,
            max_results=request.max_results,
        )
        return SearchResponse(
            query=result["query"],
            results=result["results"],
            total_found=result["total_found"],
            elapsed_ms=result["elapsed_ms"],
            expanded_queries=result.get("expanded_queries"),
        )
    except ValueError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/index")
async def index_document(request: IndexRequest) -> dict[str, Any]:
    """Index a new document"""
    try:
        result = openrag_service.index_document(
            content=request.content,
            metadata=request.metadata,
            document_id=request.document_id,
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/document/{document_id}")
async def delete_document(document_id: str) -> dict[str, str]:
    """Delete a document"""
    try:
        return openrag_service.delete_document(document_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/stats")
async def get_stats() -> dict[str, Any]:
    """Get OpenRAG statistics"""
    return openrag_service.get_stats()
