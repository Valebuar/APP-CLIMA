from components.search_bar import search_bar
from components.weather_card import weather_card
from components.preferences_bar import preferences_bar
from components.history_panel import history_panel
from components.connection_status import connection_status

def start_ui(page):
    page.add(
        search_bar(),
        weather_card(),
        preferences_bar(),
        history_panel(),
        connection_status()
    )