"""
KLM V2 Discord Bot - System Cog (Help, Status, etc.)
"""

import discord
from discord.ext import commands
import json
import os
from pathlib import Path


class SystemCog(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.hub_path = Path(__file__).parent.parent.parent / "90-Project-Board"

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"[SYSTEM] Cog loaded: SystemCog")

    @commands.command(name="help", aliases=["h"])
    async def help_cmd(self, ctx):
        """Show help"""
        embed = discord.Embed(title="KLM V2 Bot Commands", color=discord.Color.blue())

        embed.add_field(name="Agent Commands", value="", inline=False)
        embed.add_field(name="!status", value="Show agent dashboard", inline=True)
        embed.add_field(name="!agent [name]", value="Get agent info", inline=True)

        embed.add_field(name="Coordination", value="", inline=False)
        embed.add_field(
            name="!handoff [from] [to]", value="Initiate handoff", inline=True
        )
        embed.add_field(name="!task add [desc]", value="Add task", inline=True)
        embed.add_field(name="!task list", value="List tasks", inline=True)

        embed.add_field(name="Hub Commands", value="", inline=False)
        embed.add_field(name="!hub read [file]", value="Read hub file", inline=True)
        embed.add_field(name="!hub journal [agent]", value="Show journal", inline=True)
        embed.add_field(name="!hub metrics", value="Show metrics", inline=True)

        await ctx.send(embed=embed)

    @commands.command(name="status", aliases=["s"])
    async def status_cmd(self, ctx):
        """Show agent dashboard"""
        embed = discord.Embed(
            title="KLM V2 Agent Dashboard", color=discord.Color.green()
        )

        agents = [
            ("OpenCode", "Backend, API, Infrastructure", "💻"),
            ("Molt", "Content, Processing", "🎵"),
            ("Creative", "Art, Music, Brand", "🎨"),
            ("BizDev", "Business, Finance", "📈"),
            ("Historian", "Documentation", "📚"),
        ]

        for name, desc, emoji in agents:
            embed.add_field(
                name=f"{emoji} {name}",
                value=f"_{desc}_\nStatus: 🔴 Offline",
                inline=False,
            )

        embed.set_footer(
            text="Use !status to update | Powered by KLM V2 Collective Hub"
        )

        await ctx.send(embed=embed)

    @commands.command(name="ping")
    async def ping_cmd(self, ctx):
        """Bot latency"""
        await ctx.send(f"Pong! 🏓 `{round(self.bot.latency * 1000)}ms`")


async def setup(bot):
    await bot.add_cog(SystemCog(bot))
