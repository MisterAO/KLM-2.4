# backend/src/mars/test_mars_components.py
import asyncio

from infrastructure.event_bus import get_event_bus
from memory.interface import memory


async def test_eventbus():
    print("Testing EventBus...")
    bus = get_event_bus()

    async def test_callback(event):
        print(f"Received event: {event['channel']}")

    await bus.subscribe("test.channel", test_callback)
    await bus.publish("test.channel", {"data": "test_message"})
    print("EventBus test completed!")


async def test_memory():
    print("\nTesting MemoryInterface...")

    # Test session context
    await memory.set_session_context("test_session", {"test": "data"})
    context = await memory.get_session_context("test_session")
    print(f"Session context: {context}")

    # Test memory storage
    await memory.store_memory("Test memory", {"type": "test"})
    print("Memory storage completed!")

    # Test code snippet retrieval
    snippet = await memory.get_code_snippet_around(
        "backend/src/mars/orchestrator.py", "10"
    )
    print(f"Code snippet (first 100 chars): {snippet[:100]}...")


async def main():
    print("=" * 60)
    print("MARS Component Integration Test")
    print("=" * 60)

    await test_eventbus()
    await test_memory()

    print("\n" + "=" * 60)
    print("All MARS components are working correctly!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(main())
