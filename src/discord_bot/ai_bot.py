"""
KLM V2 Discord Bot - Conversational AI
Direct agent commands: !opencode, !molt, !creative, !bizdev, !historian
"""

import os
import sys
from pathlib import Path

# Add project root
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
import discord
from discord.ext import commands

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")

# Import OpenRouter agents
from discord_bot.openrouter_connector import (
    AGENTS,
    route_message,
    set_mode,
    set_end_of_day_mode,
    is_end_of_day_mode,
    set_minimax_mode,
    is_minimax_mode,
    get_minimax_status,
)
from discord_bot.dashboard_agent import get_dashboard_agent
from discord_bot.mars_commands import MARSCommands

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(
    command_prefix="!", intents=intents, description="KLM V2 Multi-Agent AI Bot"
)


async def setup_hook():
    await bot.add_cog(MARSCommands(bot))


bot.setup_hook = setup_hook


bot.setup_hook = setup_hook

# Agent quick commands (no "chat" needed)
AGENT_COMMANDS = {
    "opencode": "opencode",
    "molt": "molt",
    "creative": "creative",
    "bizdev": "bizdev",
    "historian": "historian",
    "go": "opencode",  # !go for general code questions
}

# Map command aliases
AGENT_ALIASES = {
    "code": "opencode",
    "eng": "opencode",
    "music": "molt",
    "content": "molt",
    "art": "creative",
    "creative": "creative",
    "biz": "bizdev",
    "finance": "bizdev",
    "doc": "historian",
    "docs": "historian",
}


@bot.event
async def on_ready():
    print(f"[OK] Bot: {bot.user}")
    print(f"[OK] Guild: {GUILD_ID}")
    print(f"[OK] {len(AGENTS)} agents loaded")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching, name="KLM V2 agents help"
        )
    )


# Direct agent commands
@bot.command(name="opencode", aliases=["code", "eng"])
async def opencode_cmd(ctx, *, message=None):
    """Chat with OpenCode (Lead Engineer)"""
    if not message:
        await ctx.send("Usage: !opencode [your question]")
        return
    await ctx.send("Thinking... 🤔")
    response = await route_message("opencode", message)
    await ctx.send(response[:1900] if len(response) > 1900 else response)


@bot.command(name="molt", aliases=["music", "content"])
async def molt_cmd(ctx, *, message=None):
    """Chat with Molt (Production Manager)"""
    if not message:
        await ctx.send("Usage: !molt [your question]")
        return
    await ctx.send("Thinking... 🤔")
    response = await route_message("molt", message)
    await ctx.send(response[:1900] if len(response) > 1900 else response)


@bot.command(name="creative", aliases=["art"])
async def creative_cmd(ctx, *, message=None):
    """Chat with Creative (Creative Director)"""
    if not message:
        await ctx.send("Usage: !creative [your question]")
        return
    await ctx.send("Thinking... 🤔")
    response = await route_message("creative", message)
    await ctx.send(response[:1900] if len(response) > 1900 else response)


@bot.command(name="bizdev", aliases=["biz", "finance"])
async def bizdev_cmd(ctx, *, message=None):
    """Chat with BizDev (Business & Finance)"""
    if not message:
        await ctx.send("Usage: !bizdev [your question]")
        return
    await ctx.send("Thinking... 🤔")
    response = await route_message("bizdev", message)
    await ctx.send(response[:1900] if len(response) > 1900 else response)


@bot.command(name="historian", aliases=["doc", "docs"])
async def historian_cmd(ctx, *, message=None):
    """Chat with Historian (Documentation)"""
    if not message:
        await ctx.send("Usage: !historian [your question]")
        return
    await ctx.send("Thinking... 🤔")
    response = await route_message("historian", message)
    await ctx.send(response[:1900] if len(response) > 1900 else response)


# Dashboard Agent Commands (Command Hub)
DASHBOARD = get_dashboard_agent()


