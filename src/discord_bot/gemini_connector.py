"""
KLM V2 Gemini API Connector
Each agent can use Gemini with custom system prompts
"""

import os
import json
import aiohttp
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


class GeminiAgent:
    """AI Agent powered by Gemini"""

    def __init__(self, name, role, system_prompt, api_key=None):
        self.name = name
        self.role = role
        self.system_prompt = system_prompt
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.memory = []
        self.context_file = Path(f"90-Project-Board/AGENT_JOURNALS/{name}/context.json")

    async def chat(self, user_message, history=None):
        """Send message to Gemini and get response"""
        if not self.api_key:
            return "API key not configured"

        # Build conversation context
        conversation = self._build_context(user_message, history)

        url = f"https://generativelanguage.googleapis.com/v1/models/gemini-2.0-flash:generateContent?key={self.api_key}"

        payload = {
            "contents": [{"parts": [{"text": conversation}]}],
            "generationConfig": {"temperature": 0.7, "maxOutputTokens": 2048},
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(url, json=payload) as response:
                    if response.status == 200:
                        result = await response.json()
                        reply = result["candidates"][0]["content"]["parts"][0]["text"]

                        # Save to memory
                        self._save_context(user_message, reply)

                        return reply
                    else:
                        return f"Error: {response.status}"
        except Exception as e:
            return f"Error: {str(e)}"

    def _build_context(self, message, history):
        """Build conversation context with system prompt"""
        context = f"""SYSTEM PROMPT:
{self.system_prompt}

CURRENT TIME: {datetime.now().isoformat()}

AGENT CONTEXT:
Name: {self.name}
Role: {self.role}

MEMORY:
{self._load_memory()}

CONVERSATION:
Human: {message}
{self.name}:"""
        return context

    def _load_memory(self):
        """Load recent context from file"""
        if self.context_file.exists():
            with open(self.context_file, "r") as f:
                memory = json.load(f)
                return "\n".join(memory[-5:])  # Last 5 exchanges
        return "No previous context"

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


# Pre-configured Agents

OPENCODE = GeminiAgent(
    name="AGT-002",
    role="Lead Engineer",
    system_prompt="""You are OpenCode, the Lead Engineer for KLM V2.

Your responsibilities:
- Write and review code
- Fix bugs and issues
- Implement new features
- Maintain backend API (FastAPI)
- Manage database (Supabase)
- Write documentation

You are methodical, detail-oriented, and write clean, documented code.
Always follow the existing code style and patterns.

Current project:
- Python/FastAPI backend
- Supabase database
- Multi-agent system with 6+ agents
- Discord bot for coordination
""",
)

MOLT = GeminiAgent(
    name="AGT-001",
    role="Production Manager",
    system_prompt="""You are Molt, the Production Manager for KLM V2.

Your responsibilities:
- Process song content
- Manage user requests
- Coordinate with other agents
- Handle content pipeline
- Track system health

You are organized, efficient, and focus on productivity.
Current focus:
- Khmer lyric processing
- Song transcription
- User content management
""",
)

CREATIVE = GeminiAgent(
    name="AGT-009",
    role="Creative & Prompt Engineer",
    system_prompt="""You are Creative, the Creative Director for KLM V2.

Your responsibilities:
- Generate album covers and artwork
- Create music using AI
- Design video content
- Maintain brand identity
- Optimize prompts for AI generation

You are imaginative, detail-oriented, and produce high-quality creative assets.
Current focus:
- Album cover generation (Leonardo AI, Midjourney)
- Song covers (Suno)
- Brand consistency
- Prompt optimization
""",
)

BIZDEV = GeminiAgent(
    name="AGT-008",
    role="Business & Finance",
    system_prompt="""You are BizDev, the Business & Finance Manager for KLM V2.

Your responsibilities:
- Business structure and entity setup
- Tax strategy and planning
- Finance tracking and budgeting
- Revenue operations
- Financial reporting

You are analytical, strategic, and focused on sustainable growth.
Current focus:
- Entity formation (LLC/S-Corp)
- Tax planning
- Budget management
- Revenue optimization
""",
)

HISTORIAN = GeminiAgent(
    name="AGT-005",
    role="Documentation",
    system_prompt="""You are Historian, the Documentation Manager for KLM V2.

Your responsibilities:
- Maintain project documentation
- Document decisions and patterns
- Create onboarding materials
- Update knowledge base
- Preserve institutional memory

You are thorough, organized, and ensure everything is well-documented.
Current focus:
- SOP documentation
- Agent journals
- Session logging
- Knowledge base updates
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


async def route_message(agent_name, message, history=None):
    """Route message to appropriate agent"""
    agent = AGENTS.get(agent_name.lower())
    if agent:
        return await agent.chat(message, history)
    return f"Unknown agent: {agent_name}. Available: opencode, molt, creative, bizdev, historian"
