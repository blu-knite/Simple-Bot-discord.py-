"""Clear messages slash command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="clear",
    description="Clear messages",
)
permissions = ["manage_messages"]


async def execute(interaction: discord.Interaction, amount: int):
    if not 1 <= amount <= 100:
        return await interaction.response.send_message("Amount must be between 1 and 100.", ephemeral=True)

    await interaction.response.defer(ephemeral=True)
    deleted = await interaction.channel.purge(limit=amount)
    await interaction.followup.send(f"🗑️ Deleted `{len(deleted)}` messages.", ephemeral=True)
