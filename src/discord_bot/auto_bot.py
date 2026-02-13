"""
KLM V2 Autonomous Agent Responder
Simply speaks to agents in channels - they respond automatically!
"""

import os
import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
import discord
from discord.ext import commands

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")

# Import agents
from discord_bot.openrouter_connector import AGENTS, route_message

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Channel name mappings (handle emojis)
CHANNEL_MAP = {
    "molt": "molt",
    "🎵-molt": "molt",
    "molt-1": "molt",
    "opencode": "opencode",
    "💻-opencode": "opencode",
    "opencode-1": "opencode",
    "creative": "creative",
    "🎨-creative": "creative",
    "creative-1": "creative",
    "bizdev": "bizdev",
    "📈-bizdev": "bizdev",
    "bizdev-1": "bizdev",
    "historian": "historian",
    "📚-historian": "historian",
    "historian-1": "historian",
}

AGENT_EMOJIS = {
    "molt": "🎵",
    "opencode": "💻",
    "creative": "🎨",
    "bizdev": "📈",
    "historian": "📚",
}

AGENT_ROLES = {
    "molt": "Production Manager",
    "opencode": "Lead Engineer",
    "creative": "Creative Director",
    "bizdev": "Business & Finance",
    "historian": "Documentation Lead",
}


@bot.event
async def on_ready():
    print(f"[OK] KLM V2 Autonomous Agents")
    print(f"[OK] Bot: {bot.user}")
    print(f"[OK] Guild: {GUILD_ID}")
    print(f"[OK] {len(AGENTS)} agents ready")
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.listening, name="you talk to agents"
        )
    )


# Auto-respond in agent channels
@bot.event
async def on_message(message):
    if message.author.bot:
        return

    content = message.content.strip()

    # Skip commands
    if content.startswith("!"):
        await bot.process_commands(message)
        return

    # Get channel name
    channel_name = message.channel.name.lower().strip()

    # Try to match channel to agent
    agent_name = None

    # Direct match
    if channel_name in CHANNEL_MAP:
        agent_name = CHANNEL_MAP[channel_name]
    else:
        # Try partial match
        for chan, agent in CHANNEL_MAP.items():
            if chan in channel_name or channel_name in chan:
                agent_name = agent
                break

    # If no match, check if this is an agent DM
    if not agent_name and message.guild is None:
        # DM to bot
        pass

    # If found agent channel, respond
    if agent_name and agent_name in AGENTS:
        emoji = AGENT_EMOJIS.get(agent_name, "🤖")

        # Add thinking reaction
        await message.add_reaction("🤔")

        try:
            response = await route_message(agent_name, content)

            # Create response
            response_text = f"{emoji} **{AGENT_ROLES.get(agent_name, agent_name).upper()}** responds:\n\n{response}"

            # Send response (handle long messages)
            if len(response_text) > 1900:
                chunks = [
                    response_text[i : i + 1900]
                    for i in range(0, len(response_text), 1900)
                ]
                for i, chunk in enumerate(chunks):
                    if i == 0:
                        await message.reply(chunk)
                    else:
                        await message.channel.send(chunk)
            else:
                await message.reply(response_text)

            await message.add_reaction("✅")

        except Exception as e:
            await message.add_reaction("❌")
            await message.channel.send(f"Error: {str(e)[:200]}")

    await bot.process_commands(message)


# ============ SIMPLE COMMANDS ============


@bot.command(name="hi")
async def hi_cmd(ctx):
    """Say hi to an agent"""
    await ctx.send(
        "Hi! Which agent do you want to talk to?\n!molt, !opencode, !creative, !bizdev, !historian"
    )


@bot.command(name="molt", aliases=["🎵"])
async def molt_cmd(ctx, *, message=None):
    """Chat with Molt"""
    if not message:
        await ctx.send(
            f"{AGENT_EMOJIS['molt']} **MOLT** - Production Manager\n\nJust talk to me in the #🎵-molt channel!"
        )
        return
    response = await route_message("molt", message)
    await ctx.send(response[:1900])


