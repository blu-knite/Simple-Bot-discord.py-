"""Member join/leave event logging."""
import discord
from datetime import datetime
from collections import defaultdict


raid_tracker = defaultdict(list)


def _cleanup_old_joins(guild_id: int):
    now = datetime.utcnow()
    raid_tracker[guild_id] = [
        t for t in raid_tracker[guild_id]
        if (now - t).total_seconds() < 60
    ]


def _check_raid(guild_id: int) -> bool:
    return len(raid_tracker[guild_id]) > 5


async def on_member_join(member: discord.Member):
    if member.guild.id != member.guild.id:  # filtered by bot logic
        return

    raid_tracker[member.guild.id].append(datetime.utcnow())
    _cleanup_old_joins(member.guild.id)

    age = (datetime.utcnow() - member.created_at).days
    color = 0x00FF00 if age > 30 else 0xFFA500

    bot = member.guild._state._get_client()
    await bot.logger.send(
        "👤 Member Joined",
        f"{member.mention} (`{member.id}`)\n"
        f"**Account Age:** {member.created_at.strftime('%d/%m/%Y')} ({age} days)",
        color
    )

    if _check_raid(member.guild.id):
        await bot.logger.raid_alert(
            "RAID DETECTED!",
            f"More than 5 users joined in the last minute!"
        )


async def on_member_remove(member: discord.Member):
    bot = member.guild._state._get_client()
    await bot.logger.send("👤 Member Left", f"{member} (`{member.id}`)", 0xFF9900)


async def on_member_ban(guild: discord.Guild, user: discord.User):
    bot = guild._state._get_client()
    await bot.logger.send("🔨 User Banned", f"{user.mention} (`{user.id}`)", 0xFF0000)


async def on_member_unban(guild: discord.Guild, user: discord.User):
    bot = guild._state._get_client()
    await bot.logger.send("🔓 User Unbanned", f"{user.mention} (`{user.id}`)", 0x00FF00)


def register(client):
    client.event(on_member_join)
    client.event(on_member_remove)
    client.event(on_member_ban)
    client.event(on_member_unban)
