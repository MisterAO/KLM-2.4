"""
KLM V2 Discord Bot - Standalone Version
Run this to start the bot without cog issues
"""

import os
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
import discord
from discord.ext import commands

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")

intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    description="KLM V2 Multi-Agent AI Coordination Bot",
)


@bot.event
async def on_ready():
    print(f"[OK] Bot logged in as {bot.user}")
    print(f"[OK] Server: {GUILD_ID}")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching, name="KLM V2 agents collaborate"
        )
    )


@bot.command(name="commands", aliases=["h", "cmds"])
async def help_cmd(ctx):
    embed = discord.Embed(title="KLM V2 Bot Commands", color=discord.Color.blue())
    embed.add_field(
        name="Agent Commands", value="!status - Show agent dashboard", inline=False
    )
    embed.add_field(
        name="Coordination",
        value="!handoff - Cross-agent handoff\n!task - Task management",
        inline=False,
    )
    embed.add_field(name="Hub Commands", value="!hub - Hub integration", inline=False)
    await ctx.send(embed=embed)


@bot.command(name="status", aliases=["s"])
async def status_cmd(ctx):
    embed = discord.Embed(title="KLM V2 Agent Dashboard", color=discord.Color.green())
    agents = [
        ("OpenCode", "Backend, API, Infrastructure", "💻"),
        ("Molt", "Content, Processing", "🎵"),
        ("Creative", "Art, Music, Brand", "🎨"),
        ("BizDev", "Business, Finance", "📈"),
        ("Historian", "Documentation", "📚"),
    ]
    for name, desc, emoji in agents:
        embed.add_field(
            name=f"{emoji} {name}", value=f"_{desc}_\nStatus: 🔴 Offline", inline=False
        )
    await ctx.send(embed=embed)


@bot.command(name="ping")
async def ping_cmd(ctx):
    await ctx.send(f"Pong! 🏓 `{round(bot.latency * 1000)}ms`")


@bot.command(name="handoff")
async def handoff_cmd(ctx, from_agent=None, to_agent=None):
    if not from_agent or not to_agent:
        await ctx.send(
            "Usage: !handoff [from_agent] [to_agent]\nExample: !handoff opencode molt"
        )
        return
    await ctx.send(
        f"🔗 Handoff initiated: {from_agent} → {to_agent}\nPlease provide context in thread."
    )


@bot.command(name="task")
async def task_cmd(ctx, action=None, *, description=None):
    if action == "add" and description:
        await ctx.send(f"✅ Task added: {description}\nTrack in: #tasks")
    elif action == "list":
        await ctx.send("📋 Task list: #tasks")
    else:
        await ctx.send("Usage: !task add [description] | !task list")


@bot.command(name="hub")
async def hub_cmd(ctx, action=None):
    if action == "status":
        await ctx.send("📊 Cross-Chat Status: #cross-chat")
    elif action == "journal":
        await ctx.send("📓 Agent Journals: 90-Project-Board/AGENT_JOURNALS/")
    else:
        await ctx.send("📁 Hub Commands: !hub status | !hub journal")


if __name__ == "__main__":
    print("Starting KLM V2 Discord Bot...")
    bot.run(TOKEN)
