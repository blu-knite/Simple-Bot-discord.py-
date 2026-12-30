"""Ban slash command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="ban",
    description="Ban a member",
)
permissions = ["ban_members"]


async def execute(interaction: discord.Interaction, member: discord.Member, reason: str = "No reason provided", delete_days: int = 0):
    if member.top_role >= interaction.user.top_role:
        return await interaction.response.send_message("❌ You cannot ban this member.", ephemeral=True)

    await member.ban(reason=reason, delete_message_days=delete_days)
    await interaction.client.logger.send(
        "🔨 Member Banned",
        f"**User:** {member.mention}\n**By:** {interaction.user.mention}\n**Reason:** {reason}",
        0xFF0000
    )
    await interaction.response.send_message(f"🔨 Banned {member.mention}", ephemeral=True)