@bot.command(name="dashboard", aliases=["dash", "hub"])
async def dashboard_cmd(ctx, subcommand=None, *args):
    """Dashboard Agent - Command Hub & Server Builder

    Usage:
    !dashboard status - Show agent statuses
    !dashboard setup [1-5] - Server building guide
    !dashboard assign [agent] [task] - Assign task
    !dashboard task [ID] - Check task status
    !dashboard tasks [status] - List tasks
    !dashboard feedback [agent] [1-5] [comment] - Rate agent
    !dashboard feedback-summary [agent] - Feedback stats
    !dashboard agent-stats [agent] - Agent metrics
    !dashboard metrics - System metrics
    !dashboard mars - MARS system status
    !dashboard mars-score - MARS Score info
    !dashboard help - Show all commands
    """
    if not subcommand:
        await ctx.send(DASHBOARD.get_help())
        return

    subcommand = subcommand.lower()

    # Server setup commands
    if subcommand == "setup":
        if args and args[0].isdigit():
            phase = int(args[0])
            await ctx.send(DASHBOARD.get_phase_details(phase))
        else:
            await ctx.send(DASHBOARD.get_server_build_guide())

    # Agent status and coordination
    elif subcommand == "status":
        await ctx.send(DASHBOARD.get_agent_status())

    elif subcommand == "assign":
        if len(args) < 2:
            await ctx.send("❌ Usage: `!dashboard assign [agent] [task description]`")
            return
        agent_name = args[0]
        task = " ".join(args[1:])
        result = DASHBOARD.assign_task(agent_name, task, str(ctx.author))
        await ctx.send(result)

    elif subcommand == "task":
        if not args:
            await ctx.send("❌ Usage: `!dashboard task [task-id]`")
            return
        task_id = args[0]
        await ctx.send(DASHBOARD.get_task_status(task_id))

    elif subcommand == "tasks":
        status_filter = args[0] if args else None
        await ctx.send(DASHBOARD.list_tasks(status_filter))

    # Feedback system
    elif subcommand == "feedback":
        if len(args) < 2:
            await ctx.send(
                "❌ Usage: `!dashboard feedback [agent] [1-5] [optional comment]`"
            )
            return
        agent_name = args[0]
        try:
            rating = int(args[1])
        except ValueError:
            await ctx.send("❌ Rating must be a number 1-5")
            return
        feedback_text = " ".join(args[2:]) if len(args) > 2 else None

        # Get the last message from this user as the "original message"
        # In a real implementation, you'd track this better
        original_message = "Previous agent interaction"
        agent_response = "Agent response"

        result = DASHBOARD.submit_feedback(
            agent_name=agent_name,
            user_id=str(ctx.author.id),
            original_message=original_message,
            agent_response=agent_response,
            rating=rating,
            feedback_text=feedback_text,
        )
        await ctx.send(result)

    elif subcommand == "feedback-summary":
        agent_name = args[0] if args else None
        await ctx.send(DASHBOARD.get_feedback_summary(agent_name))

    elif subcommand == "agent-stats":
        if not args:
            await ctx.send("❌ Usage: `!dashboard agent-stats [agent-name]`")
            return
        await ctx.send(DASHBOARD.get_agent_stats(args[0]))

    # Metrics and analytics
    elif subcommand == "metrics":
        await ctx.send(DASHBOARD.get_metrics())

    # MARS System commands
    elif subcommand == "mars":
        await ctx.send(DASHBOARD.get_mars_status())

    elif subcommand in ["mars-score", "mars_score"]:
        await ctx.send(DASHBOARD.get_mars_score_info())

    elif subcommand in ["help", "h", "?"]:
        await ctx.send(DASHBOARD.get_help())

    else:
        await ctx.send(
            f"❌ Unknown dashboard command: `{subcommand}`. Use `!dashboard help` for available commands."
        )


@bot.command(name="go")
async def go_cmd(ctx, *, message=None):
    """Quick code questions"""
    await opencode_cmd(ctx, message=message)


# Unified chat command
@bot.command(name="chat", aliases=["ask"])
async def chat_cmd(ctx, agent=None, *, message=None):
    """Chat with an agent: !chat opencode [message]"""
    if not agent or not message:
        await ctx.send(
            "Usage: !chat [agent] [message]\nExample: !chat opencode fix the bug"
        )
        return
    agent = agent.lower()
    if agent in AGENT_ALIASES:
        agent = AGENT_ALIASES[agent]
    if agent not in AGENTS:
        await ctx.send(
            f"Unknown agent: {agent}\nAvailable: opencode, molt, creative, bizdev, historian"
        )
        return
    await ctx.send("Thinking... 🤔")
    response = await route_message(agent, message)
    await ctx.send(response[:1900] if len(response) > 1900 else response)


