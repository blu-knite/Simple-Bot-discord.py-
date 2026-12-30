"""Self-role select menu handler."""
import discord


custom_id = "role_select"


async def execute(interaction: discord.Interaction, values: list):
    roles_added = []
    roles_removed = []

    for value in values:
        role = interaction.guild.get_role(int(value))
        if not role:
            continue

        if role in interaction.user.roles:
            await interaction.user.remove_roles(role)
            roles_removed.append(role.name)
        else:
            await interaction.user.add_roles(role)
            roles_added.append(role.name)

    msg_parts = []
    if roles_added:
        msg_parts.append(f"✅ Added: {', '.join(roles_added)}")
    if roles_removed:
        msg_parts.append(f"❌ Removed: {', '.join(roles_removed)}")

    await interaction.response.send_message("\n".join(msg_parts) if msg_parts else "No changes.", ephemeral=True)
