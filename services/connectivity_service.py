import socket

import requests

from config import settings


class ConnectivityService:
    """Comprueba disponibilidad de red e Internet."""

    def __init__(self):
        self._host, self._port = settings.CONNECTIVITY_CHECK_HOST
        self._timeout = settings.CONNECTIVITY_CHECK_TIMEOUT

    def has_internet(self):
        try:
            socket.create_connection(
                (self._host, self._port),
                timeout=self._timeout,
            )
            return True
        except OSError:
            return False

    def can_reach_weather_api(self):
        if not self.has_internet():
            return False
        try:
            response = requests.head(
                settings.API_HEALTH_URL,
                timeout=self._timeout,
                allow_redirects=True,
            )
            return response.status_code < 500
        except requests.RequestException:
            return False