# Status commands
@bot.command(name="agents", aliases=["list"])
async def agents_cmd(ctx):
    """List all agents"""
    embed = discord.Embed(title="KLM V2 AI Agents", color=discord.Color.blue())
    for name in AGENTS:
        agent = AGENTS[name]
        embed.add_field(
            name=f"!{name}",
            value=f"{agent.role}\n_{agent.model}_",
            inline=True,
        )
    await ctx.send(embed=embed)


@bot.command(name="status")
async def status_cmd(ctx):
    """Show agent status"""
    eod = is_end_of_day_mode()
    minimax = is_minimax_mode()
    embed = discord.Embed(title="Agent Status", color=discord.Color.green())
    embed.add_field(
        name="End-of-Day Mode", value=("ON (Kimi k2.5)" if eod else "OFF"), inline=False
    )
    embed.add_field(
        name="MiniMax Mode",
        value=("ON (M2.1 + Kimi)" if minimax else "OFF"),
        inline=False,
    )
    for name, agent in AGENTS.items():
        embed.add_field(
            name=name.upper(),
            value=f"{agent.role}\nModel: {agent.model.split('/')[-1]}",
            inline=True,
        )
    await ctx.send(embed=embed)


@bot.command(name="eco")
async def eco_cmd(ctx):
    """Eco mode - fast/cheap"""
    result = set_mode(mode="eco")
    await ctx.send(f"🌱 **{result}**")


@bot.command(name="premium", aliases=["pro"])
async def premium_cmd(ctx):
    """Premium mode - best quality"""
    result = set_mode(mode="premium")
    await ctx.send(f"⭐ **{result}**")


@bot.command(name="klmhelp", aliases=["cmds", "commands", "h"])
async def help_cmd(ctx):
    """Show help"""
    embed = discord.Embed(title="KLM V2 Bot Commands", color=discord.Color.blue())
    embed.add_field(
        name="Quick Chat",
        value="""!opencode [msg] - Code questions
!molt [msg] - Content questions
!creative [msg] - Creative questions
!bizdev [msg] - Business questions
!historian [msg] - Doc questions""",
        inline=False,
    )
    embed.add_field(
        name="Dashboard (Command Hub)",
        value="""!dashboard status - Agent statuses
!dashboard setup - Server building guide
!dashboard assign [agent] [task] - Assign task
!dashboard feedback [agent] [1-5] [comment] - Rate agent
!dashboard metrics - System analytics
!dashboard help - Full dashboard help""",
        inline=False,
    )
    embed.add_field(
        name="Unified",
        value="""!chat [agent] [msg] - Any agent
!agents - List all agents
!status - Agent status""",
        inline=False,
    )
    embed.add_field(
        name="Modes",
        value="""!eco - Fast/cheap models
!premium - Best quality
!minimax - MiniMax M2.1 + Kimi fallback""",
        inline=False,
    )
    embed.add_field(
        name="MARS System",
        value="""!mars - MARS system status
!mars_score - Score dimensions & thresholds
!critique [code] - Guardian review""",
        inline=False,
    )
    embed.add_field(
        name="MiniMax Mode",
        value="""!minimax     - Enable MiniMax + Kimi fallback
!minimax off - Disable MiniMax mode""",
        inline=False,
    )
    embed.add_field(
        name="End of Day (Kimi)",
        value="""!eod on  - Enable Kimi k2.5 + fallback
!eod off - Disable Kimi mode
!eod     - Show current EOD status""",
        inline=False,
    )
    embed.add_field(
        name="MiniMax Mode",
        value="""!minimax     - Enable MiniMax M2.1 + Kimi fallback
!minimax off - Disable MiniMax mode""",
        inline=False,
    )
    embed.add_field(
        name="Examples",
        value="""!opencode How do I fix the auth bug?
!dashboard setup 1
!dashboard assign opencode "Review auth"
!creative Generate an album cover prompt
!dashboard feedback opencode 5 "Great!"
!eco""",
        inline=False,
    )
    await ctx.send(embed=embed)


@bot.command(name="ping")
async def ping_cmd(ctx):
    await ctx.send(f"Pong! {round(bot.latency * 1000)}ms")


