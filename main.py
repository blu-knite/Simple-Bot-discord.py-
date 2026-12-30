"""
Infinite Targets Bot - Discord.py Base
Single-server bot with modular cog loading by type.
"""
import discord
from discord.ext import commands
import asyncio
import os
import sys
from datetime import datetime

from config import config
from utils.logger import Logger
from utils.database import Database
from dashboard.server import DashboardServer


class Bot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.all()

        super().__init__(
            command_prefix=config.PREFIX,
            intents=intents,
            help_command=None,
            allowed_mentions=discord.AllowedMentions(
                everyone=False,
                roles=True,
                users=True,
                replied_user=True
            ),
            case_insensitive=True
        )

        self.config = config
        self.logger = Logger(self)
        self.db = Database(config.DB_PATH)
        self.dashboard = DashboardServer(self)

        self.start_time = datetime.utcnow()
        self._cog_types = [
            "events",
            "prefix", 
            "slash",
            "buttons",
            "select_menus",
            "modals",
            "autocomplete",
            "context_menus"
        ]

    async def setup_hook(self):
        """Load all cogs before login."""
        await self.db.connect()
        await self._load_all_cogs()

        # Sync slash commands for the single server
        if config.AUTO_SYNC_SLASH and config.SERVER_ID:
            guild = discord.Object(id=config.SERVER_ID)
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            print(f"[SLASH] Synced commands to guild {config.SERVER_ID}")

        # Start dashboard
        await self.dashboard.start()

    async def _load_all_cogs(self):
        """Auto-load cogs from each type folder."""
        base_path = os.path.join(os.path.dirname(__file__), "cogs")

        for cog_type in self._cog_types:
            folder = os.path.join(base_path, cog_type)
            if not os.path.isdir(folder):
                continue

            for filename in sorted(os.listdir(folder)):
                if not filename.endswith(".py") or filename.startswith("_"):
                    continue

                cog_name = filename[:-3]
                module_path = f"cogs.{cog_type}.{cog_name}"

                try:
                    await self.load_extension(module_path)
                    print(f"[COG] {cog_type}/{cog_name} loaded".ljust(40) + "✅")
                except Exception as e:
                    print(f"[COG] {cog_type}/{cog_name} failed".ljust(40) + f"❌ {e}")

    async def on_ready(self):
        """Called when bot is fully ready."""
        print(f"\n{'='*50}")
        print(f"  Bot: {self.user} ({self.user.id})")
        print(f"  Guilds: {len(self.guilds)}")
        print(f"  Prefix: {config.PREFIX}")
        print(f"  Dashboard: http://{config.DASHBOARD_HOST}:{config.DASHBOARD_PORT}")
        print(f"{'='*50}\n")

        await self.logger.info("Bot started", f"Logged in as **{self.user}**")

    async def on_error(self, event_method, *args, **kwargs):
        """Global error handler."""
        await self.logger.error(f"Event Error: {event_method}")

    async def close(self):
        """Graceful shutdown."""
        await self.logger.info("Bot shutting down...")
        await self.dashboard.stop()
        await self.db.close()
        await super().close()

    def run_bot(self):
        """Entry point."""
        if not config.TOKEN:
            print("[FATAL] DISCORD_TOKEN not set! Check your .env file.")
            sys.exit(1)

        try:
            super().run(config.TOKEN, reconnect=True)
        except discord.LoginFailure:
            print("[FATAL] Invalid Discord token.")
            sys.exit(1)


if __name__ == "__main__":
    bot = Bot()
    bot.run_bot()
