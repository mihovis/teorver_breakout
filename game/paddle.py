"""Платформа игрока ("Зачетка")."""

import pygame

from game import settings


class Paddle:
    """
    Управляемая зачетная книжка в нижней части экрана.
    
    Attributes:
        screen_width: Ширина игрового поля в пикселях.
        base_width: Базовая ширина платформы без модификаторов.
        rect: Прямоугольник коллизии и отрисовки платформы.
        x: Точная горизонтальная координата левого края платформы.
    """
    
    def __init__(self, screen_width: int = settings.SCREEN_WIDTH, screen_height: int = settings.SCREEN_HEIGHT) -> None:
        """
        Инициализирует платформу по центру в нижней части экрана.

        Args:
            screen_width: Ширина экрана в пикселях.
            screen_height: Высриа экрана в пикселях.
        """
        self.screen_width = screen_width
        self.base_width = settings.PADDLE_WIDTH
        self.rect = pygame.Rect(
            (screen_width - self.base_width) // 2,
            screen_height - 42,
            self.base_width,
            settings.PADDLE_HEIGHT,
        )
        self.x = float(self.rect.x)
        
    def move(self, direction: float, dt: float) -> None:
        """
        Двигает зачетку влево или вправо в пределах экрана.

        Args:
            direction: Направление движения (отрицательное - влево, положительное - вправо).
            dt: Прошелшее время кадра в секундах.
        """
        self.x += direction * settings.PADDLE_SPEED * dt
        self.x += max(0.0, min(self.x, float(self.screen_width - self.rect.width)))
        self.rect.x = int(round(self.x))
        
    def draw(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
        """
        Рисует зачетку с золотой рамкой и надписью "ЗАЧЕТКА"

        Args:
            surface: Целевая поверхность для отрисовки.
            font: Шрифт для текста на платформе.
        """
        pygame.draw.rect(surface, settings.PADDLE_COLOR, self.rect, border_radius=5)
        pygame.draw.rect(surface, settings.GOLD_COLOR, self.rect, width=2, border_radius=5)
        label = font.render(settings.PADDLE_LABEL, True, settings.GOLD_COLOR)
        surface.blit(label, label.get_rect(center=self.rect.center))
            
    def set_width_factor(self, factor: float) -> None:
        """Временно изменяет ширину зачетки с сохранением ее центра.

        Args:
            factor: Множитель относительно базовой ширины платформы.
        """
        new_w = int(round(self.base_width * factor))
        new_w = max(settings.PADDLE_MIN_WIDTH, min(new_w, settings.PADDLE_MAX_WIDTH))
        cx = self.rect.centerx
        self.rect.width = new_w
        self.x = max(0.0, min(float(cx - new_w // 2), float(self.screen_width - new_w)))
        self.rect.x = int(round(self.x))

    def reset(self) -> None:
        """Возвращает зачетку в центр экрана и сбрасывает ширину к базовой."""
        self.set_width_factor(1.0)
        self.x = float((self.screen_width - self.rect.width) // 2)
        self.rect.x = int(self.x)

    def move(self, direction: float, dt: float) -> None:
            """Двигает зачетку влево или вправо в пределах экрана.
    
            Args:
                direction: Направление движения (отрицательное — влево, положительное — вправо).
                dt: Прошедшее время кадра в секундах.
            """
            self.x += direction * settings.PADDLE_SPEED * dt
            self.x = max(0.0, min(self.x, float(self.screen_width - self.rect.width)))
            self.rect.x = int(round(self.x))