"""Кирпичи (темы коллоквиумы) и раскладки уровней."""

from dataclasses import dataclass
import pygame

from game import settings


@dataclass
class Brick:
    """
    Блок с темой по теории вероятностей и математической статистике.
    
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
            font: Основной шрифт для коротких тем.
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

LEVELS_NORMAL = (
    ("212121", "111111", "121121", "111111"),
    ("221122", "121121", "112211", "211112"),
    ("222222", "212212", "121121", "111111"),
)

LEVELS_HARD = (
    ("222222", "222222", "222222", "212212"),
    ("222222", "221122", "221122", "221122"),
    ("222222", "222222", "212212", "221122"),
)

def create_level_bricks(level: int, difficulty: str = "normal") -> list[Brick]:
    """
    Создаёт сетку кирпичей для указанного уровня.

    Args:
        level: Номер уровня (начиная с 1).
        difficulty: Уровень сложности ("normal" — базовая раскладка, "hard" — больше бронированных блоков).

    Returns:
        list[Brick]: Список объектов, отцентрированный по ширине экрана.
    """
    layout = (LEVELS_HARD if difficulty == "hard" else LEVELS_NORMAL)[(level - 1) % len(LEVELS_HARD)]
    cols = len(layout[0])
    total_w = cols * settings.BRICK_WIDTH + (cols - 1) * settings.BRICK_GAP
    start_x = (settings.SCREEN_WIDTH - total_w) // 2
    
    bricks: list[Brick] = []
    b_idx = 0
    a_idx = 0
    
    for row_i, row in enumerate(layout):
        for col_i, cell in enumerate(row):
            x = start_x + col_i * (settings.BRICK_WIDTH + settings.BRICK_GAP)
            y = settings.BRICK_TOP + row_i * (settings.BRICK_HEIGHT + settings.BRICK_GAP)
            rect = pygame.Rect(x, y, settings.BRICK_WIDTH, settings.BRICK_HEIGHT)
            if cell == "2":
                topic = settings.ARMORED_TOPICS[a_idx % len(settings.ARMORED_TOPICS)]
                a_idx += 1
                bricks.append(Brick(rect=rect, text=topic, hits=2, max_hits=2))
            else:
                topic = settings.BASIC_TOPICS[b_idx % len(settings.BASIC_TOPICS)]
                b_idx += 1
                bricks.append(Brick(rect=rect, text=topic, hits=1, max_hits=1))
    return bricks