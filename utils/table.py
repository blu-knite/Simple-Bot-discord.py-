"""ASCII table builder for command loading display."""
from tabulate import tabulate


class TableBuilder:
    """Builds formatted tables like ascii-table3."""

    def __init__(self):
        self.rows = []
        self.headers = []

    def set_headers(self, *headers):
        self.headers = list(headers)
        return self

    def add_row(self, *cells):
        self.rows.append(list(cells))
        return self

    def render(self, title: str = "") -> str:
        table = tabulate(self.rows, headers=self.headers, tablefmt="grid")
        if title:
            return f"\n{'='*40}\n  {title}\n{'='*40}\n{table}"
        return table

    def reset(self):
        self.rows = []
        self.headers = []
