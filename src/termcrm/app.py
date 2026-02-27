from textual.app import App
from textual.widgets import DataTable, Static
from textual.containers import Horizontal
from textual.binding import Binding
from typing import List, Dict

from .data import load_crm_data


class TermCRMApp(App):
    """A minimalist Terminal CRM showing a split-screen grid: DataTable + Detail Panel.

    The left area contains a DataTable with columns: Company, Contact Person, Status, Deal Value.
    The right area is a static detail panel placeholder for future client notes and info.
    """

    BINDINGS = [Binding("q", "quit", "Quit")]

    CSS = """
    Screen {
        align: center middle;
        padding: 1 2;
    }
    #data_table {
        height: 100%;
        min-width: 60%;
        border: none;
    }
    #detail {
        height: 100%;
        min-width: 28%;
        padding: 1 2;
        border: round $accent;
    }
    """

    def compose(self):
        # Horizontal split: table on left, static detail on right
        yield Horizontal(
            DataTable(id="data_table"),
            Static("Select a client to see details (coming soon).", id="detail"),
        )

    def on_mount(self) -> None:
        table: DataTable = self.query_one("#data_table")
        # Define columns
        table.add_columns("Company", "Contact Person", "Status", "Deal Value")

        # Load data and populate
        clients: List[Dict] = load_crm_data()
        for client in clients:
            deal_value = client.get("deal_value", 0)
            # format deal value as currency-like string
            if isinstance(deal_value, (int, float)):
                deal_str = f"${deal_value:,.0f}"
            else:
                deal_str = str(deal_value)

            table.add_row(
                client.get("company", ""),
                client.get("contact_person", ""),
                client.get("status", ""),
                deal_str,
            )


if __name__ == "__main__":
    TermCRMApp().run()