@bot.command(name="opencode", aliases=["💻", "code", "eng"])
async def opencode_cmd(ctx, *, message=None):
    """Chat with OpenCode"""
    if not message:
        await ctx.send(
            f"{AGENT_EMOJIS['opencode']} **OPENCODE** - Lead Engineer\n\nJust talk to me in the #💻-opencode channel!"
        )
        return
    response = await route_message("opencode", message)
    await ctx.send(response[:1900])


@bot.command(name="creative", aliases=["🎨", "art"])
async def creative_cmd(ctx, *, message=None):
    """Chat with Creative"""
    if not message:
        await ctx.send(
            f"{AGENT_EMOJIS['creative']} **CREATIVE** - Creative Director\n\nJust talk to me in the #🎨-creative channel!"
        )
        return
    response = await route_message("creative", message)
    await ctx.send(response[:1900])


@bot.command(name="bizdev", aliases=["📈", "biz", "finance"])
async def bizdev_cmd(ctx, *, message=None):
    """Chat with BizDev"""
    if not message:
        await ctx.send(
            f"{AGENT_EMOJIS['bizdev']} **BIZDEV** - Business & Finance\n\nJust talk to me in the #📈-bizdev channel!"
        )
        return
    response = await route_message("bizdev", message)
    await ctx.send(response[:1900])


@bot.command(name="historian", aliases=["📚", "doc", "docs"])
async def historian_cmd(ctx, *, message=None):
    """Chat with Historian"""
    if not message:
        await ctx.send(
            f"{AGENT_EMOJIS['historian']} **HISTORIAN** - Documentation\n\nJust talk to me in the #📚-historian channel!"
        )
        return
    response = await route_message("historian", message)
    await ctx.send(response[:1900])


@bot.command(name="agents", aliases=["list"])
async def agents_cmd(ctx):
    """List all agents"""
    embed = discord.Embed(title="KLM V2 AI Agents", color=discord.Color.blue())

    for name, emoji in AGENT_EMOJIS.items():
        role = AGENT_ROLES.get(name, name)
        agent = AGENTS.get(name)
        model = agent.model if agent else "unknown"
        embed.add_field(
            name=f"{emoji} !{name}",
            value=f"{role}\n_Just chat in #{emoji}-{name} channel!_",
            inline=False,
        )

    embed.set_footer(
        text="Tip: Just say hi to an agent in their channel and they'll respond!"
    )
    await ctx.send(embed=embed)


@bot.command(name="status")
async def status_cmd(ctx):
    """Show status"""
    embed = discord.Embed(title="Agent Status", color=discord.Color.green())

    for name, agent in AGENTS.items():
        emoji = AGENT_EMOJIS.get(name, "🤖")
        role = AGENT_ROLES.get(name, name)
        embed.add_field(
            name=f"{emoji} {name.upper()}",
            value=f"{role}\nModel: {agent.model.split('/')[-1]}",
            inline=True,
        )

    await ctx.send(embed=embed)


@bot.command(name="klmhelp", aliases=["h", "commands", "cmds"])
async def help_cmd(ctx):
    """Show help"""
    embed = discord.Embed(title="KLM V2 Bot Commands", color=discord.Color.blue())

    embed.add_field(
        name="Talk to Agents",
        value="Just say hi in their channel!\n#🎵-molt, #💻-opencode, #🎨-creative, #📈-bizdev, #📚-historian",
        inline=False,
    )

    embed.add_field(
        name="Quick Commands",
        value="""!molt [msg] - Talk to Molt
!opencode [msg] - Talk to OpenCode
!creative [msg] - Talk to Creative
!bizdev [msg] - Talk to BizDev
!historian [msg] - Talk to Historian
!agents - List all agents
!status - Show status""",
        inline=False,
    )

    embed.set_footer(
        text="Tip: Just chat directly in agent channels - they'll respond!"
    )
    await ctx.send(embed=embed)


if __name__ == "__main__":
    print("=" * 60)
    print("KLM V2 Autonomous Agent Responder")
    print("=" * 60)
    print("Just talk to agents in their channels!")
    print("Commands: !molt, !opencode, !creative, !bizdev, !historian")
    print("=" * 60)
    bot.run(TOKEN)
