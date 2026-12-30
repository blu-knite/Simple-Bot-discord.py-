"""Handler for loading autocomplete handlers from components/autocomplete/<category>/."""
import os
import importlib.util
from pathlib import Path


def load(client):
    table = client.table
    table.reset()
    table.set_headers("Category/Autocomplete", "Status")

    base_path = Path(__file__).parent.parent / "components" / "autocomplete"

    if not base_path.exists():
        table.add_row("autocomplete/", "⚠️ No folder")
        print(table.render("Autocomplete Handler"))
        return

    for category_dir in sorted(base_path.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith("_"):
            continue

        for file in sorted(category_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue

            try:
                module_name = f"components.autocomplete.{category_dir.name}.{file.stem}"
                spec = importlib.util.spec_from_file_location(module_name, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                command_name = getattr(module, "command_name", file.stem)
                field_name = getattr(module, "field_name", "default")

                ac_data = {
                    "command_name": command_name,
                    "field_name": field_name,
                    "execute": module.execute,
                    "category": category_dir.name,
                }

                key = f"{command_name}:{field_name}"
                client.autocomplete_data[key] = ac_data
                table.add_row(f"{category_dir.name}/{command_name}:{field_name}", "🟢 Loaded")
            except Exception as e:
                table.add_row(f"{category_dir.name}/{file.stem}", f"❌ {str(e)[:30]}")

    print(table.render("Autocomplete Handler"))
