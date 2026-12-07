"""Кирпичи (темы коллоквиумы) и раскладки уровней."""

from dataclasses import dataclass
import pygame

from game import settings


@dataclass
class Brick:
    """
    Блок с темой по теории вероятностей и математической стастике.
    
    Attributes:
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
        pass
    
LEVELS = ()