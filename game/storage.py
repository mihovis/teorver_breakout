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
    
def save_result(score: int, level: int, won: bool, file_path: Path = settings.RESULTS_FILE) -> list[dict[str, Any]]:
    records = load_results(file_path)
    records.append({"score": int(score), "level": int(level), "status": "Зачет" if won else "Пересдача"})
    records.sort(key=lambda r: int(r.get("score", 0)), reverse=True)
    records = records[:10]
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    return records