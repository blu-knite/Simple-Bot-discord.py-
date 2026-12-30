"""Handler for loading modal handlers from components/modals/<category>/."""
import os
import importlib.util
from pathlib import Path


def load(client):
    table = client.table
    table.reset()
    table.set_headers("Category/Modal", "Status")

    base_path = Path(__file__).parent.parent / "components" / "modals"

    if not base_path.exists():
        table.add_row("modals/", "⚠️ No folder")
        print(table.render("Modals Handler"))
        return

    for category_dir in sorted(base_path.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith("_"):
            continue

        for file in sorted(category_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue

            try:
                module_name = f"components.modals.{category_dir.name}.{file.stem}"
                spec = importlib.util.spec_from_file_location(module_name, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                custom_id = getattr(module, "custom_id", file.stem)
                modal_data = {
                    "custom_id": custom_id,
                    "execute": module.execute,
                    "category": category_dir.name,
                }

                client.modals_data[custom_id] = modal_data
                table.add_row(f"{category_dir.name}/{custom_id}", "🟢 Loaded")
            except Exception as e:
                table.add_row(f"{category_dir.name}/{file.stem}", f"❌ {str(e)[:30]}")

    print(table.render("Modals Handler"))
