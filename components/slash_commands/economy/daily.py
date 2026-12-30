"""Daily reward slash command."""
import discord
from discord import app_commands
from datetime import datetime, timedelta
import random


data = app_commands.Command(
    name="daily",
    description="Claim your daily reward",
)


async def _get_daily_time(db, user_id: int) -> datetime:
    row = await db.fetchone("SELECT value FROM settings WHERE key = ?", (f"daily_{user_id}",))
    return datetime.fromisoformat(row["value"]) if row else datetime.min


async def _set_daily_time(db, user_id: int):
    await db.execute(
        "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)",
        (f"daily_{user_id}", datetime.utcnow().isoformat())
    )


async def _get_balance(db, user_id: int) -> int:
    row = await db.fetchone("SELECT value FROM settings WHERE key = ?", (f"balance_{user_id}",))
    return int(row["value"]) if row else 0


async def _set_balance(db, user_id: int, amount: int):
    await db.execute(
        "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)",
        (f"balance_{user_id}", str(amount))
    )


async def execute(interaction: discord.Interaction):
    db = interaction.client.db
    last = await _get_daily_time(db, interaction.user.id)
    now = datetime.utcnow()

    if now - last < timedelta(hours=24):
        remaining = timedelta(hours=24) - (now - last)
        hours, rem = divmod(int(remaining.total_seconds()), 3600)
        minutes, _ = divmod(rem, 60)
        return await interaction.response.send_message(
            f"⏱️ Come back in **{hours}h {minutes}m**!",
            ephemeral=True
        )

    reward = random.randint(100, 500)
    current = await _get_balance(db, interaction.user.id)
    await _set_balance(db, interaction.user.id, current + reward)
    await _set_daily_time(db, interaction.user.id)

    await interaction.response.send_message(
        f"💰 Daily claimed! You received **{reward}** coins!",
        ephemeral=True
    )
