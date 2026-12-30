"""Get Avatar context menu."""
import discord


name = "Get Avatar"
menu_type = "user"


async def execute(interaction: discord.Interaction, member: discord.Member):
    embed = discord.Embed(title=f"🖼️ {member.display_name}'s Avatar", color=0x5865F2)
    embed.set_image(url=member.display_avatar.url)
    embed.set_footer(text=f"Requested by {interaction.user}")
    await interaction.response.send_message(embed=embed, ephemeral=True)
