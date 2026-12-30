"""Member update events (nickname, roles, avatar)."""
import discord


async def on_member_update(before: discord.Member, after: discord.Member):
    bot = after.guild._state._get_client()

    # Nickname change
    if before.nick != after.nick:
        await bot.logger.send(
            "🏷️ Nickname Changed",
            f"**User:** {after.mention}\n"
            f"**Before:** {before.nick or 'None'}\n"
            f"**After:** {after.nick or 'None'}",
            0x5865F2
        )

    # Role changes
    before_roles = set(before.roles)
    after_roles = set(after.roles)
    added = after_roles - before_roles
    removed = before_roles - after_roles

    if added:
        roles = ", ".join([r.name for r in added])
        await bot.logger.send("➕ Roles Added", f"**User:** {after.mention}\n**Roles:** {roles}", 0x00FF00)

    if removed:
        roles = ", ".join([r.name for r in removed])
        await bot.logger.send("➖ Roles Removed", f"**User:** {after.mention}\n**Roles:** {roles}", 0xFF0000)


async def on_user_update(before: discord.User, after: discord.User):
    bot = after._state._get_client()

    if before.name != after.name:
        await bot.logger.send(
            "📝 Username Changed",
            f"**User:** {after.mention} (`{after.id}`)\n"
            f"**Before:** {before.name}\n**After:** {after.name}",
            0x5865F2
        )


def register(client):
    client.event(on_member_update)
    client.event(on_user_update)
