import flet as ft

from utils.helpers import get_color


def create_connection_status():
    """Indicador visual del estado de conexión a Internet."""
    status_icon = ft.Icon(ft.Icons.WIFI, size=18)
    status_text = ft.Text(size=12)

    banner = ft.Container(
        width=350,
        padding=ft.padding.symmetric(horizontal=12, vertical=8),
        border_radius=8,
        visible=False,
        content=ft.Row(
            [status_icon, status_text],
            spacing=8,
            alignment=ft.MainAxisAlignment.CENTER,
        ),
    )

    return {
        "banner": banner,
        "icon": status_icon,
        "text": status_text,
    }


def update_connection_status(status_components, is_online, message=None):
    banner = status_components["banner"]
    status_icon = status_components["icon"]
    status_text = status_components["text"]

    if is_online:
        banner.visible = False
        return

    banner.visible = True
    banner.bgcolor = get_color("RED_50")
    status_icon.name = ft.Icons.WIFI_OFF
    status_icon.color = get_color("RED_700")
    status_text.value = message or "Sin conexión a Internet"
    status_text.color = get_color("RED_800")
