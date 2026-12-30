"""Pay slash command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="pay",
    description="Pay someone coins",
)


async def _get_balance(db, user_id: int) -> int:
    row = await db.fetchone("SELECT value FROM settings WHERE key = ?", (f"balance_{user_id}",))
    return int(row["value"]) if row else 0


async def _set_balance(db, user_id: int, amount: int):
    await db.execute(
        "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)",
        (f"balance_{user_id}", str(amount))
    )


async def execute(interaction: discord.Interaction, member: discord.Member, amount: int):
    if amount <= 0:
        return await interaction.response.send_message("❌ Amount must be positive.", ephemeral=True)
    if member.id == interaction.user.id:
        return await interaction.response.send_message("❌ You can't pay yourself.", ephemeral=True)

    db = interaction.client.db
    sender_bal = await _get_balance(db, interaction.user.id)
    if sender_bal < amount:
        return await interaction.response.send_message("❌ Insufficient funds.", ephemeral=True)

    await _set_balance(db, interaction.user.id, sender_bal - amount)
    receiver_bal = await _get_balance(db, member.id)
    await _set_balance(db, member.id, receiver_bal + amount)

    await interaction.response.send_message(
        f"💸 {interaction.user.mention} paid {member.mention} **{amount}** coins!"
    )
