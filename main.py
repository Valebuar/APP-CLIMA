import flet as ft
from config import settings
from services.weather_service import WeatherService
from services.storage_service import StorageService
from services.connectivity_service import ConnectivityService
from components.search_bar import create_search_bar
from components.weather_card import create_weather_card, update_weather_card
from components.preferences_bar import create_preferences_bar
from components.history_panel import create_history_panel, update_history_panel
from components.connection_status import create_connection_status, update_connection_status
from utils.helpers import get_color, format_weather_error

def main(page: ft.Page):
    page.title = settings.APP_TITLE
    page.theme_mode = getattr(ft.ThemeMode, settings.THEME_MODE.upper())
    page.padding = 20
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    use_mock_data = settings.USE_MOCK_DATA

    weather_service = WeatherService(use_mock_data=use_mock_data)
    connectivity_service = ConnectivityService()
    storage = StorageService()
    current_units = storage.get_units()
    last_city = None

    title = ft.Text(
        settings.APP_TITLE,
        size=28,
        weight=ft.FontWeight.BOLD,
        color=get_color(settings.PRIMARY_COLOR)
    )

    search_components = create_search_bar(lambda _: search_weather())
    search_container = search_components['container']
    city_input = search_components['input']

    weather_components = create_weather_card()
    weather_card = weather_components['card']
    weather_elements = weather_components['elements']

    progress_ring = ft.ProgressRing(visible=False)

    error_message = ft.Text(
        color=get_color("RED"),
        size=16,
        text_align=ft.TextAlign.CENTER,
        visible=False
    )

    if use_mock_data:
        info_text = "Modo demostración: datos de prueba (sin API real)."
    elif not settings.API_KEY:
        info_text = (
            "Configura OPENWEATHER_API_KEY en tu archivo .env para usar datos reales."
        )
    else:
        info_text = ""

    info_message = ft.Text(
        value=info_text,
        color=get_color("ORANGE_700"),
        size=12,
        text_align=ft.TextAlign.CENTER,
        visible=bool(info_text),
    )

    connection_components = create_connection_status()

    def refresh_connection_status():
        is_online = connectivity_service.has_internet()
        update_connection_status(connection_components, is_online)
        search_components["button"].disabled = not is_online and not use_mock_data
        return is_online

    def refresh_history():
        update_history_panel(history_components, storage.get_history())
        page.update()

    def search_from_history(city):
        city_input.value = city
        search_weather()

    history_components = create_history_panel(
        on_city_select=search_from_history,
        on_clear_history=lambda _: clear_history(),
    )

    def clear_history():
        storage.clear_history()
        refresh_history()

    def on_units_change(e):
        nonlocal current_units, last_city
        if not e.control.selected:
            return
        new_units = next(iter(e.control.selected))
        if new_units == current_units:
            return

        current_units = new_units
        storage.set_units(current_units)

        if last_city:
            search_weather(city=last_city)
        else:
            page.update()

    preferences_components = create_preferences_bar(current_units, on_units_change)
    preferences_container = preferences_components['container']

    def search_weather(city=None):
        nonlocal last_city
        city = (city or city_input.value).strip()
        if not city:
            show_error("Por favor ingresa una ciudad")
            return

        city_input.value = city
        progress_ring.visible = True
        error_message.visible = False
        weather_card.visible = False
        page.update()

        result = weather_service.get_weather(city, units=current_units)
        progress_ring.visible = False

        refresh_connection_status()

        if result['success']:
            last_city = result['data']['city']
            update_weather_card(weather_elements, result['data'])
            storage.add_to_history(result['data']['city'])
            refresh_history()
            error_message.visible = False
            weather_card.visible = True
        else:
            show_error(format_weather_error(result))

        page.update()

    def show_error(message):
        error_message.value = message
        error_message.visible = True
        weather_card.visible = False

    page.add(
        ft.Column([
            title,
            ft.Container(height=10),
            connection_components["banner"],
            info_message,
            preferences_container,
            ft.Container(content=search_container, width=settings.CARD_WIDTH),
            history_components['panel'],
            progress_ring,
            error_message,
            weather_card
        ],
        spacing=20,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.ADAPTIVE
        )
    )

    update_history_panel(history_components, storage.get_history())
    refresh_connection_status()
    page.update()

if __name__ == "__main__":
    ft.app(target=main, view=ft.AppView.WEB_BROWSER)