# MARS System Commands
@bot.command(name="mars", aliases=["mars_status"])
async def mars_cmd(ctx):
    """MARS system status - Multi-Agent RAG System"""
    from discord_bot.openrouter_connector import MARS_AVAILABLE

    if MARS_AVAILABLE:
        try:
            from mars import CHROMADB_AVAILABLE, SelfImprovementEngine

            chroma_status = (
                "Available" if CHROMADB_AVAILABLE else "Using Lightweight Mode"
            )

            # Check learning stats
            try:
                engine = SelfImprovementEngine()
                patterns = len(engine.patterns)
                suggestions = len(engine.suggestions)
            except:
                patterns = "N/A"
                suggestions = "N/A"

            embed = discord.Embed(
                title="MARS System Status",
                description="Multi-Agent RAG System - Full Path A Implementation",
                color=discord.Color.purple(),
            )
            embed.add_field(name="System", value="MARS v1.0.0", inline=True)
            embed.add_field(name="Memory Backend", value=chroma_status, inline=True)
            embed.add_field(name="Learning Patterns", value=str(patterns), inline=True)
            embed.add_field(
                name="Improvement Suggestions", value=str(suggestions), inline=True
            )
            embed.add_field(
                name="Components",
                value="Memory | Guardian | Orchestrator | Self-Improvement",
                inline=False,
            )
            embed.add_field(
                name="Score Dimensions",
                value="Code Quality, Security, Architecture, Correctness, Efficiency",
                inline=False,
            )
            embed.set_footer(text="Path A: In Progress | Week 1-5 Roadmap Active")
            await ctx.send(embed=embed)
        except Exception as e:
            await ctx.send(f"MARS status check failed: {e}")
    else:
        await ctx.send("MARS system initializing... (Path A components loading)")


@bot.command(name="mars_score", aliases=["mars_dimensions"])
async def mars_score_cmd(ctx):
    """Show MARS Score dimensions and thresholds"""
    embed = discord.Embed(
        title="MARS Score System",
        description="Quality scoring for agent artifacts (0.0 - 1.0)",
        color=discord.Color.gold(),
    )

    dimensions = [
        ("Code Quality", "25%", "Style, tests, error handling, docs"),
        ("Security", "25%", "Secrets, injection, auth, validation"),
        ("Architecture", "20%", "Patterns, scalability, maintainability"),
        ("Correctness", "20%", "Solves problem, edge cases, tested"),
        ("Efficiency", "10%", "Time/space complexity, caching"),
    ]

    for dim, weight, criteria in dimensions:
        embed.add_field(name=f"{dim} ({weight})", value=criteria, inline=True)

    embed.add_field(
        name="Thresholds",
        value="0.90+ = Production Ready\n0.70-0.89 = Minor Fixes\n0.50-0.69 = Major Revisions\n<0.50 = Reject",
        inline=False,
    )

    await ctx.send(embed=embed)


@bot.command(name="critique", aliases=["review"])
async def critique_cmd(ctx, *, message=None):
    """Request Guardian agent critique (AGT-003)

    Usage: !critique [code or description to review]
    """
    if not message:
        await ctx.send(
            "**Guardian Agent (AGT-003)**\n\n"
            "Usage: `!critique [code or description to review]`\n\n"
            "Guardian will analyze and provide MARS Score with:\n"
            "- Security review\n"
            "- Code quality assessment\n"
            "- Architecture feedback\n"
            "- Improvement suggestions"
        )
        return

    await ctx.send("Guardian is reviewing... 🔍")

    try:
        from mars.agents.guardian import GuardianAgent

        guardian = GuardianAgent()

        result = await guardian.critique_code(
            code=message, file_path="discord_review", target_agent_id="AGT-002"
        )

        score = result.mars_score or 0.0
        score_bar = "█" * int(score * 10) + "░" * (10 - int(score * 10))

        embed = discord.Embed(
            title="Guardian Critique Result",
            color=discord.Color.green() if score >= 0.7 else discord.Color.yellow(),
        )
        embed.add_field(
            name="MARS Score", value=f"`{score_bar}` {score:.2f}", inline=False
        )
        embed.add_field(
            name="Summary", value=result.summary or "Analysis complete", inline=False
        )

        if result.items:
            critiques = []
            for item in result.items[:5]:
                critiques.append(
                    f"**{item.severity.name}** ({item.category.value}): {item.message[:100]}"
                )
            embed.add_field(
                name=f"Critiques ({len(result.items)} total)",
                value="\n".join(critiques),
                inline=False,
            )

        await ctx.send(embed=embed)

    except Exception as e:
        await ctx.send(f"Guardian critique failed: {e}")


