"""
PostHog Analytics Tracker for KLM V2
Track OpenRouter usage, agent interactions, and performance metrics
"""

import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the same directory as this file
env_path = Path(__file__).parent / ".env"
load_dotenv(str(env_path))

try:
    from posthog import Posthog

    POSTHOG_AVAILABLE = True
except ImportError:
    POSTHOG_AVAILABLE = False


class UsageTracker:
    """Track OpenRouter and agent usage with PostHog"""

    def __init__(self):
        self.api_key = os.getenv("POSTHOG_API_KEY")
        self.host = os.getenv("POSTHOG_HOST", "https://app.posthog.com")
        self._client = None
        self._init_client()

    def _init_client(self):
        if POSTHOG_AVAILABLE and self.api_key:
            self._client = Posthog(
                project_api_key=self.api_key,
                host=self.host,
            )

    @property
    def is_enabled(self) -> bool:
        return bool(POSTHOG_AVAILABLE and self._client is not None and self.api_key)

    def capture_event(
        self,
        event_name: str,
        properties: dict,
        distinct_id: str = "discord-bot",
    ):
        """Capture a custom event"""
        if not self.is_enabled:
            return

        try:
            self._client.capture(
                distinct_id=distinct_id,
                event=event_name,
                properties={
                    **properties,
                    "timestamp": datetime.now().isoformat(),
                },
            )
        except Exception:
            pass

    def track_openrouter_request(
        self,
        agent_name: str,
        model: str,
        prompt_tokens: int,
        completion_tokens: int,
        response_time_ms: float,
        success: bool,
        error_message: str = None,
        message_length: int = 0,
        response_length: int = 0,
        fallback_used: bool | None = None,
    ):
        """Track OpenRouter API request"""
        self.capture_event(
            "openrouter_request",
            {
                "agent": agent_name,
                "model": model,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "total_tokens": prompt_tokens + completion_tokens,
                "response_time_ms": response_time_ms,
                "success": success,
                "error": error_message,
                "message_length": message_length,
                "response_length": response_length,
                "fallback_used": fallback_used,
            },
        )

    def track_agent_interaction(
        self,
        agent_name: str,
        interaction_type: str,
        channel_type: str = None,
        has_context: bool = False,
        mode: str = "eco",
    ):
        """Track agent interaction"""
        self.capture_event(
            "agent_interaction",
            {
                "agent": agent_name,
                "interaction_type": interaction_type,
                "channel_type": channel_type,
                "has_context": has_context,
                "mode": mode,
            },
        )

    def track_cost_estimate(
        self,
        agent_name: str,
        model: str,
        prompt_tokens: int,
        completion_tokens: int,
        estimated_cost_usd: float,
    ):
        """Track cost estimates"""
        self.capture_event(
            "openrouter_cost_estimate",
            {
                "agent": agent_name,
                "model": model,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "estimated_cost_usd": round(estimated_cost_usd, 6),
            },
        )

    def flush(self):
        """Flush any pending events"""
        if self.is_enabled:
            try:
                self._client.flush()
            except Exception:
                pass


TRACKER = UsageTracker()
