"""Say command."""
name = "say"
description = "Make the bot say something"
aliases = []
cooldown = 0
permissions = ["manage_messages"]


async def execute(ctx, *args):
    message = " ".join(args)
    if not message:
        return await ctx.send("❌ Provide a message.")
    await ctx.message.delete()
    await ctx.send(message)