# Auto-respond in agent channels (no ! prefix needed)
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    # Check for @mentions
    if bot.user in message.mentions:
        # Remove mention from message
        content = message.content.replace(f"@{bot.user.name}", "").strip()
        if content:
            # Route to all agents
            await message.add_reaction("🤔")
            try:
                response = await route_message("molt", content)
                await message.channel.send(f"**Molt**: {response[:1900]}")
                await message.add_reaction("✅")
            except:
                await message.add_reaction("❌")
        return

    # Check if in agent channel
    channel_name = message.channel.name.lower()
    for emoji in ["💻", "🎵", "🎨", "📈", "📚", "🔒"]:
        channel_name = channel_name.replace(emoji, "").strip()

    # Auto-route in agent channels
    if channel_name in AGENTS:
        if not message.content.startswith("!"):
            await message.add_reaction("🤔")
            try:
                response = await route_message(channel_name, message.content)
                await message.channel.send(
                    f"**{channel_name.upper()}**: {response[:1900]}"
                )
                await message.add_reaction("✅")
            except Exception as e:
                await message.add_reaction("❌")

    await bot.process_commands(message)


# End-of-Day mode command (Kimi k2.5 with fallback)
@bot.command(name="eod", aliases=["kimi"])
async def eod_cmd(ctx, state: str | None = None):
    """Enable/disable end-of-day mode (Kimi k2.5 with fallback)

    Usage:
    - !eod on     → enable Kimi mode
    - !eod off    → disable Kimi mode
    - !eod        → show current status
    """
    if state is None:
        status = "ON (Kimi k2.5)" if is_end_of_day_mode() else "OFF"
        await ctx.send(f"EOD mode is currently: {status}")
        return

    s = state.lower()
    if s in ("on", "enable", "enabled", "true", "1"):
        msg = set_end_of_day_mode(True)
        await ctx.send(f"✅ {msg}")
    elif s in ("off", "disable", "disabled", "false", "0"):
        msg = set_end_of_day_mode(False)
        await ctx.send(f"✅ {msg}")
    else:
        await ctx.send("Usage: !eod [on|off] (or no arg to show status)")


@bot.command(name="minimax")
async def minimax_cmd(ctx, state: str | None = None):
    """MiniMax mode - Cost-effective AI with Kimi fallback

    Usage:
    !minimax      - Enable MiniMax M2.1 with Kimi fallback
    !minimax off  - Disable and return to defaults
    !minimax      - Show current MiniMax status
    """
    if state and state.lower() == "off":
        result = set_minimax_mode(enable=False)
        await ctx.send(f"**{result}**")
        return

    if is_minimax_mode():
        status = get_minimax_status()
        embed = discord.Embed(title="MiniMax Mode Status", color=discord.Color.blue())
        embed.add_field(
            name="Primary Model", value=f"`{status['primary_model']}`", inline=True
        )
        embed.add_field(
            name="Fallback", value=f"`{status['fallback_model']}`", inline=True
        )
        embed.add_field(name="Status", value="✅ Enabled", inline=False)
        await ctx.send(embed=embed)
    else:
        result = set_minimax_mode(enable=True)
        await ctx.send(
            f"**{result}**\n\n💡 Kimi k2.5 will be used as fallback for complex tasks."
        )


# ============ MARS COMMANDS ============


