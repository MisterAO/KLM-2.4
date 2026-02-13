"""LCI wrapper for MARS MCP integration."""

from __future__ import annotations

import asyncio
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass
class LCIResult:
    """Result payload from an LCI command."""

    command: str
    ok: bool
    stdout: str
    stderr: str
    exit_code: int


class LCIMCPClient:
    """Thin async wrapper around LCI CLI for MARS components."""

    def __init__(self, project_root: str | Path):
        self.project_root = Path(project_root)

    async def run(self, *args: str, timeout_seconds: float = 30.0) -> LCIResult:
        process = await asyncio.create_subprocess_exec(
            "npx",
            "lci",
            *args,
            cwd=str(self.project_root),
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE,
        )

        try:
            stdout, stderr = await asyncio.wait_for(
                process.communicate(),
                timeout=timeout_seconds,
            )
            return LCIResult(
                command=" ".join(["npx", "lci", *args]),
                ok=process.returncode == 0,
                stdout=stdout.decode("utf-8", errors="replace"),
                stderr=stderr.decode("utf-8", errors="replace"),
                exit_code=process.returncode,
            )
        except TimeoutError:
            process.kill()
            await process.wait()
            return LCIResult(
                command=" ".join(["npx", "lci", *args]),
                ok=False,
                stdout="",
                stderr=f"Timed out after {timeout_seconds} seconds",
                exit_code=-1,
            )

    async def status(self) -> LCIResult:
        return await self.run("status")

    async def search(self, query: str) -> LCIResult:
        return await self.run("search", query)

    async def symbol_definition(self, symbol: str) -> LCIResult:
        return await self.run("def", symbol)

    async def symbol_references(self, symbol: str) -> LCIResult:
        return await self.run("refs", symbol)

    async def list_files(self) -> LCIResult:
        return await self.run("list")

    async def check_mcp_startup(self, timeout_seconds: float = 6.0) -> LCIResult:
        return await self.run("mcp", timeout_seconds=timeout_seconds)

    @staticmethod
    def parse_json_lines(stdout: str) -> list[dict]:
        entries: list[dict] = []
        for line in stdout.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                continue
        return entries
