"""Handler for loading slash commands from components/slash_commands/<category>/."""
import os
import importlib.util
from pathlib import Path
import discord
from discord import app_commands


def load(client):
    table = client.table
    table.reset()
    table.set_headers("Category/Command", "Status")

    base_path = Path(__file__).parent.parent / "components" / "slash_commands"

    if not base_path.exists():
        table.add_row("slash_commands/", "⚠️ No folder")
        print(table.render("Slash Commands Handler"))
        return

    all_commands = []

    for category_dir in sorted(base_path.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith("_"):
            continue

        for file in sorted(category_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue

            try:
                module_name = f"components.slash_commands.{category_dir.name}.{file.stem}"
                spec = importlib.util.spec_from_file_location(module_name, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                # Expect module to have: data (app_commands.Command), execute(interaction)
                if not hasattr(module, "data"):
                    table.add_row(f"{category_dir.name}/{file.stem}", "❌ Missing data")
                    continue

                cmd_name = module.data.name
                cmd_data = {
                    "name": cmd_name,
                    "data": module.data,
                    "execute": module.execute,
                    "category": category_dir.name,
                    "permissions": getattr(module, "permissions", []),
                    "cooldown": getattr(module, "cooldown", 0),
                }

                client.slash_commands_data[cmd_name] = cmd_data

                # Register to discord.py tree
                @client.tree.command(name=cmd_name, description=module.data.description)
                async def slash_cmd(interaction: discord.Interaction, **kwargs):
                    # Check permissions
                    if cmd_data["permissions"]:
                        perms = interaction.user.guild_permissions
                        missing = [p for p in cmd_data["permissions"] if not getattr(perms, p, False)]
                        if missing:
                            return await interaction.response.send_message(
                                f"❌ You need: {', '.join(missing)}", ephemeral=True
                            )

                    # Execute
                    if hasattr(module, "execute"):
                        await module.execute(interaction, **kwargs)

                # Copy over parameters from module.data if it's a proper command object
                if hasattr(module.data, "parameters"):
                    for param_name, param in module.data.parameters.items():
                        slash_cmd._params[param_name] = param

                table.add_row(f"{category_dir.name}/{cmd_name}", "🟢 Loaded")
            except Exception as e:
                table.add_row(f"{category_dir.name}/{file.stem}", f"❌ {str(e)[:30]}")

    print(table.render("Slash Commands Handler"))
