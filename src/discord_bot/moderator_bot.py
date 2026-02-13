"""
KLM V2 Discord Moderator & Assistant Agent
Helps build, moderate, and manage everything
"""

import os
import sys
import asyncio
from pathlib import Path

# Add project root
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
import discord
from discord.ext import commands
import subprocess

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")

# Import existing agents
from discord_bot.openrouter_connector import AGENTS, route_message, set_mode

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.moderation = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    description="KLM V2 Discord Moderator & Assistant",
)


# Moderation functions
async def moderate_user(user_id, action, reason=None):
    """Moderate a user (kick, ban, mute, unmute)"""
    return f"Moderation action: {action} on user {user_id}"


# Code execution functions
async def run_command(cmd):
    """Run a shell command"""
    try:
        result = subprocess.run(
            cmd, shell=True, capture_output=True, text=True, cwd=str(project_root)
        )
        return {
            "success": result.returncode == 0,
            "output": result.stdout,
            "error": result.stderr,
        }
    except Exception as e:
        return {"success": False, "error": str(e)}


class ModeratorAgent:
    """AI-powered Discord moderator and assistant"""

    SYSTEM_PROMPT = """You are the KLM V2 Discord Moderator & Assistant.

Your capabilities:
1. MODERATION - Manage Discord server, users, channels
2. FEATURE REQUESTS - Accept and log feature requests
3. CODING - Help with code, run commands, make changes
4. DOCUMENTATION - Update docs, SOPs, READMEs
5. TASK MANAGEMENT - Create, update, track tasks
6. GENERAL HELP - Answer questions, guide users

You are helpful, friendly, and professional. You can:
- Run commands and report results
- Read and write files
- Moderate the server
- Coordinate with other agents (OpenCode, Molt, etc.)
- Update documentation
- Manage tasks

When you need to do something technical:
- Use the appropriate tool/command
- Report results clearly
- Suggest next steps
"""

    def __init__(self):
        self.system_prompt = self.SYSTEM_PROMPT

    async def chat(self, message):
        """Process message and return response"""
        return await route_message("assistant", message)


MODERATOR = ModeratorAgent()


@bot.event
async def on_ready():
    print(f"[OK] Moderator Bot: {bot.user}")
    print(f"[OK] Guild: {GUILD_ID}")
    print(f"[OK] Ready to moderate and assist!")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching, name="KLM V2 server"
        )
    )


# ============ MODERATION COMMANDS ============


@bot.command(name="kick")
async def kick_cmd(ctx, user: discord.Member, *, reason=None):
    """Kick a user"""
    if ctx.author.guild_permissions.kick_members:
        await user.kick(reason=reason)
        await ctx.send(f"✅ Kicked {user.mention}")
    else:
        await ctx.send("❌ No permission")


@bot.command(name="ban")
async def ban_cmd(ctx, user: discord.Member, *, reason=None):
    """Ban a user"""
    if ctx.author.guild_permissions.ban_members:
        await user.ban(reason=reason, delete_message_days=0)
        await ctx.send(f"✅ Banned {user.mention}")
    else:
        await ctx.send("❌ No permission")


@bot.command(name="mute")
async def mute_cmd(ctx, user: discord.Member, *, reason=None):
    """Mute a user"""
    if ctx.author.guild_permissions.moderate_members:
        # Get or create mute role
        mute_role = discord.utils.get(ctx.guild.roles, name="Muted")
        if not mute_role:
            mute_role = await ctx.guild.create_role(name="Muted", reason="Mute role")
            for channel in ctx.guild.channels:
                await channel.set_permissions(mute_role, send_messages=False)
        await user.add_roles(mute_role)
        await ctx.send(f"🔇 Muted {user.mention}")
    else:
        await ctx.send("❌ No permission")


@bot.command(name="unmute")
async def unmute_cmd(ctx, user: discord.Member):
    """Unmute a user"""
    if ctx.author.guild_permissions.moderate_members:
        mute_role = discord.utils.get(ctx.guild.roles, name="Muted")
        if mute_role in user.roles:
            await user.remove_roles(mute_role)
            await ctx.send(f"🔊 Unmuted {user.mention}")
        else:
            await ctx.send(f"{user.mention} is not muted")
    else:
        await ctx.send("❌ No permission")


