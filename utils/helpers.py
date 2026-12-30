"""Common helper functions."""
import discord
from datetime import datetime, timedelta


def format_duration(seconds: int) -> str:
    td = timedelta(seconds=seconds)
    hours, rem = divmod(td.seconds, 3600)
    minutes, seconds = divmod(rem, 60)
    parts = []
    if td.days: parts.append(f"{td.days}d")
    if hours: parts.append(f"{hours}h")
    if minutes: parts.append(f"{minutes}m")
    if seconds: parts.append(f"{seconds}s")
    return " ".join(parts) if parts else "0s"


def truncate(text: str, max_len: int = 100) -> str:
    return text[:max_len-3] + "..." if len(text) > max_len else text


def is_admin(member: discord.Member) -> bool:
    return member.guild_permissions.administrator


def is_moderator(member: discord.Member) -> bool:
    return member.guild_permissions.manage_messages or member.guild_permissions.administrator
