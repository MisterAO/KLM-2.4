# backend/src/mars/memory/supabase_bridge.py
import asyncio
from typing import Any


class SupabaseChromaBridge:
    def __init__(self):
        from services.supabase import get_supabase_client

        self.supabase = get_supabase_client()

    async def sync_memory_to_supabase(
        self, memory_data: dict[str, Any], memory_id: str
    ):
        try:
            existing = (
                await self.supabase.table("memories")
                .select("*")
                .eq("memory_id", memory_id)
                .single()
                .execute()
            )
            if existing.data:
                await (
                    self.supabase.table("memories")
                    .update(memory_data)
                    .eq("memory_id", memory_id)
                    .execute()
                )
            else:
                memory_data["memory_id"] = memory_id
                await self.supabase.table("memories").insert(memory_data).execute()
            return True
        except Exception as e:
            print(f"[Bridge] Sync to Supabase failed: {e}")
            return False

    async def sync_memory_from_supabase(self, memory_id: str):
        try:
            result = (
                await self.supabase.table("memories")
                .select("*")
                .eq("memory_id", memory_id)
                .single()
                .execute()
            )
            if result.data:
                return result.data
            return None
        except Exception as e:
            print(f"[Bridge] Sync from Supabase failed: {e}")
            return None

    async def bidirectional_sync(self):
        while True:
            try:
                await asyncio.sleep(60)
            except Exception as e:
                print(f"[Bridge] Sync error: {e}")


_supabase_chroma_bridge: SupabaseChromaBridge | None = None


def get_supabase_chroma_bridge() -> SupabaseChromaBridge:
    global _supabase_chroma_bridge
    if _supabase_chroma_bridge is None:
        _supabase_chroma_bridge = SupabaseChromaBridge()
    return _supabase_chroma_bridge
