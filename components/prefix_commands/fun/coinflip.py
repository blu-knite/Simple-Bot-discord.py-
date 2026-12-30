"""Coin flip command."""
import random

name = "coinflip"
description = "Flip a coin"
aliases = ["coin", "flip"]
cooldown = 1
permissions = []


async def execute(ctx, *args):
    result = random.choice(["Heads", "Tails"])
    await ctx.send(f"🪙 **{result}**!")
