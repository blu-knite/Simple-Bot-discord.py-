"""Ticket open button handler."""
import discord


custom_id = "ticket_open"


async def execute(interaction: discord.Interaction):
    guild = interaction.guild
    overwrites = {
        guild.default_role: discord.PermissionOverwrite(read_messages=False),
        interaction.user: discord.PermissionOverwrite(read_messages=True, send_messages=True),
        guild.me: discord.PermissionOverwrite(read_messages=True, send_messages=True)
    }

    # Find staff role (adjust as needed)
    staff_role = discord.utils.get(guild.roles, name="Staff") or discord.utils.get(guild.roles, name="Moderator")
    if staff_role:
        overwrites[staff_role] = discord.PermissionOverwrite(read_messages=True, send_messages=True)

    channel = await guild.create_text_channel(
        name=f"ticket-{interaction.user.name}",
        overwrites=overwrites,
        category=interaction.channel.category
    )

    embed = discord.Embed(
        title="🎫 Support Ticket",
        description=f"Hello {interaction.user.mention}, a staff member will assist you shortly.",
        color=0x5865F2
    )

    # Create close button view
    from discord import ui
    class CloseView(ui.View):
        def __init__(self):
            super().__init__(timeout=None)

        @ui.button(label="🔒 Close Ticket", style=discord.ButtonStyle.danger, custom_id="ticket_close")
        async def close(self, interaction2: discord.Interaction, button: ui.Button):
            await interaction2.response.send_message("Closing ticket in 5 seconds...")
            await discord.utils.sleep(5)
            await interaction2.channel.delete()

    await channel.send(embed=embed, view=CloseView())
    await interaction.response.send_message(f"Ticket created: {channel.mention}", ephemeral=True)
