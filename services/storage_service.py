import json
from pathlib import Path

from config import settings


class StorageService:
    """Persistencia local de historial y preferencias en archivo JSON."""

    DEFAULT_DATA = {
        "search_history": [],
        "units": settings.DEFAULT_UNITS,
    }

    def __init__(self, data_file=None):
        self.data_file = Path(data_file or settings.DATA_FILE)
        self._ensure_data_file()

    def _ensure_data_file(self):
        self.data_file.parent.mkdir(parents=True, exist_ok=True)
        if not self.data_file.exists():
            self._save_data(self.DEFAULT_DATA.copy())

    def _load_data(self):
        try:
            with self.data_file.open(encoding="utf-8") as file:
                data = json.load(file)
            if isinstance(data, dict):
                return data
        except (OSError, json.JSONDecodeError):
            pass
        return self.DEFAULT_DATA.copy()

    def _save_data(self, data):
        with self.data_file.open("w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    def get_units(self):
        units = self._load_data().get("units")
        return units if units in ("metric", "imperial") else settings.DEFAULT_UNITS

    def set_units(self, units):
        if units not in ("metric", "imperial"):
            return
        data = self._load_data()
        data["units"] = units
        self._save_data(data)

    def get_history(self):
        history = self._load_data().get("search_history", [])
        return history if isinstance(history, list) else []

    def add_to_history(self, city):
        city = city.strip()
        if not city:
            return self.get_history()

        data = self._load_data()
        history = data.get("search_history", [])
        if not isinstance(history, list):
            history = []

        history = [h for h in history if isinstance(h, str) and h.lower() != city.lower()]
        history.insert(0, city)
        data["search_history"] = history[: settings.MAX_HISTORY_ITEMS]
        self._save_data(data)
        return data["search_history"]

    def clear_history(self):
        data = self._load_data()
        data["search_history"] = []
        self._save_data(data)