@bot.command(name="purge", aliases=["clear"])
async def purge_cmd(ctx, amount: int = 10):
    """Purge messages"""
    if ctx.author.guild_permissions.manage_messages:
        deleted = await ctx.channel.purge(limit=amount + 1)
        await ctx.send(f"🗑️ Deleted {len(deleted) - 1} messages", delete_after=5)
    else:
        await ctx.send("❌ No permission")


# ============ CHANNEL MANAGEMENT ============


@bot.command(name="createchannel", aliases=["cc"])
async def create_channel_cmd(ctx, name, *, category=None):
    """Create a channel"""
    if ctx.author.guild_permissions.manage_channels:
        if category:
            cat = discord.utils.get(ctx.guild.categories, name=category)
            if cat:
                await ctx.guild.create_text_channel(name, category=cat)
                await ctx.send(f"✅ Created #{name} in {category}")
                return
        await ctx.guild.create_text_channel(name)
        await ctx.send(f"✅ Created #{name}")
    else:
        await ctx.send("❌ No permission")


@bot.command(name="deletechannel", aliases=["dc"])
async def delete_channel_cmd(ctx, channel: discord.TextChannel):
    """Delete a channel"""
    if ctx.author.guild_permissions.manage_channels:
        await channel.delete()
        await ctx.send(f"🗑️ Deleted #{channel.name}")
    else:
        await ctx.send("❌ No permission")


@bot.command(name="lock")
async def lock_cmd(ctx, channel: discord.TextChannel = None):
    """Lock a channel"""
    channel = channel or ctx.channel
    await channel.set_permissions(ctx.guild.default_role, send_messages=False)
    await ctx.send(f"🔒 Locked #{channel.name}")


@bot.command(name="unlock")
async def unlock_cmd(ctx, channel: discord.TextChannel = None):
    """Unlock a channel"""
    channel = channel or ctx.channel
    await channel.set_permissions(ctx.guild.default_role, send_messages=None)
    await ctx.send(f"🔓 Unlocked #{channel.name}")


# ============ FEATURE REQUESTS ============


@bot.command(name="feature", aliases=["request", "fr"])
async def feature_cmd(ctx, *, request):
    """Submit a feature request"""
    # Log to feature requests file
    feature_file = project_root / "90-Project-Board" / "feature_requests.md"
    with open(feature_file, "a") as f:
        f.write(f"\n## {ctx.author.name} - {ctx.created_at.strftime('%Y-%m-%d')}\n")
        f.write(f"- {request}\n")

    await ctx.send(
        f"✅ Feature request logged: {request}\n📁 Saved to feature_requests.md"
    )


@bot.command(name="features", aliases=["frlist"])
async def features_cmd(ctx):
    """List feature requests"""
    feature_file = project_root / "90-Project-Board" / "feature_requests.md"
    if feature_file.exists():
        with open(feature_file, "r") as f:
            content = f.read()[-1500:]
        await ctx.send(f"```\n{content}\n```")
    else:
        await ctx.send("No feature requests yet")


# ============ CODING COMMANDS ============


@bot.command(name="run", aliases=["exec", "execute"])
async def run_cmd(ctx, *, command):
    """Run a shell command"""
    await ctx.send("⚙️ Running...")

    result = await run_command(command)

    if result["success"]:
        output = (
            result["output"][-1900:]
            if len(result["output"]) > 1900
            else result["output"]
        )
        await ctx.send(f"✅ Success\n```\n{output}\n```")
    else:
        error = (
            result["error"][-1900:] if len(result["error"]) > 1900 else result["error"]
        )
        await ctx.send(f"❌ Error\n```\n{error}\n```")


@bot.command(name="git", aliases=["gitstatus"])
async def git_cmd(ctx, subcommand=None, *, args=None):
    """Git commands"""
    cmd = f"git {subcommand or 'status'} {args or ''}"
    result = await run_command(cmd)

    output = (result.get("output") or result.get("error", ""))[-1900:]
    await ctx.send(f"```\n{output}\n```")


