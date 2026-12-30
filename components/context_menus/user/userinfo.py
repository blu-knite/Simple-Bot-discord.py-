"""User Info context menu."""
import discord


name = "User Info"
menu_type = "user"


async def execute(interaction: discord.Interaction, member: discord.Member):
    roles = [r.mention for r in member.roles[1:]]
    embed = discord.Embed(title=f"👤 {member}", color=member.color)
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="ID", value=member.id, inline=True)
    embed.add_field(name="Nickname", value=member.nick or "None", inline=True)
    embed.add_field(name="Joined", value=member.joined_at.strftime("%d/%m/%Y") if member.joined_at else "N/A", inline=True)
    embed.add_field(name="Roles", value=", ".join(roles[:10]) or "None", inline=False)
    await interaction.response.send_message(embed=embed, ephemeral=True)
