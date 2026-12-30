"""User info slash command."""
import discord
from discord import app_commands


data = app_commands.Command(
    name="userinfo",
    description="Show user information",
)


async def execute(interaction: discord.Interaction, member: discord.Member = None):
    member = member or interaction.user

    roles = [r.mention for r in member.roles[1:]]
    roles_text = ", ".join(roles[:10]) if roles else "None"
    if len(roles) > 10:
        roles_text += f" (+{len(roles) - 10} more)"

    embed = discord.Embed(title=f"👤 {member}", color=member.color)
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="ID", value=member.id, inline=True)
    embed.add_field(name="Nickname", value=member.nick or "None", inline=True)
    embed.add_field(name="Joined Server", value=member.joined_at.strftime("%d/%m/%Y") if member.joined_at else "Unknown", inline=True)
    embed.add_field(name="Account Created", value=member.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="Roles", value=roles_text, inline=False)
    embed.set_footer(text=f"Requested by {interaction.user}")
    await interaction.response.send_message(embed=embed)
