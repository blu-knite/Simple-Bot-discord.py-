"""Choose between options."""
import random

name = "choose"
description = "Choose between options"
aliases = ["pick", "select"]
cooldown = 1
permissions = []


async def execute(ctx, *args):
    options_str = " ".join(args)
    choices = [opt.strip() for opt in options_str.split("|")]
    if len(choices) < 2:
        return await ctx.send("❌ Provide at least 2 options separated by `|`")
    await ctx.send(f"🎯 I choose: **{random.choice(choices)}**")