@bot.command(name="mars")
async def mars_cmd(ctx, subcommand: str = None):
    """MARS System commands

    Usage:
    !mars status     - Show MARS system status
    !mars index      - Index project documents
    !mars search     - Search project brain
    !mars health     - Show MARS health score
    !mars help       - Show MARS help
    """
    if not subcommand or subcommand.lower() in ["help", "h", "?"]:
        embed = discord.Embed(title="MARS Commands", color=discord.Color.purple())
        embed.add_field(
            name="!mars status", value="Show MARS system status", inline=False
        )
        embed.add_field(
            name="!mars index", value="Index all project documents", inline=False
        )
        embed.add_field(
            name="!mars search [query]", value="Search project brain", inline=False
        )
        embed.add_field(
            name="!mars health", value="Show MARS health score", inline=False
        )
        embed.add_field(
            name="!mars goals", value="Test goal orchestration", inline=False
        )
        await ctx.send(embed=embed)
        return

    sub = subcommand.lower()

    if sub == "status":
        embed = discord.Embed(title="MARS System Status", color=discord.Color.green())
        embed.add_field(name="Status", value="✅ Active", inline=True)
        embed.add_field(name="Version", value="1.0.0", inline=True)
        embed.add_field(name="Agents", value="5 Active + 4 Planned", inline=True)
        embed.add_field(
            name="Features", value="RAG, Vector Memory, Orchestrator", inline=False
        )
        await ctx.send(embed=embed)

    elif sub == "index":
        await ctx.send("🔄 Indexing project documents... (This may take a minute)")
        try:
            import sys

            sys.path.insert(0, str(Path(__file__).parent.parent / "backend" / "src"))
            from mars.memory import ProjectBrain

            brain = ProjectBrain()
            count = await brain.index_project()
            await ctx.send(f"✅ Indexed {count} files!")
        except Exception as e:
            await ctx.send(f"❌ Indexing failed: {e}")

    elif sub == "search":
        # Get query from context
        # For now, return usage
        await ctx.send("Usage: `!mars search [your question]`")

    elif sub == "health":
        try:
            from mars.memory import ProjectBrain

            brain = ProjectBrain()
            stats = await brain.get_stats()
            total = sum(
                stats.get("collections", {}).get(c, {}).get("count", 0)
                for c in stats.get("collections", {})
            )
            embed = discord.Embed(title="MARS Health", color=discord.Color.blue())
            embed.add_field(name="Indexed Documents", value=str(total), inline=True)
            embed.add_field(
                name="Collections",
                value=str(len(stats.get("collections", {}))),
                inline=True,
            )
            embed.add_field(name="Status", value="✅ Healthy", inline=True)
            await ctx.send(embed=embed)
        except Exception as e:
            await ctx.send(f"❌ Health check failed: {e}")

    elif sub == "goals":
        embed = discord.Embed(
            title="MARS Orchestration Test", color=discord.Color.blue()
        )
        embed.add_field(
            name="Test", value="Run `!mars goals [goal]` to test", inline=False
        )
        embed.add_field(
            name="Example",
            value="`!mars goals Build user authentication`",
            inline=False,
        )
        await ctx.send(embed=embed)

    else:
        await ctx.send(f"❌ Unknown MARS command: {subcommand}")


@bot.command(name="mars_search", aliases=["msearch"])
async def mars_search_cmd(ctx, *, query: str = None):
    """Search the MARS project brain

    Usage: !mars_search How do I implement authentication?
    """
    if not query:
        await ctx.send("Usage: `!mars_search [your question]`")
        return

    await ctx.send(f'🔍 Searching project brain for: "{query}"')

    try:
        import sys

        sys.path.insert(0, str(Path(__file__).parent.parent / "backend" / "src"))
        from mars.memory import query_project_brain

        results = await query_project_brain(query, n_results=3)

        if not results:
            await ctx.send("No relevant results found.")
            return

        embed = discord.Embed(
            title=f'Search Results for "{query}"', color=discord.Color.blue()
        )

        for i, r in enumerate(results[:5], 1):
            relevance = r.get("similarity", 0)
            embed.add_field(
                name=f"Result {i} ({relevance:.0%})",
                value=f"From: {r.get('filepath', 'unknown')}\n{r.get('content', '')[:150]}...",
                inline=False,
            )

        await ctx.send(embed=embed)

    except Exception as e:
        await ctx.send(f"❌ Search failed: {e}")


