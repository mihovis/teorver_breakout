"""Сохранение и загрузка результатов игры в JSON."""

import json
from pathlib import Path
from typing import Any

from game import settings


def load_results(file_path: Path = settings.RESULTS_FILE) -> list[dict[str, Any]]:
    if not file_path.exists():
        return []
    try:
        data = json.loads(file_path.read_text(encoding="utf-8") or "[]")
        return [item for item in data if isinstance(item, dict)] if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []