"""Message event logging."""
import discord


async def on_message_delete(message: discord.Message):
    if message.author.bot or not message.guild:
        return

    bot = message.guild._state._get_client()
    content = message.content[:300] if message.content else "*No text content*"
    await bot.logger.send(
        "🗑️ Message Deleted",
        f"**Author:** {message.author.mention}\n"
        f"**Channel:** {message.channel.mention}\n"
        f"**Content:** {content}",
        0xFF0000
    )


async def on_message_edit(before: discord.Message, after: discord.Message):
    if before.author.bot or not before.guild:
        return

    bot = before.guild._state._get_client()
    await bot.logger.send(
        "✏️ Message Edited",
        f"**Author:** {before.author.mention}\n"
        f"**Channel:** {before.channel.mention}\n"
        f"**Before:** {before.content[:200]}\n"
        f"**After:** {after.content[:200]}",
        0xFFFF00
    )


def register(client):
    client.event(on_message_delete)
    client.event(on_message_edit)
