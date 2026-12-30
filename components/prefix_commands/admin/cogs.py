"""List loaded components."""
import discord

name = "components"
description = "List all loaded components"
aliases = ["cogs", "modules"]
cooldown = 0
permissions = ["administrator"]


async def execute(ctx, *args):
    bot = ctx.bot
    embed = discord.Embed(title="📦 Loaded Components", color=0x5865F2)

    embed.add_field(
        name="Prefix Commands",
        value=f"`{len(bot.prefix_commands_data)}` loaded",
        inline=True
    )
    embed.add_field(
        name="Slash Commands",
        value=f"`{len(bot.slash_commands_data)}` loaded",
        inline=True
    )
    embed.add_field(
        name="Buttons",
        value=f"`{len(bot.buttons_data)}` loaded",
        inline=True
    )
    embed.add_field(
        name="Select Menus",
        value=f"`{len(bot.select_menus_data)}` loaded",
        inline=True
    )
    embed.add_field(
        name="Modals",
        value=f"`{len(bot.modals_data)}` loaded",
        inline=True
    )
    embed.add_field(
        name="Context Menus",
        value=f"`{len(bot.context_menus_data)}` loaded",
        inline=True
    )

    await ctx.send(embed=embed)
