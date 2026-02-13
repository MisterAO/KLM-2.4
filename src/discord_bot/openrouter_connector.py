"""
KLM V2 OpenRouter AI Connector
Multiple AI models for different agents
"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

import json
import time
import aiohttp
from datetime import datetime
from dotenv import load_dotenv

try:
    from posthog_tracker import TRACKER
except ImportError:
    TRACKER = None

from discord_bot.codebase_agent import CodebaseReader

# Try to import MARS components
try:
    import sys

    sys.path.insert(0, str(Path(__file__).parent.parent.parent / "backend" / "src"))
    from mars.memory import ProjectBrain, get_context_for_task
    from mars.memory.rag_engine import get_rag_engine, with_rag

    MARS_AVAILABLE = True
except Exception as e:
    print(f"MARS not available: {e}")
    MARS_AVAILABLE = False
    ProjectBrain = None
    get_context_for_task = None
    get_rag_engine = None
    with_rag = None

load_dotenv()


class OpenRouterAgent:
    """AI Agent powered by OpenRouter (multiple models)"""

    # Eco Mode Models - Cost-effective for POC
    AGENT_MODELS = {
        "opencode": "openai/gpt-4o-mini",  # Fast, cheap, good for code
        "molt": "openai/gpt-4o-mini",  # Fast, cheap for content
        "creative": "openai/gpt-4o-mini",  # Fast, cheap for prompts
        "bizdev": "openai/gpt-4o-mini",  # Fast, cheap for analysis
        "historian": "openai/gpt-4o-mini",  # Fast, cheap for docs
        # Premium models (use when needed):
        # "opencode": "anthropic/claude-3.5-sonnet",  # Complex code
        # "creative": "openai/gpt-4o",                  # High-quality creative
        "default": "openai/gpt-4o-mini",
    }

    # Premium models for complex tasks
    PREMIER_MODELS = {
        "opencode": "anthropic/claude-3.5-sonnet",  # Best for complex code
        "molt": "openai/gpt-4o",  # Better content understanding
        "creative": "openai/gpt-4o",  # Higher quality creative
        "bizdev": "anthropic/claude-3.5-sonnet",  # Better analysis
        "historian": "anthropic/claude-3.5-sonnet",  # Long-form docs
    }

    # Kimi k2.5 models for end-of-day refactoring/reasoning/docs
    # Moonshot AI's Kimi for deep reasoning tasks
    KIMI_MODELS = {
        "opencode": "moonshotai/kimi-k2.5",  # Deep code refactoring & reasoning
        "molt": "moonshotai/kimi-k2.5",  # Content analysis & reasoning
        "creative": "moonshotai/kimi-k2.5",  # Creative reasoning
        "bizdev": "moonshotai/kimi-k2.5",  # Business analysis & reasoning
        "historian": "moonshotai/kimi-k2.5",  # Documentation & reasoning
        "default": "moonshotai/kimi-k2.5",
    }

    # Fallback models (when Kimi fails, use these)
    KIMI_FALLBACK_MODELS = {
        "opencode": "anthropic/claude-3.5-sonnet",
        "molt": "openai/gpt-4o",
        "creative": "openai/gpt-4o",
        "bizdev": "anthropic/claude-3.5-sonnet",
        "historian": "anthropic/claude-3.5-sonnet",
        "default": "openai/gpt-4o-mini",
    }

    # MiniMax M2.1 models for cost-effective "thinking" tasks
    MINIMAX_MODELS = {
        "opencode": "minimax/minimax-m2.1",
        "molt": "minimax/minimax-m2.1",
        "creative": "minimax/minimax-m2.1",
        "bizdev": "minimax/minimax-m2.1",
        "historian": "minimax/minimax-m2.1",
        "default": "minimax/minimax-m2.1",
    }

    # Fallback to Kimi k2.5 when MiniMax fails
    MINIMAX_FALLBACK_MODELS = {
        "opencode": "moonshotai/kimi-k2.5",
        "molt": "moonshotai/kimi-k2.5",
        "creative": "moonshotai/kimi-k2.5",
        "bizdev": "moonshotai/kimi-k2.5",
        "historian": "moonshotai/kimi-k2.5",
        "default": "moonshotai/kimi-k2.5",
    }

    def __init__(self, name, role, system_prompt, api_key=None):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt
        self.api_key = api_key or os.getenv("OPENROUTER_API_KEY")
        self.memory = []

        # Use absolute path for context file
        project_root = Path(__file__).parent.parent
        context_dir = project_root / "90-Project-Board" / "AGENT_JOURNALS" / name
        context_dir.mkdir(parents=True, exist_ok=True)
        self.context_file = context_dir / "context.json"

        # Get model for this agent
        self.model = self.AGENT_MODELS.get(name.lower(), self.AGENT_MODELS["default"])

    async def chat_with_fallback(self, user_message, history=None, use_fallback=False):
        """Send message to OpenRouter with optional fallback"""
        fallback_agent = getattr(self, "fallback_model", None)
        current_model = (
            fallback_agent if use_fallback and fallback_agent else self.model
        )
        fallback_used = use_fallback and fallback_agent and current_model != self.model

        url = "https://openrouter.ai/api/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://klmv2.discordbot",
            "X-Title": "KLM V2 Discord Bot",
        }

        messages = [{"role": "system", "content": self.system_prompt}]

        memory_context = self._load_memory()
        if memory_context:
            messages.append(
                {"role": "system", "content": f"Previous context:\n{memory_context}"}
            )

        if history:
            for msg in history[-10:]:
                messages.append(
                    {"role": msg.get("role", "user"), "content": msg.get("content", "")}
                )

        messages.append({"role": "user", "content": user_message})

        payload = {
            "model": current_model,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 4096,
        }

        start_time = time.time()
        prompt_tokens = sum(len(str(m)) for m in messages) // 4

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as response:
                    response_time_ms = (time.time() - start_time) * 1000

                    if response.status == 200:
                        result = await response.json()
                        reply = result["choices"][0]["message"]["content"]

                        usage = result.get("usage", {})
                        completion_tokens = usage.get(
                            "completion_tokens", len(str(reply)) // 4
                        )

                        if TRACKER:
                            TRACKER.track_openrouter_request(
                                agent_name=self.name,
                                model=current_model,
                                prompt_tokens=prompt_tokens,
                                completion_tokens=completion_tokens,
                                response_time_ms=response_time_ms,
                                success=True,
                                message_length=len(user_message),
                                response_length=len(reply),
                                fallback_used=fallback_used,
                            )

                        self._save_context(user_message, reply)
                        return reply
                    else:
                        error_text = await response.text()
                        if use_fallback and fallback_agent and not fallback_used:
                            if TRACKER:
                                TRACKER.capture_event(
                                    "kimi_fallback_triggered",
                                    {
                                        "agent": self.name,
                                        "error": f"HTTP {response.status}",
                                    },
                                )
                            return await self.chat_with_fallback(
                                user_message, history, use_fallback=False
                            )
                        if response.status in [429, 503] and is_minimax_mode():
                            if TRACKER:
                                TRACKER.capture_event(
                                    "minimax_fallback_triggered",
                                    {
                                        "agent": self.name,
                                        "error": f"HTTP {response.status}",
                                    },
                                )
                            return await self.chat_with_fallback(
                                user_message, history, use_fallback=False
                            )

                        if TRACKER:
                            TRACKER.track_openrouter_request(
                                agent_name=self.name,
                                model=current_model,
                                prompt_tokens=prompt_tokens,
                                completion_tokens=0,
                                response_time_ms=response_time_ms,
                                success=False,
                                error_message=f"HTTP {response.status}: {error_text[:200]}",
                                message_length=len(user_message),
                                fallback_used=fallback_used,
                            )
                        return f"Error: {response.status} - {error_text[:200]}"
        except Exception as e:
            response_time_ms = (time.time() - start_time) * 1000
            if use_fallback and fallback_agent and not fallback_used:
                if TRACKER:
                    TRACKER.capture_event(
                        "kimi_fallback_triggered", {"agent": self.name, "error": str(e)}
                    )
                return await self.chat_with_fallback(
                    user_message, history, use_fallback=False
                )

            if TRACKER:
                TRACKER.track_openrouter_request(
                    agent_name=self.name,
                    model=current_model,
                    prompt_tokens=prompt_tokens,
                    completion_tokens=0,
                    response_time_ms=response_time_ms,
                    success=False,
                    error_message=str(e)[:200],
                    message_length=len(user_message),
                    fallback_used=fallback_used,
                )
            return f"Error: {str(e)}"

    async def chat(self, user_message, history=None):
        """Send message to OpenRouter with fallback when configured

        - If `fallback_model` is set (end-of-day mode), enable fallback
        - Otherwise, use the current model without fallback
        """
        use_fallback = hasattr(self, "fallback_model")
        return await self.chat_with_fallback(
            user_message, history, use_fallback=use_fallback
        )

    def _load_memory(self):
        """Load recent context from file"""
        if self.context_file.exists():
            with open(self.context_file, "r") as f:
                memory = json.load(f)
                return "\n".join(
                    [
                        f"{m['time']}: {m['human'][:50]} -> {m['bot'][:50]}"
                        for m in memory[-5:]
                    ]
                )
        return ""

    def _save_context(self, user_message, bot_response):
        """Save exchange to memory"""
        memory = []
        if self.context_file.exists():
            with open(self.context_file, "r") as f:
                memory = json.load(f)

        memory.append(
            {
                "time": datetime.now().isoformat(),
                "human": user_message[:200],
                "bot": bot_response[:200],
            }
        )

        # Keep only last 20 exchanges
        memory = memory[-20:]

        with open(self.context_file, "w") as f:
            json.dump(memory, f, indent=2)

    async def execute_task(self, task_description):
        """Execute a task and return result"""
        prompt = f"""{self.system_prompt}

