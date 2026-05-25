import flet as ft
from config import settings
from utils.helpers import get_color


def create_preferences_bar(current_units, on_units_change):
    """Selector de unidades entre Celsius y Fahrenheit."""
    units_selector = ft.SegmentedButton(
        selected={current_units},
        allow_empty_selection=False,
        segments=[
            ft.Segment(value="metric", label=ft.Text("°C")),
            ft.Segment(value="imperial", label=ft.Text("°F")),
        ],
        on_change=on_units_change,
    )

    return {
        "selector": units_selector,
        "container": ft.Container(
            width=settings.CARD_WIDTH,
            content=ft.Row(
                [
                    ft.Text(
                        "Unidades:",
                        size=14,
                        weight=ft.FontWeight.W_500,
                        color=get_color("GREY_800"),
                    ),
                    units_selector,
                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            ),
        ),
    }
