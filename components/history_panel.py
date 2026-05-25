import flet as ft
from config import settings
from utils.helpers import get_color


def create_history_panel(on_city_select, on_clear_history):
    """Panel con búsquedas recientes seleccionables."""
    history_list = ft.Column(spacing=6, scroll=ft.ScrollMode.AUTO)

    clear_button = ft.TextButton(
        text="Limpiar historial",
        icon=ft.Icons.DELETE_OUTLINE,
        on_click=on_clear_history,
        visible=False,
        style=ft.ButtonStyle(color=get_color("GREY_700")),
    )

    empty_label = ft.Text(
        "Aún no hay búsquedas recientes",
        size=12,
        color=get_color("GREY_600"),
        italic=True,
    )

    panel = ft.Container(
        width=settings.CARD_WIDTH,
        visible=False,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Text(
                            "Historial",
                            size=16,
                            weight=ft.FontWeight.BOLD,
                            color=get_color(settings.PRIMARY_COLOR),
                        ),
                        clear_button,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                history_list,
                empty_label,
            ],
            spacing=8,
        ),
    )

    return {
        "panel": panel,
        "list": history_list,
        "empty_label": empty_label,
        "clear_button": clear_button,
        "on_city_select": on_city_select,
    }


def update_history_panel(history_components, cities):
    """Actualiza la lista de ciudades del historial."""
    history_list = history_components["list"]
    empty_label = history_components["empty_label"]
    clear_button = history_components["clear_button"]
    on_city_select = history_components["on_city_select"]

    history_list.controls.clear()

    if not cities:
        empty_label.visible = True
        clear_button.visible = False
        history_components["panel"].visible = False
        return

    empty_label.visible = False
    clear_button.visible = True
    history_components["panel"].visible = True

    for city in cities:
        history_list.controls.append(
            ft.ListTile(
                leading=ft.Icon(ft.Icons.HISTORY, color=get_color(settings.SECONDARY_COLOR)),
                title=ft.Text(city, size=14),
                on_click=lambda e, c=city: on_city_select(c),
                dense=True,
            )
        )