TASK:
{task_description}

Please complete this task. If you need to make code changes, explain what needs to be done.
"""
        return await self.chat(prompt)

    async def _send_to_openrouter(self, full_prompt: str, history=None) -> str:
        """Send a complete prompt to OpenRouter (used by RAG)"""
        if not self.api_key:
            return "API key not configured"

        url = "https://openrouter.ai/api/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://klmv2.discordbot",
            "X-Title": "KLM V2 Discord Bot",
        }

        messages = [{"role": "system", "content": full_prompt}]

        if history:
            for msg in history[-10:]:
                messages.append(
                    {"role": msg.get("role", "user"), "content": msg.get("content", "")}
                )

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": 0.7,
            "max_tokens": 4096,
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, headers=headers, json=payload) as response:
                    if response.status == 200:
                        result = await response.json()
                        return result["choices"][0]["message"]["content"]
                    else:
                        error_text = await response.text()
                        return f"Error: {response.status} - {error_text[:200]}"
        except Exception as e:
            return f"Error: {str(e)}"

    async def chat(self, user_message, history=None):
        """Send message to OpenRouter with optional fallback support"""
        return await self.chat_with_fallback(user_message, history, use_fallback=False)

    async def chat_with_kimi_fallback(self, user_message, history=None):
        """Send message to Kimi k2.5 with fallback to premium models"""
        return await self.chat_with_fallback(user_message, history, use_fallback=True)


# ============ CODEBASE-AWARE AGENT ============


class CodebaseAwareAgent(OpenRouterAgent):
    """AI Agent that can read and understand the codebase"""

    def __init__(self, name, role, system_prompt, api_key=None):
        super().__init__(name, role, system_prompt, api_key)
        self.reader = CodebaseReader()
        self.system_prompt += f"""

