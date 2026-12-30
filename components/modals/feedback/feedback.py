"""Feedback modal handler."""
import discord
from discord import ui


custom_id = "feedback_modal"


class FeedbackModal(ui.Modal, title="📨 Send Feedback"):
    feedback_type = ui.TextInput(
        label="Feedback Type",
        placeholder="Bug report, suggestion, praise...",
        max_length=50,
        required=True
    )

    description = ui.TextInput(
        label="Description",
        style=discord.TextStyle.paragraph,
        placeholder="Describe your feedback in detail...",
        max_length=1000,
        required=True
    )

    async def on_submit(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title=f"📨 New Feedback: {self.feedback_type}",
            description=str(self.description),
            color=0x5865F2,
            timestamp=discord.utils.utcnow()
        )
        embed.set_author(name=str(interaction.user), icon_url=interaction.user.display_avatar.url)

        if interaction.client.config.LOG_CHANNEL_ID:
            log_channel = interaction.client.get_channel(interaction.client.config.LOG_CHANNEL_ID)
            if log_channel:
                await log_channel.send(embed=embed)

        await interaction.response.send_message("✅ Thank you for your feedback!", ephemeral=True)


async def execute(interaction: discord.Interaction):
    modal = FeedbackModal()
    await interaction.response.send_modal(modal)
