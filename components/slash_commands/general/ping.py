"""Slash ping command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="ping",
    description="Check bot latency",
)


async def execute(interaction: discord.Interaction):
    latency = round(interaction.client.latency * 1000)
    embed = discord.Embed(
        title="🏓 Pong!",
        description=f"Latency: `{latency}ms`",
        color=0x00FF00
    )
    await interaction.response.send_message(embed=embed)