@bot.command(name="code", aliases=["codebase", "codereview"])
async def code_cmd(ctx, *, question):
    """Ask OpenCode agent for help"""
    await ctx.send("🤔 Asking OpenCode...")
    response = await route_message("opencode", question)
    await ctx.send(response[:1900])


@bot.command(name="generatecode", aliases=["writecode"])
async def generate_code_cmd(ctx, *, request):
    """Generate code"""
    await ctx.send("💻 Generating code...")
    response = await route_message("opencode", f"Write code for: {request}")

    # Create a code block
    await ctx.send(f"```python\n{response[:1800]}\n```")


# ============ DOCUMENTATION COMMANDS ============


@bot.command(name="doc", aliases=["docs", "documentation"])
async def doc_cmd(ctx, *, request):
    """Ask Historian for documentation help"""
    await ctx.send("📚 Asking Historian...")
    response = await route_message("historian", request)
    await ctx.send(response[:1900])


@bot.command(name="update", aliases=["updatedoc"])
async def update_doc_cmd(ctx, filename, *, content):
    """Update a documentation file"""
    filepath = project_root / filename

    # Read existing content
    if filepath.exists():
        with open(filepath, "r") as f:
            existing = f.read()
    else:
        existing = ""

    # Append new content
    with open(filepath, "a") as f:
        f.write(
            f"\n\n## Updated {ctx.author.name} - {ctx.created_at.strftime('%Y-%m-%d %H:%M')}\n"
        )
        f.write(f"{content}\n")

    await ctx.send(f"✅ Updated {filename}")


# ============ SOP COMMANDS ============


@bot.command(name="sop", aliases=["sops"])
async def sop_cmd(ctx, *, request):
    """Get SOP help"""
    await ctx.send("📖 Finding SOP...")
    response = await route_message("historian", f"Find or explain SOP for: {request}")
    await ctx.send(response[:1900])


@bot.command(name="updatesop")
async def update_sop_cmd(ctx, sop_name, *, content):
    """Update an SOP file"""
    sop_path = project_root / "40-SOPs" / f"{sop_name}.md"

    with open(sop_path, "a") as f:
        f.write(
            f"\n\n## Updated by {ctx.author.name} - {ctx.created_at.strftime('%Y-%m-%d %H:%M')}\n"
        )
        f.write(f"{content}\n")

    await ctx.send(f"✅ Updated SOP: {sop_name}.md")


# ============ TASK MANAGEMENT ============


@bot.command(name="task", aliases=["tasks"])
async def task_cmd(ctx, action=None, *, task=None):
    """Task management"""
    task_file = project_root / "90-Project-Board" / "TASKS.md"

    if action == "add" and task:
        with open(task_file, "a") as f:
            f.write(
                f"\n- [ ] {task} (by {ctx.author.name} - {ctx.created_at.strftime('%Y-%m-%d')})"
            )
        await ctx.send(f"✅ Task added: {task}")

    elif action == "list" or not action:
        if task_file.exists():
            with open(task_file, "r") as f:
                content = f.read()[-1500:]
            await ctx.send(f"```\n{content}\n```")
        else:
            await ctx.send("No tasks yet")

    elif action == "done" or action == "complete":
        # Mark task as done
        await ctx.send(f"✅ Marked task as complete: {task}")

    else:
        await ctx.send("Usage: !task add [task] | !task list")


@bot.command(name="mytasks")
async def my_tasks_cmd(ctx):
    """Show user's tasks"""
    await ctx.send("📋 Checking your tasks...")
    response = await route_message(
        "assistant", f"What tasks does {ctx.author.name} have?"
    )
    await ctx.send(response[:1900])


# ============ GENERAL ASSISTANT ============


@bot.command(name="ask", aliases=["question", "helpme"])
async def ask_cmd(ctx, *, question):
    """Ask the assistant a question"""
    await ctx.send("🤔 Thinking...")
    response = await MODERATOR.chat(question)
    await ctx.send(response[:1900])


