import os
from dotenv import load_dotenv

# Cargar variables del archivo .env
load_dotenv()

# Configuración de la API
API_KEY = os.getenv("OPENWEATHER_API_KEY", "").strip()
USE_MOCK_DATA = os.getenv("USE_MOCK_DATA", "false").strip().lower() in (
    "true",
    "1",
    "yes",
)
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"
UNITS = os.getenv("UNITS", "metric")
DEFAULT_UNITS = UNITS if UNITS in ("metric", "imperial") else "metric"
LANGUAGE = os.getenv("LANGUAGE", "es")
MAX_HISTORY_ITEMS = 10

# Almacenamiento local (JSON)
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
DATA_FILE = os.path.join(DATA_DIR, "user_data.json")

# Resiliencia y red
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))
CONNECTIVITY_CHECK_TIMEOUT = int(os.getenv("CONNECTIVITY_CHECK_TIMEOUT", "3"))
CONNECTIVITY_CHECK_HOST = ("8.8.8.8", 53)
API_HEALTH_URL = "https://api.openweathermap.org"

# Configuración de la aplicación
APP_TITLE = os.getenv("APP_TITLE", "App del Clima")
THEME_MODE = os.getenv("THEME_MODE", "light")

# Configuración de la UI
CARD_WIDTH = 350
CARD_BORDER_RADIUS = 15
ANIMATION_DURATION = 600

# Configuración de colores
PRIMARY_COLOR = "BLUE_900"
SECONDARY_COLOR = "BLUE_600"
ACCENT_COLOR = "ORANGE_500"
CARD_BG_COLOR = "BLUE_50"