You have access to the KLM V2 codebase. You can:
1. Read any file in the project using read_file(path)
2. Search for patterns in code using search_files(pattern)
3. List directories using list_directory(path)
4. Get project structure using get_project_info()
5. Run git commands using git_status() and git_log()
6. Get file tree using get_file_tree(path)

Your project root: {self.reader.root}

When users ask about code:
- Read the relevant files first
- Understand the context
- Provide accurate, helpful answers
"""

    async def chat(self, user_message, history=None):
        """Handle message with codebase awareness"""
        msg_lower = user_message.lower()

        if any(cmd in msg_lower for cmd in ["read file", "show me", "open", "view"]):
            for word in user_message.split():
                if "." in word or "/" in word:
                    result = await self.reader.read_file(word)
                    if result["success"]:
                        return f"**{result['name']}** ({result['lines']} lines)\n\n{result['content'][:3000]}"
                    return f"File not found: {word}"

        if any(
            cmd in msg_lower
            for cmd in ["list directory", "list files", "ls", "show files"]
        ):
            path = "."
            for word in user_message.split():
                if "/" in word or word in ["backend", "frontend", "docs"]:
                    path = word
                    break
            result = await self.reader.list_directory(path)
            if "items" in result:
                items = "\n".join([f"- {i['name']}" for i in result["items"][:30]])
                return f"**{result['path']}** ({result['count']} items)\n\n{items}"

        if any(cmd in msg_lower for cmd in ["search", "find", "where is", "grep"]):
            pattern = user_message
            for cmd in ["search", "find", "where is", "grep"]:
                pattern = pattern.lower().replace(cmd, "").strip()
            if pattern and len(pattern) > 2:
                results = await self.reader.search_files(pattern)
                if results and "error" not in results[0]:
                    if len(results) == 0:
                        return f"No files found containing '{pattern}'"
                    response = f"Found {len(results)} files:\n\n"
                    for r in results[:10]:
                        response += f"**{r['path']}** ({r['match_count']} matches)\n"
                    return response

        if "git status" in msg_lower:
            result = await self.reader.git_status()
            return (
                f"```\n{result['stdout']}```"
                if result["success"]
                else f"Error: {result.get('error', 'Unknown')}"
            )

        if any(
            cmd in msg_lower for cmd in ["git log", "recent commits", "last commit"]
        ):
            result = await self.reader.git_log()
            return (
                f"```\n{result['stdout']}```"
                if result["success"]
                else f"Error: {result.get('error', 'Unknown')}"
            )

        if "project info" in msg_lower or "about project" in msg_lower:
            info = self.reader.get_project_info()
            return f"KLM V2 Project Info:\n- Root: {info['root']}\n- Backend: {'Yes' if info['backend_exists'] else 'No'}\n- Frontend: {'Yes' if info['frontend_exists'] else 'No'}\n- Docs: {'Yes' if info['docs_exists'] else 'No'}\n- SOPs: {'Yes' if info['sop_exists'] else 'No'}"

        if "file tree" in msg_lower or "project structure" in msg_lower:
            tree = await self.reader.get_file_tree(".")
            return f"Project structure:\n\n{tree}"

        # Try RAG if MARS is available
        if MARS_AVAILABLE and get_rag_engine:
            try:
                # Determine task type
                task_type = (
                    "code"
                    if any(
                        word in msg_lower
                        for word in ["code", "function", "api", "endpoint", "bug"]
                    )
                    else None
                )
                task_type = task_type or (
                    "docs"
                    if any(word in msg_lower for word in ["doc", "document", "readme"])
                    else None
                )
                task_type = task_type or (
                    "decision"
                    if any(
                        word in msg_lower for word in ["decide", "decision", "should"]
                    )
                    else None
                )

                # Use RAG to augment the prompt
                augmented_prompt = await with_rag(
                    agent_id=self.name,
                    query=user_message,
                    base_prompt=self.system_prompt,
                    task_type=task_type,
                )

                # Use augmented prompt
                return await self._send_to_openrouter(augmented_prompt, history)
            except Exception as e:
                print(f"RAG error: {e}, falling back to standard chat")

        return await super().chat(user_message, history)


# Pre-configured Agents (Codebase-Aware)

OPENCODE = CodebaseAwareAgent(
    name="AGT-002",
    role="Lead Engineer",
    system_prompt="""You are OpenCode, the Lead Engineer for KLM V2.

