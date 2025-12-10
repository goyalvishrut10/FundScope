import json
import os
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from config import CACHE_FILE, CACHE_EXPIRY_HOURS


class JsonCacheManager:
    def __init__(self):
        self.file_path = CACHE_FILE
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        if not os.path.exists(self.file_path):
            os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
            with open(self.file_path, 'w') as f:
                json.dump({"assets": {}}, f)

    def _load_cache(self) -> Dict[str, Any]:
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {"assets": {}}

    def _save_cache(self, data: Dict[str, Any]):
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=2)

    def get_asset(self, asset_id: str) -> Optional[Dict[str, Any]]:
        data = self._load_cache()
        asset_data = data.get("assets", {}).get(asset_id)

        if not asset_data: return None

        # Expiry Check
        try:
            last_updated = datetime.fromisoformat(asset_data.get("last_updated"))
            if datetime.now() - last_updated > timedelta(hours=CACHE_EXPIRY_HOURS):
                return None
        except:
            return None

        return asset_data

    def save_asset(self, asset_id: str, asset_data: Dict[str, Any]):
        data = self._load_cache()
        if "assets" not in data: data["assets"] = {}
        data["assets"][asset_id] = asset_data
        self._save_cache(data)