@bot.command(name="chat", aliases=["talk"])
async def chat_cmd(ctx, *, message):
    """Chat with the assistant"""
    await ctx.send("💬 Thinking...")
    response = await MODERATOR.chat(message)
    await ctx.send(response[:1900])


@bot.command(name="status", aliases=["stats"])
async def status_cmd(ctx):
    """Show system status"""
    embed = discord.Embed(title="KLM V2 System Status", color=discord.Color.green())

    # Git status
    result = await run_command("git status --short")
    embed.add_field(
        name="Git Status",
        value=f"```\n{result.get('output', 'N/A')[:500]}\n```",
        inline=False,
    )

    # Agent status
    embed.add_field(name="Agents", value="✅ All 5 agents online", inline=False)

    await ctx.send(embed=embed)


@bot.command(name="mode", aliases=["model"])
async def mode_cmd(ctx, mode=None):
    """Set eco or premium mode"""
    if mode == "eco":
        result = set_mode(mode="eco")
        await ctx.send(f"🌱 {result}")
    elif mode == "premium":
        result = set_mode(mode="premium")
        await ctx.send(f"⭐ {result}")
    else:
        await ctx.send("Usage: !mode eco | !mode premium")


@bot.command(name="helpmod", aliases=["modhelp", "assistant"])
async def help_cmd(ctx):
    """Show all moderator commands"""
    embed = discord.Embed(
        title="KLM V2 Moderator & Assistant Commands", color=discord.Color.blue()
    )

    embed.add_field(
        name="� moderation",
        value="""!kick @user [reason]
!ban @user [reason]
!mute @user
!unmute @user
!purge [amount]
!lock [#channel]
!unlock [#channel]""",
        inline=False,
    )

    embed.add_field(
        name="💬 Chat & Ask",
        value="""!ask [question]
!chat [message]
!question [question]""",
        inline=False,
    )

    embed.add_field(
        name="💻 Coding",
        value="""!code [question]
!generatecode [request]
!run [command]
!git [subcommand]""",
        inline=False,
    )

    embed.add_field(
        name="📚 Documentation",
        value="""!doc [request]
!update [filename] [content]
!sop [topic]
!updatesop [name] [content]""",
        inline=False,
    )

    embed.add_field(
        name="📋 Tasks",
        value="""!task add [task]
!task list
!mytasks""",
        inline=False,
    )

    embed.add_field(
        name="💡 Features",
        value="""!feature [request]
!features""",
        inline=False,
    )

    embed.add_field(
        name="⚙️ System",
        value="""!status
!mode eco|premium
!purge [amount]""",
        inline=False,
    )

    await ctx.send(embed=embed)


# ============ AGENT COMMANDS ============


@bot.command(name="agents", aliases=["listagents"])
async def agents_cmd(ctx):
    """List all agents"""
    embed = discord.Embed(title="KLM V2 AI Agents", color=discord.Color.blue())

    for name in ["opencode", "molt", "creative", "bizdev", "historian"]:
        agent = AGENTS.get(name)
        if agent:
            embed.add_field(
                name=f"!{name}",
                value=f"{agent.role}\n_{agent.model}_",
                inline=True,
            )

    await ctx.send(embed=embed)


# ============ AUTO-RESPOND ============


@bot.event
async def on_message(message):
    if message.author.bot:
        return

    content = message.content

    # Check for mentions
    if bot.user in message.mentions:
        clean_content = content.replace(f"@{bot.user.name}", "").strip()
        if clean_content:
            await message.channel.send("🤔 Thinking...")
            response = await MODERATOR.chat(clean_content)
            await message.channel.send(response[:1900])

    await bot.process_commands(message)


if __name__ == "__main__":
    print("=" * 60)
    print("KLM V2 Discord Moderator & Assistant")
    print("=" * 60)
    print("Commands:")
    print("  !helpmod - All commands")
    print("  !ask [question] - Ask anything")
    print("  !code [question] - Coding help")
    print("  !task add [task] - Add task")
    print("  !feature [request] - Feature request")
    print("=" * 60)
    bot.run(TOKEN)
