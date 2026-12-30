"""Handler for loading prefix commands from components/prefix_commands/<category>/."""
import os
import importlib.util
from pathlib import Path


def load(client):
    table = client.table
    table.reset()
    table.set_headers("Category/Command", "Status")

    base_path = Path(__file__).parent.parent / "components" / "prefix_commands"

    if not base_path.exists():
        table.add_row("prefix_commands/", "⚠️ No folder")
        print(table.render("Prefix Commands Handler"))
        return

    for category_dir in sorted(base_path.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith("_"):
            continue

        for file in sorted(category_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue

            try:
                module_name = f"components.prefix_commands.{category_dir.name}.{file.stem}"
                spec = importlib.util.spec_from_file_location(module_name, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                # Expect module to have: name, aliases, execute(ctx, *args)
                cmd_name = getattr(module, "name", file.stem)
                cmd_data = {
                    "name": cmd_name,
                    "aliases": getattr(module, "aliases", []),
                    "description": getattr(module, "description", "No description"),
                    "category": category_dir.name,
                    "execute": module.execute,
                    "cooldown": getattr(module, "cooldown", 0),
                    "permissions": getattr(module, "permissions", []),
                }

                client.prefix_commands_data[cmd_name] = cmd_data

                # Register aliases
                for alias in cmd_data["aliases"]:
                    client.prefix_commands_data[alias] = {**cmd_data, "_alias_of": cmd_name}

                table.add_row(f"{category_dir.name}/{cmd_name}", "🟢 Loaded")
            except Exception as e:
                table.add_row(f"{category_dir.name}/{file.stem}", f"❌ {str(e)[:30]}")

    print(table.render("Prefix Commands Handler"))
