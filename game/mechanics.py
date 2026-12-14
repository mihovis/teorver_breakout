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
    """Падающий бонус или антибонус, выпадающий из разрушенного кирпича.
    
    Attributes:
        rect: Прямоугольник коллизии и отрисовки объекта.
        kind: Идентификатор типа (``cheat_sheet``, ``lucky_ticket``, ``extra_question``).
        active: Флаг активности объекта на игровом поле.
    """
    rect: pygame.Rect
    kind: str
    active: bool = True

    def update(self, dt: float) -> None:
        """Смещает бонус вниз и деактивирует при выходе за нижнюю границу экрана.
    
        Args:
            dt: Прошедшее время кадра в секундах.
        """
        if self.active:
            self.rect.y += int(settings.POWERUP_SPEED * dt)
            if self.rect.top > settings.SCREEN_HEIGHT:
                self.active = False

    def draw(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
        """Рисует капсулу бонуса или антибонуса с подписью.
        
        Args:
            surface: Целевая поверхность для отрисовки.
            font: Шрифт для названия бонуса.
        """
        if not self.active:
            return
        label_text, color = POWERUP_STYLES[self.kind]
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, settings.TEXT_COLOR, self.rect, width=1, border_radius=10)
        label = font.render(label_text, True, settings.TEXT_COLOR)
        surface.blit(label, label.get_rect(center=self.rect.center))

def maybe_spawn_powerup(
    brick_rect: pygame.Rect,
    rng: random.Random | None = None,
    chance: float = settings.POWERUP_DROP_CHANCE_NORMAL,
) -> PowerUp | None:
    """С заданной вероятностью (~25%) создает падающий бонус на месте блока.

    Args:
        brick_rect: Прямоугольник разрушенного кирпича.
        rng: Опциональный генератор случайных чисел для воспроизводимых тестов.
        chance: Вероятность выпадения бонуса в диапазоне ``[0, 1]``.

    Returns:
        Экземпляр :class:`PowerUp` или ``None``, если бонус не выпал.
    """
    gen = rng or random
    if gen.random() >= chance:
        return None
    kind = gen.choice(tuple(POWERUP_STYLES.keys()))
    rect = pygame.Rect(0, 0, 130, 26)
    rect.center = brick_rect.center
    return PowerUp(rect=rect, kind=kind)

class EffectsManager:
    """Управляет длительностью временных эффектов и баннером преподавателя.

    Attributes:
        width_timer: Оставшееся время действия модификатора ширины зачетки.
        speed_timer: Оставшееся время действия модификатора скорости мяча.
        phrase: Текущая отображаемая фраза преподавателя.
        phrase_timer: Оставшееся время показа фразы преподавателя.
    """
    def __init__(self) -> None:
        """Инициализирует менеджер эффектов с нулевыми таймерами."""
        self.width_timer = 0.0
        self.speed_timer = 0.0
        self.phrase = ""
        self.phrase_timer = 0.0
    
    def apply(self, powerup: PowerUp, paddle: Paddle, ball: Ball) -> int:
        """Применяет эффект подобранного бонуса или антибонуса.
    
        Args:
            powerup: Подобранный объект :class:`PowerUp`.
            paddle: Платформа «Зачетка».
            ball: Мяч «Формула Байеса».
    
        Returns:
            Дополнительные очки (``50`` для «Удачного билета», иначе ``0``).
        """
        powerup.active = False
        if powerup.kind == "cheat_sheet":
            paddle.set_width_factor(1.45)
            self.width_timer = settings.POWERUP_DURATION
            return 0
        if powerup.kind == "lucky_ticket":
            ball.set_speed_factor(0.78)
            self.speed_timer = settings.POWERUP_DURATION
            return 50
        if powerup.kind == "extra_question":
            paddle.set_width_factor(0.7)
            ball.set_speed_factor(1.25)
            self.width_timer = settings.POWERUP_DURATION
            self.speed_timer = settings.POWERUP_DURATION
            return 0
        return 0
    
    def trigger_phrase(self, rng: random.Random | None = None) -> str:
        """Выбирает случайную ироничную фразу преподавателя на 3 секунды.

        Args:
            rng: Опциональный генератор случайных чисел.
        
            Returns:
                Выбранный текст реплики преподавателя.
        """
        gen = rng or random
        self.phrase = gen.choice(settings.PROFESSOR_PHRASES)
        self.phrase_timer = settings.PHRASE_DURATION
        return self.phrase
        
    def clear(self, paddle: Paddle, ball: Ball) -> None:
        """Сбрасывает активные эффекты и возвращает базовые параметры объектов."""
        self.width_timer = 0.0
        self.speed_timer = 0.0
        paddle.set_width_factor(1.0)
        ball.set_speed_factor(1.0)
        
    def update(self, dt: float, paddle: Paddle, ball: Ball) -> None:
        """Обновляет таймеры эффектов и реплики преподавателя.
        
        Args:
             dt: Прошедшее время кадра в секундах.
            paddle: Платформа для восстановления ширины после окончания эффекта.
            ball: Мяч для восстановления скорости после окончания эффекта.
        """
        if self.width_timer > 0:
            self.width_timer = max(0.0, self.width_timer - dt)
            if self.width_timer == 0.0:
                paddle.set_width_factor(1.0)
        
        if self.speed_timer > 0:
            self.speed_timer = max(0.0, self.speed_timer - dt)
            if self.speed_timer == 0.0:
                ball.set_speed_factor(1.0)
        
        if self.phrase_timer > 0:
            self.phrase_timer = max(0.0, self.phrase_timer - dt)

    def draw_phrase(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
        """Рисует баннер с фразой преподавателя в верхней части экрана."""
        
        if self.phrase_timer <= 0 or not self.phrase:
            return
        rect = pygame.Rect(60, settings.HUD_HEIGHT + 6, settings.SCREEN_WIDTH - 120, 34)
        pygame.draw.rect(surface, (50, 24, 34), rect, border_radius=6)
        pygame.draw.rect(surface, settings.PENALTY_RED, rect, width=2, border_radius=6)
        label = font.render(f"Преподаватель: «{self.phrase}»", True, settings.TEXT_COLOR)
        surface.blit(label, label.get_rect(center=rect.center))