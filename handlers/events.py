"""Handler for loading event listeners from components/events/<category>/."""
import os
import importlib.util
from pathlib import Path


def load(client):
    table = client.table
    table.reset()
    table.set_headers("Category/Event", "Status")

    base_path = Path(__file__).parent.parent / "components" / "events"

    if not base_path.exists():
        table.add_row("events/", "⚠️ No events folder")
        print(table.render("Events Handler"))
        return

    for category_dir in sorted(base_path.iterdir()):
        if not category_dir.is_dir() or category_dir.name.startswith("_"):
            continue

        for file in sorted(category_dir.glob("*.py")):
            if file.name.startswith("_"):
                continue

            try:
                module_name = f"components.events.{category_dir.name}.{file.stem}"
                spec = importlib.util.spec_from_file_location(module_name, file)
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                if hasattr(module, "setup"):
                    # Async cog setup
                    client.loop.create_task(module.setup(client))
                    table.add_row(f"{category_dir.name}/{file.stem}", "🟢 Loaded (async)")
                elif hasattr(module, "register"):
                    # Function-based event registration
                    module.register(client)
                    table.add_row(f"{category_dir.name}/{file.stem}", "🟢 Loaded")
                else:
                    table.add_row(f"{category_dir.name}/{file.stem}", "⚠️ No setup/register")
            except Exception as e:
                table.add_row(f"{category_dir.name}/{file.stem}", f"❌ {str(e)[:30]}")

    print(table.render("Events Handler"))
