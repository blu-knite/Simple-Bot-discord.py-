"""Verification button handler."""
import discord


custom_id = "verify_button"


async def execute(interaction: discord.Interaction):
    guild = interaction.guild
    member = interaction.user

    verified_role = discord.utils.get(guild.roles, name="Verified") or discord.utils.get(guild.roles, name="Member")

    if not verified_role:
        return await interaction.response.send_message("❌ Verified role not found. Contact staff.", ephemeral=True)

    if verified_role in member.roles:
        return await interaction.response.send_message("✅ You are already verified!", ephemeral=True)

    await member.add_roles(verified_role)
    await interaction.response.send_message(f"✅ You have been verified! You now have the {verified_role.mention} role.", ephemeral=True)

    # Log it
    await interaction.client.logger.send(
        "✅ Member Verified",
        f"**User:** {member.mention} (`{member.id}`)",
        0x00FF00
    )
