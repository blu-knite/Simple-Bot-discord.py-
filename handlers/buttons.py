"""Handler for loading button handlers from components/buttons/<category>/."""
import os
import importlib.util
from pathlib import Path


def load(client):
    table = client.table
    table.reset()
    table.set_headers("Category/Button", "Status")

    base_path = Path(__file__).parent.parent / "components" / "buttons"

    if not base_path.exists():
        table.add_row("buttons/", "⚠️ No folder")
        print(table.render("Buttons Handler"))
        return

    for category_dir in sorted(base_path.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith("_"):
            continue

        for file in sorted(category_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue

            try:
                module_name = f"components.buttons.{category_dir.name}.{file.stem}"
                spec = importlib.util.spec_from_file_location(module_name, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                # Expect: custom_id, execute(interaction)
                custom_id = getattr(module, "custom_id", file.stem)
                btn_data = {
                    "custom_id": custom_id,
                    "execute": module.execute,
                    "category": category_dir.name,
                }

                client.buttons_data[custom_id] = btn_data
                table.add_row(f"{category_dir.name}/{custom_id}", "🟢 Loaded")
            except Exception as e:
                table.add_row(f"{category_dir.name}/{file.stem}", f"❌ {str(e)[:30]}")

    print(table.render("Buttons Handler"))
