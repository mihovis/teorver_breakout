"""Движок игры"""

import pygame
from game import settings
from game.ball import Ball
from game.bricks import Brick
from game.mechanics import PowerUp
from game.paddle import Paddle
from game.storage import load_results

class GameEngine:
    """ Управляет игровым циклом, состояниями, физикой и отрисовкой картинки.
    
    Attributes:
        headless: Режим без создания окна (используется для автотестов).
        state: Текущее состояние игры (например, "menu", "playing", "level_clear", "victory", "game_over").
        score: Текущий счет игрока.
        lives: Количество жизней игрока.
        level: Текущий номер билета
    """

    def __init__ (self, headless: bool = False) -> None:
        """ Инициализирует pygame, экран, часы и шрифты
        
        Args:
            headless: Если ``True``, рендеринг идет в буферную поверхность без окна
        
        """
        if not pygame.get_init():
            pygame.init()
        
        self.headless = headless
        if headless:
            self.screen = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
        else:
            self.screen = pygame.display.set_mode((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT))
            pygame.display.set_caption(settings.GAME_TITLE)

        self.clock = pygame.time.Clock()
        self.running = True

        self.font = pygame.font.SysFont("arial,dejavusans", 18, bold=True)
        self.small_font = pygame.font.SysFont("arial,dejavusans", 12, bold=True)
        self.title_font = pygame.font.SysFont("arial,dejavusans", 34, bold=True)

        self.paddle = Paddle()
        self.ball = Ball()
        self.bricks: list[Brick] = []
        self.powerups: list[PowerUp] = []

        self.state = "menu"  # начальное состояние игры
        self.score = 0
        self.lives = settings.INITIAL_LIVES
        self.level = 1
        records = load_results()
        self.best_score = int(records[0]["score"]) if records else 0
        self.saved = False

    def reset_entities(self) -> None:
        """Возвращает платформу в центр и ставит мяч над нейй"""
        self.paddle.reset()
        self.ball.reset(self.paddle.rect)

# Ожидаю доработки соседних модулей для _load_level, step и render:
# - ball.py: update, отскоки, draw
# - bricks.py: раскладки в LEVELS и генерация кирпичей уровня
# - mechanics.py: методы EffectsManager (эффекты и реплики)

    def run(self) -> None:
        """запускает базовый цикл окна до закрытия"""
        while self.running:
            self.clock.tick(settings.FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            self.screen.fill(settings.BG_COLOR)
            if not self.headless:
                pygame.display.flip()
        pygame.quit()