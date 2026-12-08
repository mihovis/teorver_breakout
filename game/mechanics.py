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
    
            Attributes:
                dt: Прошедшее время кадра в секундах.
            """
            if self.active:
                self.rect.y += int(settings.POWERUP_SPEED * dt)
                if self.rect.top > settings.SCREEN_HEIGHT:
                    self.active = False

    def draw(self, surface: pygame.Surface, font: pygame.font.Font) -> None:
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
    chance: float = settings.POWERUP_DROP_CHANCE,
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
            
        """