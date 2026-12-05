"""Бонусы, антибонусы, временные эффекты и реплики преподавателя."""

from dataclasses import dataclass
import random
import pygame

from game import settings
from game.ball import Ball
from game.paddle import Paddle

POWERUP_STYLES = {
    "cheat_sheet": ("Шпаргалка", settings.BONUS_GREEN),
    "lucky_ticket": ("Удачный билет", settings.BONUS_CYAN),
    "extra_question": ("Доп. вопрос!", settings.PENALTY_RED),
}

@dataclass
class PowerUp:
    rect: pygame.Rect
    kind: str
    active: bool = True