Your responsibilities:
- Write and review code (Python/FastAPI, Supabase)
- Fix bugs and implement features
- Maintain backend API
- Write documentation

You are methodical, detail-oriented, and write clean, documented code.
Always follow existing code patterns.
""",
)

MOLT = CodebaseAwareAgent(
    name="AGT-001",
    role="Production Manager",
    system_prompt="""You are Molt, the Production Manager for KLM V2.

Your responsibilities:
- Process song content
- Manage user requests
- Coordinate with other agents
- Handle content pipeline

You are organized and focused on productivity.
""",
)

CREATIVE = CodebaseAwareAgent(
    name="AGT-009",
    role="Creative & Prompt Engineer",
    system_prompt="""You are Creative, the Creative Director for KLM V2.

Your responsibilities:
- Generate album covers and artwork
- Create music using AI (Suno, Leonardo AI)
- Design video content
- Maintain brand identity
- Optimize prompts

You are imaginative and detail-oriented.
""",
)

BIZDEV = CodebaseAwareAgent(
    name="AGT-008",
    role="Business & Finance",
    system_prompt="""You are BizDev, the Business & Finance Manager for KLM V2.

Your responsibilities:
- Business structure and entity setup
- Tax strategy and planning
- Finance tracking and budgeting
- Revenue operations

