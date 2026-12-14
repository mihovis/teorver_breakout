"""Тесты игрового движка GameEngine."""

import unittest

from game.engine import GameEngine
from game import settings


class TestGameEngine(unittest.TestCase):
    """Проверяет состояние игры, запуск сессии и завершение с результатами."""

    def test_initial_state_defaults(self) -> None:
        """Проверяет стартовое состояние движка с параметрами по умолчанию."""
        engine = GameEngine(headless=True)

        self.assertEqual(engine.state, "menu")
        self.assertEqual(engine.lives, settings.INITIAL_LIVES)
        self.assertEqual(engine.score, 0)
        self.assertEqual(engine.level, 1)
        self.assertFalse(engine.saved)

    def test_start_game_playing(self) -> None:
        """Проверяет переход из меню в игровое состояние и загрузку уровня."""
        engine = GameEngine(headless=True)
        engine.start_new_game(keep_menu=False)

        self.assertEqual(engine.state, "playing")
        self.assertGreater(len(engine.bricks), 0)
        self.assertEqual(len(engine.powerups), 0)

    def test_load_level(self) -> None:
        """Проверяет загрузку кирпичей второго уровня и сброс объектов."""
        engine = GameEngine(headless=True)
        engine._load_level(2)

        self.assertEqual(engine.level, 2)
        self.assertGreater(len(engine.bricks), 0)
        self.assertEqual(len(engine.powerups), 0)

    def test_finish_game_victory(self) -> None:
        """Проверяет завершение сессии при победе (зачет) и сохранение результата."""
        engine = GameEngine(headless=True)
        engine.score = 500
        engine._finish_game(won=True)

        self.assertEqual(engine.state, "victory")
        self.assertTrue(engine.saved)
        self.assertGreater(engine.best_score, 0)

    def test_finish_game_game_over(self) -> None:
        """Проверяет завершение сессии при проигрыше (пересдача) и сохранение результата."""
        engine = GameEngine(headless=True)
        engine.score = 120
        engine._finish_game(won=False)

        self.assertEqual(engine.state, "game_over")
        self.assertTrue(engine.saved)

    def test_custom_parameters(self) -> None:
        """Проверяет передачу кастомных параметров в движок."""
        engine = GameEngine(
            headless=True,
            player_name="Alex",
            difficulty="hard",
            speed_factor=1.5,
            initial_lives=5,
        )

        self.assertEqual(engine.player_name, "Alex")
        self.assertEqual(engine.difficulty, "hard")
        self.assertEqual(engine.speed_factor, 1.5)
        self.assertEqual(engine.lives, 5)


if __name__ == "__main__":
    unittest.main()