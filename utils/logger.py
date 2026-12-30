"""Logging utility for the single server."""
import discord
from datetime import datetime


class Logger:
    def __init__(self, bot):
        self.bot = bot

    def _get_log_channel(self):
        if not self.bot.config.LOG_CHANNEL_ID:
            return None
        return self.bot.get_channel(self.bot.config.LOG_CHANNEL_ID)

    async def send(self, title: str, description: str, color: int = 0x5865F2):
        channel = self._get_log_channel()
        if not channel:
            return
        embed = discord.Embed(
            title=title, description=description,
            color=color, timestamp=datetime.utcnow()
        )
        embed.set_footer(text="Infinite Targets Bot")
        try:
            await channel.send(embed=embed)
        except Exception:
            pass

    async def info(self, title: str, description: str = ""):
        await self.send(f"ℹ️ {title}", description, 0x5865F2)

    async def success(self, title: str, description: str = ""):
        await self.send(f"✅ {title}", description, 0x00FF00)

    async def warning(self, title: str, description: str = ""):
        await self.send(f"⚠️ {title}", description, 0xFFA500)

    async def error(self, title: str, description: str = ""):
        await self.send(f"❌ {title}", description, 0xFF0000)

    async def raid_alert(self, title: str, description: str = ""):
        await self.send(f"🚨 {title}", description, 0xFF0000)
