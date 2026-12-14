"""Точка входа для запуска игры «Последний коллоквиум - зачетка на асфальте»."""

from __future__ import annotations

import argparse

from game.engine import GameEngine


def main() -> None:
    """Создает и запускает игровой движок с параметрами из командной строки."""
    parser = argparse.ArgumentParser(description="Запуск игры Terver Breakout")
    parser.add_argument("--player", type=str, default="Игрок", help="Имя игрока")
    parser.add_argument("--difficulty", type=str, default="normal", help="Уровень сложности")
    parser.add_argument("--speed", type=float, default=1.0, help="Множитель скорости игры")
    parser.add_argument("--attempts", type=int, default=3, help="Количество игровых попыток")

    args = parser.parse_args()

    engine = GameEngine(
        player_name=args.player,
        difficulty=args.difficulty,
        speed_factor=args.speed,
        initial_lives=args.attempts,
    )
    engine.run()

if __name__ == "__main__":
    main()