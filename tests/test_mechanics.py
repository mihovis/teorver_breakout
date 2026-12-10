"""Тесты кирпичей, бонусов, антибонусов и реплик преподавателя."""

import unittest
import pygame

from game import settings
from game.bricks import Brick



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