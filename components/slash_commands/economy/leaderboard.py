"""Leaderboard slash command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="leaderboard",
    description="Show top balances",
)


async def execute(interaction: discord.Interaction):
    rows = await interaction.client.db.fetchall(
        "SELECT key, value FROM settings WHERE key LIKE 'balance_%' ORDER BY CAST(value AS INTEGER) DESC LIMIT 10"
    )

    embed = discord.Embed(title="🏆 Leaderboard", color=0xFFD700)
    for i, row in enumerate(rows, 1):
        user_id = int(row["key"].replace("balance_", ""))
        user = interaction.guild.get_member(user_id)
        name = user.display_name if user else f"User {user_id}"
        embed.add_field(name=f"#{i} {name}", value=f"{int(row['value']):,} coins", inline=False)

    await interaction.response.send_message(embed=embed)
