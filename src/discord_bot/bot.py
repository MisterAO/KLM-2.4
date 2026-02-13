"""
KLM V2 Discord Bot - Main Entry Point

A multi-agent coordination bot for the KLM V2 AI Agent Hub Discord server.

Usage:
    python -m discord_bot.bot
"""

import os
import sys
import logging
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

from dotenv import load_dotenv
import discord
from discord.ext import commands

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Bot configuration
BOT_TOKEN = os.getenv("DISCORD_TOKEN")
GUILD_ID = os.getenv("DISCORD_GUILD_ID")


class KLMV2Bot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        intents.members = True

        super().__init__(
            command_prefix="!",
            intents=intents,
            description="KLM V2 Multi-Agent AI Coordination Bot",
            help_command=None,
        )

    async def setup_hook(self):
        """Load cogs"""
        logger.info("Loading cogs...")

        # Load available cogs
        await self.load_extension("discord_bot.cogs.system_cog")

        logger.info("Cogs loaded")

    async def on_ready(self):
        """Bot is ready"""
        logger.info(f"✅ Bot logged in as {self.user}")
        logger.info(f"📊 Serving in {len(self.guilds)} servers")

        # Set presence
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching, name="KLM V2 agents collaborate"
            )
        )

    async def on_message(self, message):
        """Handle messages"""
        if message.author.bot:
            return
        await self.process_commands(message)


def main():
    """Main entry point"""
    if not BOT_TOKEN:
        logger.error("❌ DISCORD_TOKEN not found in environment variables!")
        logger.info("Please copy .env.example to .env and add your bot token")
        sys.exit(1)

    logger.info("Starting KLM V2 Discord Bot...")
    bot = KLMV2Bot()
    bot.run(BOT_TOKEN, log_handler=None)


if __name__ == "__main__":
    main()
