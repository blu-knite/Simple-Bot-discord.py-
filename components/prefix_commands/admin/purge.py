"""Purge messages command."""
name = "purge"
description = "Delete messages"
aliases = ["clear", "clean"]
cooldown = 5
permissions = ["manage_messages"]


async def execute(ctx, *args):
    amount = int(args[0]) if args else 10
    if amount < 1 or amount > 100:
        return await ctx.send("❌ Amount must be between 1 and 100.")

    deleted = await ctx.channel.purge(limit=amount + 1)
    msg = await ctx.send(f"🗑️ Deleted `{len(deleted)}` messages")
    await msg.delete(delay=3)