@bot.command(name="orchestrate", aliases=["orch"])
async def orchestrate_cmd(ctx, *, goal: str = None):
    """Test MARS orchestration with a goal

    Usage: !orchestrate Build a REST API for users
    """
    if not goal:
        await ctx.send("Usage: `!orchestrate [your goal]`")
        return

    await ctx.send(f'🎯 Orchestrating: "{goal}"')

    try:
        import sys

        sys.path.insert(0, str(Path(__file__).parent.parent / "backend" / "src"))
        from mars.orchestrator import orchestrate_goal

        result = await orchestrate_goal(goal)

        embed = discord.Embed(title="Orchestration Result", color=discord.Color.green())
        embed.add_field(name="Goal", value=goal[:100], inline=False)
        embed.add_field(
            name="Status", value=result.get("status", "unknown"), inline=True
        )
        embed.add_field(
            name="Tasks",
            value=f"{result.get('completed', 0)}/{result.get('total_tasks', 0)}",
            inline=True,
        )
        embed.add_field(
            name="Avg Score",
            value=f"{result.get('avg_mars_score', 0):.2f}"[:20],
            inline=True,
        )

        if "tasks" in result:
            task_list = "\n".join([t["title"][:50] for t in result["tasks"][:5]])
            embed.add_field(name="Tasks Created", value=task_list, inline=False)

        await ctx.send(embed=embed)

    except Exception as e:
        await ctx.send(f"❌ Orchestration failed: {e}")


@bot.command(name="critique")
async def critique_cmd(ctx, target_agent: str = None, *, task_description: str = None):
    """Request a critique from Guardian agent

    Usage: !critique opencode I implemented user auth
    """
    if not target_agent or not task_description:
        await ctx.send(
            "Usage: `!critique [agent] [description]`\nExample: `!critique opencode I implemented auth`"
        )
        return

    await ctx.send(f"🔍 Guardian critiquing {target_agent}'s work...")

    try:
        import sys

        sys.path.insert(0, str(Path(__file__).parent.parent / "backend" / "src"))
        from mars.agents.guardian import critique_artifact

        result = await critique_artifact(
            artifact_type="code",
            content=task_description,
            target_agent_id=target_agent.lower(),
        )

        embed = discord.Embed(title="Guardian Critique", color=discord.Color.orange())
        embed.add_field(name="Target", value=target_agent, inline=True)
        embed.add_field(
            name="MARS Score", value=f"{result.mars_score:.2f}", inline=True
        )
        embed.add_field(name="Status", value=result.status.upper(), inline=True)
        embed.add_field(
            name="Summary", value=result.summary[:500] or "No summary", inline=False
        )

        await ctx.send(embed=embed)

    except Exception as e:
        await ctx.send(f"❌ Critique failed: {e}")


@bot.command(name="agent_learn")
async def agent_learn_cmd(ctx, agent_id: str = None):
    """Show agent learning statistics

    Usage: !agent_learn opencode
    """
    if not agent_id:
        await ctx.send(
            "Usage: `!agent_learn [agent-id]`\nExample: `!agent_learn opencode`"
        )
        return

    try:
        import sys

        sys.path.insert(0, str(Path(__file__).parent.parent / "backend" / "src"))
        from mars.self_improvement import get_agent_learning_stats

        stats = get_agent_learning_stats(agent_id.upper())

        embed = discord.Embed(
            title=f"Learning Stats for {agent_id.upper()}", color=discord.Color.blue()
        )
        embed.add_field(
            name="Total Tasks", value=str(stats.get("total_tasks", 0)), inline=True
        )
        embed.add_field(
            name="Avg Success",
            value=f"{stats.get('avg_success_rate', 0.5):.0%}",
            inline=True,
        )
        embed.add_field(
            name="Patterns", value=str(stats.get("patterns_learned", 0)), inline=True
        )

        if "best_patterns" in stats:
            best = stats["best_patterns"]
            if best:
                best_text = "\n".join(
                    [f"{b['task_type']}: {b['success_rate']:.0%}" for b in best[:3]]
                )
                embed.add_field(name="Best At", value=best_text, inline=False)

        await ctx.send(embed=embed)

    except Exception as e:
        await ctx.send(f"❌ Failed to get stats: {e}")


if __name__ == "__main__":
    print("=" * 60)
    print("KLM V2 Discord Bot - Conversational AI + MARS")
    print("=" * 60)
    print("Commands:")
    print("  !opencode [msg] - Talk to OpenCode")
    print("  !molt [msg] - Talk to Molt")
    print("  !creative [msg] - Talk to Creative")
    print("  !bizdev [msg] - Talk to BizDev")
    print("  !historian [msg] - Talk to Historian")
    print("  !mars status - MARS system status")
    print("  !mars_search [query] - Search project brain")
    print("  !orchestrate [goal] - Test orchestration")
    print("  !critique [agent] [task] - Request critique")
    print("  !agent_learn [agent] - Show learning stats")
    print("=" * 60)
    bot.run(TOKEN)
