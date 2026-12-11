"""Тесты кирпичей, бонусов, антибонусов и реплик преподавателя."""

import unittest
import pygame
import random

from game import settings
from game.ball import Ball
from game.paddle import Paddle
from game.bricks import Brick
from game.bricks import Brick, create_level_bricks
from game.mechanics import EffectsManager, PowerUp, maybe_spawn_powerup



class TestMechanics(unittest.TestCase):
    """Проверяет разрушение кирпичей, выпадение/действие бонусов и фразы преподавателя."""

    def test_basic_and_armored_bricks(self) -> None:
        """Проверяет разрушение обычного и двухэтапное пробитие бронированного блока."""
        basic = Brick(rect=pygame.Rect(0, 0, 100, 30), text="P(A)", hits=1, max_hits=1)
        self.assertEqual(basic.hit(), 20)
        self.assertTrue(basic.destroyed)

        armored = Brick(rect=pygame.Rect(0, 0, 100, 30), text="ЦПТ", hits=2, max_hits=2)
        self.assertEqual(armored.hit(), 0)
        self.assertFalse(armored.destroyed)
        self.assertEqual(armored.text, settings.ARMORED_DAMAGED_TEXT)
        self.assertEqual(armored.hit(), 50)
        self.assertTrue(armored.destroyed)

    def test_levels_and_powerup_chance(self) -> None:
        """Проверяет генерацию уровня и вероятность выпадения бонусов (~25%)."""
        self.assertTrue(len(create_level_bricks(1)) > 0)
        rng = random.Random(42)
        rect = pygame.Rect(100, 100, 80, 30)
        count = sum(1 for _ in range(1000) if maybe_spawn_powerup(rect, rng=rng, chance=0.25) is not None)
        self.assertTrue(180 < count < 320)
    
    def test_effects_and_phrase_timer(self) -> None:
        """Проверяет применение бонусов/антибонусов и таймеры их завершения."""
        paddle = Paddle()
        ball = Ball()
        effects = EffectsManager()
    
        pts = effects.apply(PowerUp(pygame.Rect(0, 0, 100, 20), "lucky_ticket"), paddle, ball)
        self.assertEqual(pts, 50)
        self.assertLess(ball.speed, ball.base_speed)
    
        effects.apply(PowerUp(pygame.Rect(0, 0, 100, 20), "cheat_sheet"), paddle, ball)
        self.assertGreater(paddle.rect.width, paddle.base_width)
        effects.apply(PowerUp(pygame.Rect(0, 0, 100, 20), "extra_question"), paddle, ball)
        self.assertLess(paddle.rect.width, paddle.base_width)
        self.assertGreater(ball.speed, ball.base_speed)
        
        effects.update(settings.POWERUP_DURATION + 0.1, paddle, ball)
        self.assertEqual(paddle.rect.width, paddle.base_width)
        self.assertAlmostEqual(ball.speed, ball.base_speed, places=2)
        
        phrase = effects.trigger_phrase(rng=random.Random(1))
        self.assertIn(phrase, settings.PROFESSOR_PHRASES)
        effects.update(settings.PHRASE_DURATION + 0.1, paddle, ball)
        self.assertEqual(effects.phrase_timer, 0.0)
        
        
if __name__ == "__main__":
    unittest.main()