"""Мяч ("Формула Байеса") и физика отскоков."""

import math
import pygame

from game import settings


class Ball:
    """
    Мяч, отскакивающий от стен, потолка, кирпичей и зачетки.
    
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
    
    def _launch(self, angle_deg: float) -> None:
        """Задает вектор скорости по углу отклонения от вертикали вверх."""
        rad = math.radians(angle_deg)
        self.vx = self.speed * math.sin(rad)
        self.vy = -self.speed * math.cos(rad)
    
    @property
    def rect(self) -> pygame.Rect:
        """Ограничивающий прямоугольник мяча для проверки столкновений."""
        r = self.radius
        return pygame.Rect(int(self.x - r), int(self.y - r), r * 2, r * 2)
    
    def reset(self, paddle_rect: pygame.Rect) -> None:
        """
        Ставит мяч над центром зачетки и сбрасывает скорость к базовой.

        Args:
            paddle_rect: Прямоугольник платформы игрока.
        """
        self.speed = self.base_speed
        self.x = float(paddle_rect.centerx)
        self.y = float(paddle_rect.top - self.radius - 2)
        self._launch(20.0)
        
    def set_speed_factor(self, factor: float) -> None:
        """
        Временно изменяет скорость мяча с сохранением направления движения.

        Args:
            factor: Множитель относительно базовой скорости.
        """
        new_speed = max(settings.BALL_MIN_SPEED, min(self.base_speed * factor, settings.BALL_MAX_SPEED))
        mag = math.hypot(self.vx, self.vy)
        if mag > 0:
            self.vx *= new_speed / mag
            self.vy *= new_speed / mag
        else:
            self.vy = -new_speed
        self.speed = new_speed
    
    def update(self, dt: float) -> bool:
        """
        Обновляет позицию мяча и обрабатывает отскоки от стен и потолка.

        Args:
            dt: Прошедшее время кадра в секундах.

        Returns:
            ``True``, если мяч упал ниже нижней границы экрана, иначе ``False``
        """
        self.x += self.vx * dt
        self.y += self.vy * dt
        
        if self.x - self.radius <= 0:
            self.x = float(self.radius)
            self.vx = abs(self.vx)
        elif self.x + self.radius >= self.screen_width:
            self.x = float(self.screen_width - self.radius)
            self.vx = -abs(self.vx)
        
        if self.y - self.radius <= self.top_bound:
            self.y = float(self.top_bound + self.radius)
            self.vy = abs(self.vy)
        
        return self.y - self.radius > self.screen_height
    
    def bounce_off_paddle(self, paddle_rect: pygame.Rect) -> bool:
        """
        Обрабатывает отскок мяча от зачетки с углом, зависящем от точки попадания.

        Args:
            paddle_rect: Прямоугольник платформы «Зачетка».

        Returns:
            ``True``, если столкновение произошло и мяч отскочил.
        """
        if self.vy <= 0 or not self.rect.colliderect(paddle_rect):
            return False
        offset = (self.x - paddle_rect.centerx) / max(1.0, paddle_rect.width / 2)
        offset = max(-1.0, min(1.0, offset))
        self._launch(offset * 60.0)
        self.y = float(paddle_rect.top - self.radius - 1)
        return True
    
    def bounce_off_rect(self, target: pygame.Rect) -> bool:
        """
        Выполняет отскок мяча от прямоугольного препятствия (кирпича).

        Args:
            target: Прямоугольник кирпича.

        Returns:
            ``True``, если зафиксировано пересечение и скорость отражена.
        """
        if not self.rect.colliderect(target):
            return False
        dx = min(self.rect.right - target.left, target.right - self.rect.left)
        dy = min(self.rect.bottom - target.top, target.bottom - self.rect.top)
        if dx < dy:
            self.vx = -self.vx
        else:
            self.vy = -self.vy
        return True
    
    def draw(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
        """
        Рисует мяч "Формула Байеса" с обозначением ``P``.

        Args:
            surface: Целевая поверхность для отрисовки.
            font: Шрифт для символа на мяче.
        """
        pos = (int(round(self.x)), int(round(self.y)))
        pygame.draw.circle(surface, settings.BALL_COLOR, pos, self.radius)
        label = font.render("P", True, settings.BG_COLOR)
        surface.blit(label, label.get_rect(center=pos))