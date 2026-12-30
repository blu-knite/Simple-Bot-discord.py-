"""Ping command."""
import discord

name = "ping"
description = "Check bot latency"
aliases = ["latency"]
cooldown = 3
permissions = []


async def execute(ctx, *args):
    latency = round(ctx.bot.latency * 1000)
    await ctx.send(f"🏓 Pong! `{latency}ms`")
