REQUIRED_WEATHER_FIELDS = (
    ("name",),
    ("sys", "country"),
    ("main", "temp"),
    ("main", "feels_like"),
    ("main", "humidity"),
    ("main", "pressure"),
    ("wind", "speed"),
    ("weather", 0, "description"),
    ("weather", 0, "icon"),
)


def _get_nested(data, path):
    current = data
    for key in path:
        if isinstance(current, list) and isinstance(key, int):
            if key < 0 or key >= len(current):
                return None
            current = current[key]
        elif isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return None
    return current


def validate_weather_payload(data):
    """
    Valida la estructura de la respuesta de OpenWeatherMap.
    Retorna (es_valido, mensaje_error).
    """
    if not isinstance(data, dict):
        return False, "La respuesta del servidor no tiene el formato esperado."

    api_code = data.get("cod")
    if api_code is not None and str(api_code) != "200":
        message = data.get("message", "Error en la consulta del clima.")
        return False, str(message).strip()

    for path in REQUIRED_WEATHER_FIELDS:
        value = _get_nested(data, path)
        if value is None or value == "":
            return False, "La respuesta del servidor está incompleta."

    try:
        float(data["main"]["temp"])
        float(data["main"]["feels_like"])
        int(data["main"]["humidity"])
        int(data["main"]["pressure"])
        float(data["wind"]["speed"])
    except (TypeError, ValueError):
        return False, "Los datos del clima recibidos no son válidos."

    return True, None
