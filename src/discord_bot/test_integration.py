#!/usr/bin/env python3
"""Test Phase 2 Codebase-Aware Agents Integration"""

import asyncio
import sys

sys.path.insert(0, "..")

from openrouter_connector import AGENTS


async def test_codebase_agents():
    print("=" * 60)
    print("Phase 2: Codebase-Aware Agents Integration Test")
    print("=" * 60)

    # Test 1: Project info query
    print("\n[1] Testing project info query...")
    result = await AGENTS["opencode"].chat("show me project info")
    print(f"    Result: {result[:200]}...")

    # Test 2: Directory listing
    print("\n[2] Testing directory listing...")
    result = await AGENTS["opencode"].chat("list files in backend")
    print(f"    Result: {result[:200]}...")

    # Test 3: File reading
    print("\n[3] Testing file reading...")
    result = await AGENTS["opencode"].chat("read file pyproject.toml")
    print(f"    Result: {result[:200]}...")

    # Test 4: Search
    print("\n[4] Testing search...")
    result = await AGENTS["opencode"].chat("search for FastAPI")
    print(f"    Result: {result[:200]}...")

    # Test 5: Git status
    print("\n[5] Testing git status...")
    result = await AGENTS["opencode"].chat("git status")
    print(f"    Result: {result[:200]}...")

    # Test 6: General chat (should still work)
    print("\n[6] Testing general chat...")
    result = await AGENTS["opencode"].chat("What is your role?")
    print(f"    Result: {result[:200]}...")

    print("\n" + "=" * 60)
    print("Phase 2 Integration Test Complete!")
    print("=" * 60)


if __name__ == "__main__":
    asyncio.run(test_codebase_agents())
