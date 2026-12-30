"""Balance slash command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="balance",
    description="Check your balance",
)


async def _get_balance(db, user_id: int) -> int:
    row = await db.fetchone("SELECT value FROM settings WHERE key = ?", (f"balance_{user_id}",))
    return int(row["value"]) if row else 0


async def execute(interaction: discord.Interaction, member: discord.Member = None):
    member = member or interaction.user
    bal = await _get_balance(interaction.client.db, member.id)
    embed = discord.Embed(
        title=f"💰 {member.display_name}'s Balance",
        description=f"**{bal:,}** coins",
        color=0xFFD700
    )
    await interaction.response.send_message(embed=embed)
