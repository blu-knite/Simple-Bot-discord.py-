"""Kick slash command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="kick",
    description="Kick a member",
)
permissions = ["kick_members"]


async def execute(interaction: discord.Interaction, member: discord.Member, reason: str = "No reason provided"):
    if member.top_role >= interaction.user.top_role:
        return await interaction.response.send_message("❌ You cannot kick this member.", ephemeral=True)

    await member.kick(reason=reason)
    await interaction.client.logger.send(
        "👢 Member Kicked",
        f"**User:** {member.mention}\n**By:** {interaction.user.mention}\n**Reason:** {reason}",
        0xFF9900
    )
    await interaction.response.send_message(f"👢 Kicked {member.mention}", ephemeral=True)
