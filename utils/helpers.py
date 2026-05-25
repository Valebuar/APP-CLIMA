import flet as ft

def get_weather_icon(icon_code):
    """Mapea códigos de iconos de OpenWeatherMap a iconos de Material"""
    icon_map = {
        '01d': ft.Icons.WB_SUNNY,
        '01n': ft.Icons.NIGHTLIGHT_ROUND,
        '02d': ft.Icons.WB_CLOUDY,
        '02n': ft.Icons.CLOUD,
        '03d': ft.Icons.CLOUD,
        '03n': ft.Icons.CLOUD,
        '04d': ft.Icons.CLOUD_QUEUE,
        '04n': ft.Icons.CLOUD_QUEUE,
        '09d': ft.Icons.GRAIN,
        '09n': ft.Icons.GRAIN,
        '10d': ft.Icons.WATER_DROP,
        '10n': ft.Icons.WATER_DROP,
        '11d': ft.Icons.FLASH_ON,
        '11n': ft.Icons.FLASH_ON,
        '13d': ft.Icons.AC_UNIT,
        '13n': ft.Icons.AC_UNIT,
        '50d': ft.Icons.FOGGY,
        '50n': ft.Icons.FOGGY,
    }
    return icon_map.get(icon_code, ft.Icons.WB_SUNNY)

def get_color(color_name):
    """Obtiene color de ft.Colors por nombre"""
    return getattr(ft.Colors, color_name, ft.Colors.BLUE_900)


def get_temperature_symbol(units):
    return "°C" if units == "metric" else "°F"


def format_temperature(value, units):
    return f"{value}{get_temperature_symbol(units)}"


def format_wind_speed(value, units):
    if units == "imperial":
        return f"Viento: {value} mph"
    return f"Viento: {value} m/s"


def format_weather_error(result):
    """Mensaje amigable según el tipo de error devuelto por el servicio."""
    error_type = result.get("error_type", "unknown")
    detail = result.get("error", "Error desconocido")

    messages = {
        "no_internet": "Sin conexión a Internet. Verifica tu red e inténtalo de nuevo.",
        "timeout": "La solicitud tardó demasiado. Comprueba tu conexión e inténtalo de nuevo.",
        "connection_error": "No se pudo conectar con el servidor del clima.",
        "network_error": "Ocurrió un error de red al consultar el clima.",
        "invalid_response": "La respuesta del servidor no es válida. Inténtalo más tarde.",
        "city_not_found": "Ciudad no encontrada. Verifica el nombre e inténtalo de nuevo.",
        "api_key_error": "Error de configuración de la API. Revisa tu clave en el archivo .env.",
        "invalid_input": detail,
    }
    return messages.get(error_type, detail)