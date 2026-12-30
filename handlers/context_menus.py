"""Handler for loading context menu commands from components/context_menus/<category>/."""
import os
import importlib.util
from pathlib import Path
import discord
from discord import app_commands


def load(client):
    table = client.table
    table.reset()
    table.set_headers("Category/Context Menu", "Status")

    base_path = Path(__file__).parent.parent / "components" / "context_menus"

    if not base_path.exists():
        table.add_row("context_menus/", "⚠️ No folder")
        print(table.render("Context Menus Handler"))
        return

    for category_dir in sorted(base_path.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith("_"):
            continue

        for file in sorted(category_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue

            try:
                module_name = f"components.context_menus.{category_dir.name}.{file.stem}"
                spec = importlib.util.spec_from_file_location(module_name, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                # Expect: name, type ("user" or "message"), execute(interaction, target)
                cmd_name = getattr(module, "name", file.stem)
                cmd_type = getattr(module, "menu_type", "user")  # "user" or "message"

                ctx_data = {
                    "name": cmd_name,
                    "menu_type": cmd_type,
                    "execute": module.execute,
                    "category": category_dir.name,
                }

                client.context_menus_data[cmd_name] = ctx_data

                # Register to tree
                if cmd_type == "user":
                    @client.tree.context_menu(name=cmd_name)
                    async def ctx_cmd(interaction: discord.Interaction, member: discord.Member):
                        await module.execute(interaction, member)
                else:
                    @client.tree.context_menu(name=cmd_name)
                    async def ctx_cmd_msg(interaction: discord.Interaction, message: discord.Message):
                        await module.execute(interaction, message)

                table.add_row(f"{category_dir.name}/{cmd_name}", "🟢 Loaded")
            except Exception as e:
                table.add_row(f"{category_dir.name}/{file.stem}", f"❌ {str(e)[:30]}")

    print(table.render("Context Menus Handler"))
