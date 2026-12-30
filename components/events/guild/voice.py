"""Voice state update events."""
import discord


async def on_voice_state_update(member: discord.Member, before: discord.VoiceState, after: discord.VoiceState):
    if member.guild.id != member.guild.id:
        return

    bot = member.guild._state._get_client()

    if before.channel is None and after.channel is not None:
        await bot.logger.send(
            "🎙️ Voice Join",
            f"{member.mention} joined **{after.channel.name}**",
            0x00FFCC
        )
    elif before.channel is not None and after.channel is None:
        await bot.logger.send(
            "🎙️ Voice Leave",
            f"{member.mention} left **{before.channel.name}**",
            0xFF9900
        )
    elif before.channel != after.channel:
        await bot.logger.send(
            "🔄 Voice Move",
            f"{member.mention} moved **{before.channel.name}** → **{after.channel.name}**",
            0xFFFF00
        )


def register(client):
    client.event(on_voice_state_update)
