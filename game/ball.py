"""Мяч ("Формула Байеса") и физика отскоков."""

import math
import pygame

from game import settings


class Ball:
    """
    Мяч, отскакивающий от стен, кирпичей и зачетки.
    
    Attributes:
        x: Координата центра мяча по горизонтали.
        y: Координата центра мяча по вертикали.
        radius: Радиус мяча в пикселях.
        base_speed: Базовая скорость мяча.
        speed: Текущая скорость мяча.
        vx: Горизонтальная составляющая вектора скорости.
        vy: Вертикальная составляющая вектора скорости.
    """
    
    def __init__(
        self,
        x: float = settings.SCREEN_WIDTH / 2,
        y: float = settings.SCREEN_HEIGHT / 2,
        speed: float = settings.BALL_BASE_SPEED,
        screen_width: int = settings.SCREEN_WIDTH,
        screen_height: int = settings.SCREEN_HEIGHT,
        top_bound: int = settings.HUD_HEIGHT,
    ) -> None:
        """Создает мяч с начальными координатами и скоростью.

        Args:
            x: Начальная координата X центра.
            y: Начальная координата Y центра.
            speed: Базовая скорость движения.
            screen_width: Ширина игрового поля.
            screen_height: Высота игрового поля.
            top_bound: Верхняя граница отражения.
        """
        self.x = float(x)
        self.y = float(y)
        self.radius = settings.BALL_RADIUS
        self.base_speed = float(speed)
        self.speed = float(speed)
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.top_bound = top_bound
        self.vx = 0.0
        self.vy = 0.0
        self._launch(20.0)
    
    def _launch(self, angel_deg: float) -> None:
        """Задает вектор скорости по углу отколения от вертикали вверх."""
        rad = math.radians(angel_deg)
        self.vx = self.speed * math.sin(rad)
        self.vy = -self.speed * math.cos(rad)
    
    @property
    def rect(self) -> pygame.Rect:
        """Ограничивающий прямоугольник мяча для проверки столкновений."""
        r = self.radius
        return pygame.Rect(int(self.x - r), int(self.y - r), r * 2, r * 2)
        