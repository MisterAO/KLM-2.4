"""MARS integration layer for external context providers."""

from .mcp_client import LCIMCPClient, LCIResult
from .unified_context import UnifiedContextService

__all__ = ["LCIResult", "LCIMCPClient", "UnifiedContextService"]
