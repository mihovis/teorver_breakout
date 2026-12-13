"""Точка входа для запуска игры «Последний коллоквиум - зачетка на асфальте»."""

from __future__ import annotations

from game.engine import GameEngine


def main() -> None:
    """Создает и запускает игровой движок."""
    engine = GameEngine()
    engine.run()


if __name__ == "__main__":
    main()