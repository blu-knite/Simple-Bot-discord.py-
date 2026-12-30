"""Reload component command."""
import os
import importlib.util
from pathlib import Path

name = "reload"
description = "Reload a component"
aliases = ["rl"]
cooldown = 0
permissions = ["administrator"]


async def execute(ctx, *args):
    if len(args) < 3:
        return await ctx.send("Usage: `!reload <type> <category> <name>`\nExample: `!reload slash_commands general ping`")

    comp_type, category, name = args[0], args[1], args[2]

    base_path = Path(__file__).parent.parent.parent / "components" / comp_type / category / f"{name}.py"

    if not base_path.exists():
        return await ctx.send(f"❌ Component not found: `{comp_type}/{category}/{name}`")

    try:
        module_name = f"components.{comp_type}.{category}.{name}"
        spec = importlib.util.spec_from_file_location(module_name, base_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        # Re-register based on type
        if comp_type == "prefix_commands":
            cmd_name = getattr(module, "name", name)
            ctx.bot.prefix_commands_data[cmd_name] = {
                "name": cmd_name,
                "aliases": getattr(module, "aliases", []),
                "description": getattr(module, "description", ""),
                "category": category,
                "execute": module.execute,
                "cooldown": getattr(module, "cooldown", 0),
                "permissions": getattr(module, "permissions", []),
            }
        elif comp_type == "slash_commands":
            ctx.bot.slash_commands_data[module.data.name] = {
                "name": module.data.name,
                "data": module.data,
                "execute": module.execute,
                "category": category,
            }

        await ctx.send(f"✅ Reloaded `{comp_type}/{category}/{name}`")
    except Exception as e:
        await ctx.send(f"❌ Failed to reload: `{e}`")
