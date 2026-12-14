"""Сохранение и загрузка результатов игры в JSON."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any

from game import settings


def load_results(file_path: Path = settings.RESULTS_FILE) -> list[dict[str, Any]]:
    """Загружает список результатов из JSON-файла.

    При отсутствии файла или поврежденном содержимом возвращает пустой список.

    Args:
        file_path: Путь к файлу результатов.

    Returns:
        Список словарей с сохраненными результатами.
    """
    if not file_path.exists():
        return []
    try:
        data = json.loads(file_path.read_text(encoding="utf-8") or "[]")
        return [item for item in data if isinstance(item, dict)] if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def save_result(
    score: int,
    level: int,
    won: bool,
    player_name: str,
    difficulty: str,
    attempts: int,
    file_path: Path = settings.RESULTS_FILE,
) -> list[dict[str, Any]]:
    """Сохраняет результат игровой сессии (топ-10, отсортированный по убыванию очков).

    Args:
        score: Набранные очки.
        level: Достигнутый уровень (билет).
        won: ``True``, если зачет получен (все уровни пройдены).
        player_name: Имя игрока.
        difficulty: Выбранная уровень сложности.
        attempts: Количество игровых попыток.
        file_path: Путь к JSON-файлу результатов.

    Returns:
        Обновленный список рекордов.
    """
    records = load_results(file_path)
    records.append(
        {
            "score": int(score),
            "level": int(level),
            "status": "Зачет" if won else "Пересдача",
            "player_name": player_name,
            "difficulty": difficulty,
            "attempts": attempts,
            "timestamp": datetime.now().isoformat(),
        }
    )
    records.sort(key=lambda r: int(r.get("score", 0)), reverse=True)
    records = records[:10]
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    return records