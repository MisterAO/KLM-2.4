# backend/src/mars/memory/interface.py

import networkx as nx
import redis.asyncio as redis


class MemoryInterface:
    def __init__(self):
        self.redis = redis.Redis.from_url("redis://localhost:6379")
        self.graph = nx.DiGraph()

    async def set_session_context(self, session_id: str, context: dict):
        await self.redis.setex(f"session:{session_id}", 3600 * 24, str(context))

    async def get_session_context(self, session_id: str) -> dict:
        data = await self.redis.get(f"session:{session_id}")
        return eval(data) if data else {}

    async def store_memory(self, text: str, metadata: dict = None):
        print(f"[MemoryInterface] Storing memory: {text[:50]}...")

    async def query_memory(self, query: str, n_results: int = 5):
        return []

    async def link_task_to_file(self, task_id: str, file_path: str):
        self.graph.add_edge(task_id, file_path, type="owns")

    async def link_error_to_fix(self, error_id: str, fix_commit: str):
        self.graph.add_edge(error_id, fix_commit, type="fixed_by")

    async def find_related_fixes(self, task_id: str) -> list[str]:
        return list(nx.descendants(self.graph, task_id))

    async def store_successful_fix(self, test_file: str, patch: str, score: float):
        await self.store_memory(
            text=f"Successful fix for {test_file}: {patch[:200]}",
            metadata={"test": test_file, "score": score, "type": "fix"},
        )

    async def get_code_snippet_around(self, file_path: str, line: str | None) -> str:
        try:
            with open(file_path) as f:
                lines = f.readlines()
                start = max(0, int(line) - 10) if line else 0
                return "".join(lines[start : start + 30])
        except:
            return "Could not read file"


memory = MemoryInterface()
