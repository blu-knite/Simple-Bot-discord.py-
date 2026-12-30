"""Member autocomplete handler."""
import discord
from discord import app_commands


command_name = "lookup"
field_name = "member"


async def execute(interaction: discord.Interaction, current: str):
    guild = interaction.guild
    if not guild:
        return []

    choices = []
    for member in guild.members[:25]:
        if current.lower() in member.name.lower() or current.lower() in member.display_name.lower():
            choices.append(app_commands.Choice(name=member.display_name[:25], value=str(member.id)))
    return choices[:25]
