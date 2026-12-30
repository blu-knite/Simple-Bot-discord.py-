"""Roll dice command."""
import random

name = "roll"
description = "Roll a dice"
aliases = ["dice"]
cooldown = 2
permissions = []


async def execute(ctx, *args):
    sides = int(args[0]) if args else 6
    result = random.randint(1, sides)
    await ctx.send(f"🎲 You rolled **{result}** (1-{sides})")
