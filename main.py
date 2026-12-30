"""
Infinite Targets Bot - Discord.py Base
Single-server bot with handler-based cog loading.
Components organized by type with categories inside.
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
from utils.table import TableBuilder
from dashboard.server import DashboardServer


class Bot(commands.Bot):
    def __init__(self):
        intents = discord.Intents.all()

        super().__init__(
            command_prefix=config.PREFIX,
            intents=intents,
            help_command=None,
            allowed_mentions=discord.AllowedMentions(
                everyone=False, roles=True, users=True, repliedUser=True
            ),
            case_insensitive=True
        )

        self.config = config
        self.logger = Logger(self)
        self.db = Database(config.DB_PATH)
        self.table = TableBuilder()
        self.dashboard = DashboardServer(self)

        self.start_time = datetime.utcnow()

        # Collections like your JS bot
        self.prefix_commands_data = {}   # name -> command dict
        self.slash_commands_data = {}  # name -> command dict
        self.buttons_data = {}         # custom_id -> button handler
        self.select_menus_data = {}    # custom_id -> select handler
        self.modals_data = {}          # custom_id -> modal handler
        self.autocomplete_data = {}    # command_name -> autocomplete handler
        self.context_menus_data = {}   # name -> context menu handler

    async def setup_hook(self):
        await self.db.connect()

        # Load handlers (like your JS loadHandlers())
        handler_files = [
            "events", "prefix_commands", "slash_commands",
            "buttons", "select_menus", "modals", "autocomplete", "context_menus"
        ]

        for handler in handler_files:
            handler_path = os.path.join(os.path.dirname(__file__), "handlers", f"{handler}.py")
            if os.path.exists(handler_path):
                try:
                    module = __import__(f"handlers.{handler}", fromlist=["setup"])
                    if hasattr(module, "setup"):
                        await module.setup(self)
                    else:
                        module.load(self)
                    print(f"[HANDLER] {handler} loaded".cyan if hasattr(str, "cyan") else f"[HANDLER] {handler} loaded")
                except Exception as e:
                    print(f"[HANDLER ERROR] {handler}: {e}")
            else:
                print(f"[HANDLER] {handler}.py not found, skipping")

        # Sync slash commands for single server
        if config.AUTO_SYNC_SLASH and config.SERVER_ID:
            guild = discord.Object(id=config.SERVER_ID)
            self.tree.copy_global_to(guild=guild)
            await self.tree.sync(guild=guild)
            print(f"[SLASH] Synced commands to guild {config.SERVER_ID}")

        await self.dashboard.start()

    async def on_ready(self):
        print(f"\n{'='*50}")
        print(f"  Bot: {self.user} ({self.user.id})")
        print(f"  Guilds: {len(self.guilds)}")
        print(f"  Prefix: {config.PREFIX}")
        print(f"  Dashboard: http://{config.DASHBOARD_HOST}:{config.DASHBOARD_PORT}")
        print(f"{'='*50}\n")
        await self.logger.info("Bot started", f"Logged in as **{self.user}**")

    async def on_error(self, event_method, *args, **kwargs):
        await self.logger.error(f"Event Error: {event_method}")

    async def close(self):
        await self.logger.info("Bot shutting down...")
        await self.dashboard.stop()
        await self.db.close()
        await super().close()

    def run_bot(self):
        if not config.TOKEN:
            print("[FATAL] DISCORD_TOKEN not set!")
            sys.exit(1)
        try:
            super().run(config.TOKEN, reconnect=True)
        except discord.LoginFailure:
            print("[FATAL] Invalid Discord token.")
            sys.exit(1)


if __name__ == "__main__":
    bot = Bot()
    bot.run_bot()
