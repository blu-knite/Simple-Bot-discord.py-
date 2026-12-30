"""Handler for loading select menu handlers from components/select_menus/<category>/."""
import os
import importlib.util
from pathlib import Path


def load(client):
    table = client.table
    table.reset()
    table.set_headers("Category/Select", "Status")

    base_path = Path(__file__).parent.parent / "components" / "select_menus"

    if not base_path.exists():
        table.add_row("select_menus/", "⚠️ No folder")
        print(table.render("Select Menus Handler"))
        return

    for category_dir in sorted(base_path.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith("_"):
            continue

        for file in sorted(category_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue

            try:
                module_name = f"components.select_menus.{category_dir.name}.{file.stem}"
                spec = importlib.util.spec_from_file_location(module_name, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                custom_id = getattr(module, "custom_id", file.stem)
                select_data = {
                    "custom_id": custom_id,
                    "execute": module.execute,
                    "category": category_dir.name,
                }

                client.select_menus_data[custom_id] = select_data
                table.add_row(f"{category_dir.name}/{custom_id}", "🟢 Loaded")
            except Exception as e:
                table.add_row(f"{category_dir.name}/{file.stem}", f"❌ {str(e)[:30]}")

    print(table.render("Select Menus Handler"))
