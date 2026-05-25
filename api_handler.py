from services.weather_service import get_weather
from services.storage_service import get_units
from services.connectivity_service import has_internet

def fetch_weather(city):
    return get_weather(city)

def fetch_units():
    return get_units()

def check_internet_connection():
    return has_internet()