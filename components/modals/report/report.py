"""Report modal handler."""
import discord
from discord import ui


custom_id = "report_modal"


class ReportModal(ui.Modal, title="🚨 Report User"):
    reported_user = ui.TextInput(
        label="User to Report",
        placeholder="Username or ID...",
        max_length=100,
        required=True
    )

    reason = ui.TextInput(
        label="Reason",
        style=discord.TextStyle.paragraph,
        placeholder="Why are you reporting this user?",
        max_length=1000,
        required=True
    )

    evidence = ui.TextInput(
        label="Evidence (optional)",
        style=discord.TextStyle.paragraph,
        placeholder="Links, message IDs, screenshots...",
        max_length=1000,
        required=False
    )

    async def on_submit(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="🚨 New Report",
            color=0xFF0000,
            timestamp=discord.utils.utcnow()
        )
        embed.add_field(name="Reporter", value=f"{interaction.user.mention} (`{interaction.user.id}`)", inline=False)
        embed.add_field(name="Reported User", value=str(self.reported_user), inline=False)
        embed.add_field(name="Reason", value=str(self.reason), inline=False)
        if self.evidence.value:
            embed.add_field(name="Evidence", value=str(self.evidence), inline=False)

        if interaction.client.config.LOG_CHANNEL_ID:
            log_channel = interaction.client.get_channel(interaction.client.config.LOG_CHANNEL_ID)
            if log_channel:
                await log_channel.send(embed=embed)

        await interaction.response.send_message("✅ Your report has been submitted to the staff team.", ephemeral=True)


async def execute(interaction: discord.Interaction):
    modal = ReportModal()
    await interaction.response.send_modal(modal)
