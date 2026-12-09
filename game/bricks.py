"""Кирпичи (темы коллоквиумы) и раскладки уровней."""

from dataclasses import dataclass
import pygame

from game import settings


@dataclass
class Brick:
    """
    Блок с темой по теории вероятностей и математической стастике.
    
    Attributes:
        rect: Позиция и размеры кирпича.
        text: Отображаемая тема или сообщение после повреждения брони.
        hits: Оставшееся количество ударов до разрушения.
        max_hits: Исходная прочность блока (1 — обычный, 2 — бронированный).
        destroyed: Флаг разрушения блока.
    """
    
    rect: pygame.Rect
    text: str
    hits: int = 1
    max_hits: int = 1
    destroyed: bool = False
    
    def hit(self) -> int:
        """
        Обрабатывает попадание мяча по кирпичу.
        
        При пробитии первого уровня брони меняет текст на "А теперь без конспекта!".

        Returns:
            Количество очков при разрушении блока или "0", если блок уцелел.
        """
        if self.destroyed:
            return 0
        self.hits -= 1
        if self.hits <= 0:
            self.destroyed = True
            return 50 if self.max_hits >= 2 else 20
        self.text = settings.ARMORED_DAMAGED_TEXT
        return 0
    
    def draw(self, surface: pygame.Surface, font: pygame.font.Font, small_font: pygame.font.Font) -> None:
        """
        Рисует кирпич и текст темы в текущем состоянии.

        Args:
            surface: Целевая поверхность для отрисовки.
            font: Целевая поверхность для отрисовки.
            small_font: Уменьшенный шрифт для длинной надписи поврежденного блока.
        """
        if self.destroyed:
            return
        if self.max_hits >= 2:
            color = settings.ARMORED_DAMAGED_COLOR if self.hits == 1 else settings.ARMORED_COLOR
        else:
            color = settings.BASIC_COLOR
            
        pygame.draw.rect(surface, color, self.rect, border_radius=5)
        pygame.draw.rect(surface, settings.TEXT_COLOR, self.rect, width=2, border_radius=5)
        
        active_font = small_font if len(self.text) > 14 else font
        label = active_font.render(self.text, True, settings.TEXT_COLOR)
        surface.blit(label, label.get_rect(center=self.rect.center))

LEVELS = ()