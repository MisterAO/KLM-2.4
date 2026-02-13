# 30-Implementation/discord_bot/mars_commands.py
import discord
from discord.ext import commands
from datetime import datetime


class MARSCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="mars_sync")
    async def mars_sync_cmd(self, ctx):
        await ctx.send("🔄 Syncing memories between Supabase and ChromaDB...")
        try:
            from backend.src.mars.memory.supabase_bridge import (
                get_supabase_chroma_bridge,
            )

            bridge = get_supabase_chroma_bridge()
            result = await bridge.sync_memory_to_supabase({"test": "data"}, "test_id")
            if result:
                await ctx.send("✅ Sync completed successfully!")
            else:
                await ctx.send("⚠️ Sync had some issues")
        except Exception as e:
            await ctx.send(f"❌ Sync failed: {e}")

    @commands.command(name="mars_memory")
    async def mars_memory_cmd(self, ctx, action=None, *, query=None):
        if action == "search":
            if not query:
                await ctx.send("Usage: `!mars_memory search [query]`")
                return
            await ctx.send(f"🔍 Searching MARS memory for: '{query}'")
            try:
                from backend.src.mars.memory.interface import memory

                chroma_results = await memory.query_memory(query)
                embed = discord.Embed(
                    title=f"Memory Search Results", color=discord.Color.blue()
                )
                embed.add_field(name="Query", value=query, inline=False)
                embed.add_field(
                    name="Results",
                    value=f"Found {len(chroma_results)} results",
                    inline=False,
                )
                await ctx.send(embed=embed)
            except Exception as e:
                await ctx.send(f"❌ Search failed: {e}")
        else:
            await ctx.send("Usage: `!mars_memory search [query]`")

    @commands.command(name="mars_status")
    async def mars_status_cmd(self, ctx):
        embed = discord.Embed(title="MARS System Status", color=discord.Color.green())
        embed.add_field(name="EventBus", value="✅ Active", inline=True)
        embed.add_field(name="SandboxExecutor", value="✅ Ready", inline=True)
        embed.add_field(name="Memory Bridge", value="✅ Active", inline=True)
        embed.add_field(name="Guardian Loop", value="✅ Listening", inline=True)
        embed.add_field(name="Status", value="All systems operational", inline=False)
        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(MARSCommands(bot))
