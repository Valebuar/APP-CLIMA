import requests

from config import settings
from services.connectivity_service import ConnectivityService
from utils.validators import validate_weather_payload


class WeatherService:
    def __init__(self, use_mock_data=False):
        self.api_key = settings.API_KEY
        self.base_url = settings.BASE_URL
        self.use_mock_data = use_mock_data
        self.connectivity = ConnectivityService()

    def get_weather(self, city_name, units=None):
        units = units or settings.DEFAULT_UNITS
        city_name = (city_name or "").strip()

        if not city_name:
            return self._error("Ingresa el nombre de una ciudad.", "invalid_input")

        if len(city_name) < 2:
            return self._error(
                "El nombre de la ciudad es demasiado corto.",
                "invalid_input",
            )

        if self.use_mock_data:
            return self.get_mock_weather(city_name, units)

        if not self.connectivity.has_internet():
            return self._error(
                "Sin conexión a Internet. Verifica tu red e inténtalo de nuevo.",
                "no_internet",
            )

        try:
            params = {
                "q": city_name,
                "appid": self.api_key,
                "units": units,
                "lang": settings.LANGUAGE,
            }

            response = requests.get(
                self.base_url,
                params=params,
                timeout=settings.REQUEST_TIMEOUT,
            )

            try:
                data = response.json()
            except ValueError:
                return self._error(
                    "La respuesta del servidor no es válida.",
                    "invalid_response",
                )

            is_valid, validation_error = validate_weather_payload(data)
            if not is_valid:
                error_type = self._classify_api_error(
                    response.status_code,
                    validation_error,
                )
                return self._error(validation_error, error_type)

            if response.status_code != 200:
                return self._error(
                    data.get("message", "No se pudo obtener el clima."),
                    self._classify_api_error(response.status_code, ""),
                )

            return {
                "success": True,
                "data": {
                    "city": data["name"],
                    "country": data["sys"]["country"],
                    "temperature": round(data["main"]["temp"]),
                    "feels_like": round(data["main"]["feels_like"]),
                    "description": data["weather"][0]["description"].title(),
                    "humidity": data["main"]["humidity"],
                    "pressure": data["main"]["pressure"],
                    "wind_speed": data["wind"]["speed"],
                    "icon": data["weather"][0]["icon"],
                    "units": units,
                },
            }

        except requests.Timeout:
            return self._error(
                "La solicitud tardó demasiado. Comprueba tu conexión e inténtalo de nuevo.",
                "timeout",
            )
        except requests.ConnectionError:
            return self._error(
                "No se pudo conectar con el servidor del clima.",
                "connection_error",
            )
        except requests.RequestException:
            return self._error(
                "Ocurrió un error de red al consultar el clima.",
                "network_error",
            )
        except (KeyError, TypeError, ValueError):
            return self._error(
                "Los datos recibidos no pudieron procesarse.",
                "invalid_response",
            )

    def _classify_api_error(self, status_code, message):
        message_lower = (message or "").lower()
        if status_code == 404 or "not found" in message_lower:
            return "city_not_found"
        if status_code == 401 or "invalid api" in message_lower:
            return "api_key_error"
        return "api_error"

    def _error(self, message, error_type):
        return {
            "success": False,
            "error": message,
            "error_type": error_type,
        }

    def get_mock_weather(self, city_name, units="metric"):
        """Datos de prueba para desarrollo"""
        import random

        if units == "imperial":
            temperatures = [68, 72, 77, 64, 82, 86]
            wind_range = (2.0, 22.0)
        else:
            temperatures = [20, 22, 25, 18, 28, 30]
            wind_range = (1.0, 10.0)

        descriptions = [
            "Soleado",
            "Parcialmente nublado",
            "Nublado",
            "Lluvioso",
            "Tormentoso",
        ]
        temp = random.choice(temperatures)

        return {
            "success": True,
            "data": {
                "city": city_name.title(),
                "country": "AR",
                "temperature": temp,
                "feels_like": temp + (3 if units == "imperial" else 2),
                "description": random.choice(descriptions),
                "humidity": random.randint(40, 90),
                "pressure": random.randint(1000, 1020),
                "wind_speed": round(random.uniform(*wind_range), 1),
                "icon": "02d",
                "units": units,
            },
        }