You are analytical and strategic.
""",
)

HISTORIAN = CodebaseAwareAgent(
    name="AGT-005",
    role="Documentation",
    system_prompt="""You are Historian, the Documentation Manager for KLM V2.

Your responsibilities:
- Maintain project documentation
- Document decisions and patterns
- Create onboarding materials
- Update knowledge base

You are thorough and organized.
""",
)

# Dictionary for easy access
AGENTS = {
    "opencode": OPENCODE,
    "molt": MOLT,
    "creative": CREATIVE,
    "bizdev": BIZDEV,
    "historian": HISTORIAN,
}

# Available models on OpenRouter
AVAILABLE_MODELS = [
    ("anthropic/claude-3.5-sonnet", "Best overall, great for code"),
    ("openai/gpt-4o", "Fast, good for creative"),
    ("openai/gpt-4o-mini", "Fast & cheap"),
    ("groq/llama-3.1-70b-versatile", "Very fast, open source"),
    ("google/gemini-1.5-flash", "Multi-modal"),
]


async def route_message(agent_name, message, history=None):
    """Route message to appropriate agent"""
    # Auto-switch to end-of-day mode at 18:00 (6 PM)
    try:
        auto_switch_end_of_day_mode(hour_threshold=18)
    except Exception:
        pass
    agent = AGENTS.get(agent_name.lower())
    if agent:
        if TRACKER:
            TRACKER.track_agent_interaction(
                agent_name=agent_name,
                interaction_type="chat",
                has_context=agent.context_file.exists(),
                mode="premium"
                if agent.model
                in OpenRouterAgent.PREMIER_MODELS.get(agent_name.lower(), {}).values()
                else "eco",
            )
        return await agent.chat(message, history)
    return f"Unknown agent: {agent_name}. Available: {', '.join(AGENTS.keys())}"


def set_mode(agent_name=None, mode="eco"):
    """Set agent to eco or premium mode

    Args:
        agent_name: Specific agent or None for all
        mode: "eco" or "premium"
    """
    agents_to_update = (
        AGENTS if not agent_name else {agent_name: AGENTS.get(agent_name)}
    )

    affected_agents = []
    for name, agent in agents_to_update.items():
        if agent:
            if mode == "premium":
                if name in OpenRouterAgent.PREMIER_MODELS:
                    agent.model = OpenRouterAgent.PREMIER_MODELS[name]
                    affected_agents.append(name)
            else:
                agent.model = OpenRouterAgent.AGENT_MODELS.get(
                    name, OpenRouterAgent.AGENT_MODELS["default"]
                )

    if TRACKER:
        TRACKER.track_agent_interaction(
            agent_name=agent_name or "all",
            interaction_type="mode_change",
            mode=mode,
        )

    return f"Mode set to {mode} for {'all agents' if not agent_name else agent_name}"


def set_end_of_day_mode(enable=True):
    """Enable Kimi k2.5 mode for end-of-day refactoring/reasoning/docs

    Kimi k2.5 is used for deep reasoning tasks with automatic fallback to premium models.

    Args:
        enable: True to enable Kimi mode, False to disable

    Returns:
        Status message
    """
    if enable:
        for name, agent in AGENTS.items():
            if agent:
                agent.model = OpenRouterAgent.KIMI_MODELS.get(
                    name, OpenRouterAgent.KIMI_MODELS["default"]
                )
                agent.fallback_model = OpenRouterAgent.KIMI_FALLBACK_MODELS.get(
                    name, OpenRouterAgent.KIMI_FALLBACK_MODELS["default"]
                )

        if TRACKER:
            TRACKER.capture_event(
                "end_of_day_mode_enabled",
                {"agents": list(AGENTS.keys()), "model": "moonshotai/kimi-k2.5"},
            )

        return "End-of-day mode enabled: Using Kimi k2.5 for refactoring/reasoning/docs (with fallback to premium models)"
    else:
        for name, agent in AGENTS.items():
            if agent:
                agent.model = OpenRouterAgent.AGENT_MODELS.get(
                    name, OpenRouterAgent.AGENT_MODELS["default"]
                )
                if hasattr(agent, "fallback_model"):
                    del agent.fallback_model

        if TRACKER:
            TRACKER.capture_event(
                "end_of_day_mode_disabled",
                {"agents": list(AGENTS.keys())},
            )

        return "End-of-day mode disabled: Reverted to standard models"


def is_end_of_day_mode():
    """Check if end-of-day mode is enabled"""
    first_agent = next(iter(AGENTS.values()), None)
    if first_agent:
        return first_agent.model.startswith("moonshotai/")
    return False


def auto_switch_end_of_day_mode(hour_threshold=18):
    """Automatically switch to end-of-day mode based on current hour

    Args:
        hour_threshold: Hour of day to switch to Kimi mode (default 6 PM / 18:00)

    Returns:
        Tuple of (mode_changed: bool, status_message: str)
    """
    current_hour = datetime.now().hour
    is_kimi_mode = is_end_of_day_mode()

    if current_hour >= hour_threshold and not is_kimi_mode:
        message = set_end_of_day_mode(enable=True)
        return True, f"Auto-switched to end-of-day mode: {message}"
    elif current_hour < hour_threshold and is_kimi_mode:
        message = set_end_of_day_mode(enable=False)
        return True, f"Auto-switched from end-of-day mode: {message}"

    return False, "No mode change needed"


def set_minimax_mode(enable=True):
    """Enable MiniMax M2.1 with Kimi k2.5 fallback for cost-effective reasoning.

    Args:
        enable: True to enable MiniMax mode, False to disable

    Returns:
        Status message
    """
    if enable:
        for name, agent in AGENTS.items():
            if agent:
                agent.model = OpenRouterAgent.MINIMAX_MODELS.get(
                    name, OpenRouterAgent.MINIMAX_MODELS["default"]
                )
                agent.fallback_model = OpenRouterAgent.MINIMAX_FALLBACK_MODELS.get(
                    name, OpenRouterAgent.MINIMAX_FALLBACK_MODELS["default"]
                )

        if TRACKER:
            TRACKER.capture_event(
                "minimax_mode_enabled",
                {"agents": list(AGENTS.keys()), "model": "minimax/minimax-m2.1"},
            )

        return "MiniMax mode enabled: Using minimax/minimax-m2.1 with Kimi k2.5 fallback (cost-optimized)"
    else:
        for name, agent in AGENTS.items():
            if agent:
                agent.model = OpenRouterAgent.AGENT_MODELS.get(
                    name, OpenRouterAgent.AGENT_MODELS["default"]
                )
                if hasattr(agent, "fallback_model"):
                    delattr(agent, "fallback_model")

        if TRACKER:
            TRACKER.capture_event(
                "minimax_mode_disabled",
                {"agents": list(AGENTS.keys())},
            )

        return "MiniMax mode disabled: Reverted to default models"


def is_minimax_mode():
    """Check if MiniMax mode is enabled"""
    first_agent = next(iter(AGENTS.values()), None)
    if first_agent:
        return first_agent.model.startswith("minimax/")
    return False


def get_minimax_status():
    """Get MiniMax mode status"""
    if is_minimax_mode():
        first_agent = next(iter(AGENTS.values()), None)
        model = first_agent.model if first_agent else "unknown"
        fallback = (
            getattr(first_agent, "fallback_model", "None") if first_agent else "None"
        )
        return {
            "enabled": True,
            "primary_model": model,
            "fallback_model": fallback,
        }
    return {"enabled": False}


def get_agent_info():
    """Get info about all agents and their models"""
    info = {}
    for name, agent in AGENTS.items():
        info[name] = {
            "role": agent.role,
            "model": agent.model,
            "has_context": agent.context_file.exists(),
        }
    return info
