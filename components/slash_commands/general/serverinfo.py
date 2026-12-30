"""Server info slash command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="serverinfo",
    description="Show server information",
)


async def execute(interaction: discord.Interaction):
    guild = interaction.guild
    if not guild:
        return await interaction.response.send_message("This only works in a server!", ephemeral=True)

    embed = discord.Embed(title=f"📊 {guild.name}", color=0x5865F2)
    embed.set_thumbnail(url=guild.icon.url if guild.icon else None)
    embed.add_field(name="Owner", value=guild.owner.mention if guild.owner else "Unknown", inline=True)
    embed.add_field(name="Members", value=guild.member_count, inline=True)
    embed.add_field(name="Channels", value=len(guild.channels), inline=True)
    embed.add_field(name="Roles", value=len(guild.roles), inline=True)
    embed.add_field(name="Created", value=guild.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="Boosts", value=guild.premium_subscription_count or 0, inline=True)
    embed.set_footer(text=f"ID: {guild.id}")
    await interaction.response.send_message(embed=embed)
