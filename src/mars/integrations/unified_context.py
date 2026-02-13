"""Unified context API for MARS agents using LCI."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .mcp_client import LCIMCPClient


@dataclass
class UnifiedContext:
    query: str
    search_output: str
    symbol_output: str
    files_output: str


class UnifiedContextService:
    """Coordinates context retrieval from LCI for downstream MARS workflows."""

    def __init__(self, project_root: str | Path):
        self.client = LCIMCPClient(project_root)

    async def warmup(self) -> dict[str, Any]:
        status = await self.client.status()
        files = await self.client.list_files()
        return {
            "status_ok": status.ok,
            "files_ok": files.ok,
            "status": status.stdout,
            "files_preview": "\n".join(files.stdout.splitlines()[:30]),
        }

    async def get_context(self, query: str, symbol: str | None = None) -> UnifiedContext:
        search = await self.client.search(query)
        files = await self.client.list_files()

        symbol_output = ""
        if symbol:
            definition = await self.client.symbol_definition(symbol)
            references = await self.client.symbol_references(symbol)
            symbol_output = "\n\n".join(
                part for part in [definition.stdout, references.stdout] if part
            )

        return UnifiedContext(
            query=query,
            search_output=search.stdout,
            symbol_output=symbol_output,
            files_output=files.stdout,
        )
