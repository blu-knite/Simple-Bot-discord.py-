"""Bot info slash command."""
import discord
from discord import app_commands
from datetime import datetime


data = app_commands.Command(
    name="botinfo",
    description="Show bot information",
)


async def execute(interaction: discord.Interaction):
    bot = interaction.client
    from utils.helpers import format_duration
    uptime = format_duration(int((datetime.utcnow() - bot.start_time).total_seconds()))

    embed = discord.Embed(title=f"🤖 {bot.user.name}", color=0x5865F2)
    embed.set_thumbnail(url=bot.user.display_avatar.url)
    embed.add_field(name="Uptime", value=uptime, inline=True)
    embed.add_field(name="Latency", value=f"{round(bot.latency * 1000)}ms", inline=True)
    embed.add_field(name="Guilds", value=len(bot.guilds), inline=True)
    embed.add_field(name="Prefix Commands", value=len(bot.prefix_commands_data), inline=True)
    embed.add_field(name="Slash Commands", value=len(bot.slash_commands_data), inline=True)
    embed.add_field(name="Library", value=f"discord.py {discord.__version__}", inline=True)
    await interaction.response.send_message(embed=embed)
