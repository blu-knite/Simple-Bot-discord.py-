"""Guild channel and role events."""
import discord


async def on_guild_channel_create(channel: discord.abc.GuildChannel):
    bot = channel.guild._state._get_client()
    await bot.logger.send(
        "📌 Channel Created",
        f"**Name:** {channel.name}\n**Type:** {channel.type}",
        0x00FF00
    )


async def on_guild_channel_delete(channel: discord.abc.GuildChannel):
    bot = channel.guild._state._get_client()
    await bot.logger.send(
        "📛 Channel Deleted",
        f"**Name:** {channel.name}\n**Type:** {channel.type}",
        0xFF0000
    )


async def on_guild_role_create(role: discord.Role):
    bot = role.guild._state._get_client()
    await bot.logger.send("🔵 Role Created", f"**Role:** {role.name} (`{role.id}`)", 0x00FF00)


async def on_guild_role_delete(role: discord.Role):
    bot = role.guild._state._get_client()
    await bot.logger.send("🔴 Role Deleted", f"**Role:** {role.name}", 0xFF0000)


def register(client):
    client.event(on_guild_channel_create)
    client.event(on_guild_channel_delete)
    client.event(on_guild_role_create)
    client.event(on_guild_role_delete)
