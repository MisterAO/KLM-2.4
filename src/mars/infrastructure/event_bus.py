# backend/src/mars/infrastructure/event_bus.py
import asyncio
import json
from collections.abc import Callable
from datetime import datetime
from typing import Any

from redis.asyncio import Redis


class EventBus:
    def __init__(self):
        self.redis = Redis.from_url(
            "redis://localhost:6379", decode_responses=True, encoding="utf-8"
        )
        self.subscribers: dict[str, list[Callable[[dict], Any]]] = {}
        self.running = True

    async def publish(self, channel: str, event: dict):
        event["timestamp"] = datetime.utcnow().isoformat()
        event["channel"] = channel
        await self.redis.publish(channel, json.dumps(event))

    async def subscribe(self, channel: str, callback: Callable[[dict], Any]):
        if channel not in self.subscribers:
            self.subscribers[channel] = []
        self.subscribers[channel].append(callback)
        if len(self.subscribers[channel]) == 1:
            asyncio.create_task(self._listen(channel))

    async def _listen(self, channel: str):
        pubsub = self.redis.pubsub()
        await pubsub.subscribe(channel)
        async for message in pubsub.listen():
            if message["type"] == "message":
                event = json.loads(message["data"])
                for callback in self.subscribers.get(channel, []):
                    try:
                        await callback(event)
                    except Exception as e:
                        print(f"[EventBus] Error in callback: {e}")


_event_bus: EventBus | None = None


def get_event_bus() -> EventBus:
    global _event_bus
    if _event_bus is None:
        _event_bus = EventBus()
    return _event_bus
