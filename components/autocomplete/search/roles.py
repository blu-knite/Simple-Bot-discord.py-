"""Role autocomplete handler."""
import discord
from discord import app_commands


command_name = "roleinfo"
field_name = "role"


async def execute(interaction: discord.Interaction, current: str):
    guild = interaction.guild
    if not guild:
        return []

    choices = []
    for role in guild.roles[:25]:
        if current.lower() in role.name.lower():
            choices.append(app_commands.Choice(name=role.name[:25], value=str(role.id)))
    return choices[:25]
