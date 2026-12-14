"""Движок игры"""

import pygame

from game import settings
from game.ball import Ball
from game.bricks import LEVELS_HARD, Brick, create_level_bricks
from game.mechanics import EffectsManager, PowerUp, maybe_spawn_powerup
from game.paddle import Paddle
from game.storage import load_results, save_result

class GameEngine:
    """ Управляет игровым циклом, состояниями, физикой и отрисовкой картинки.
    
    Attributes:
        headless: Режим без создания окна (используется для автотестов).
        state: Текущее состояние игры ("menu", "playing", "level_clear", "victory", "game_over").
        score: Текущий счет игрока.
        lives: Количество жизней игрока.
        level: Текущий номер билета
    """

    def __init__ (
        self,
        headless: bool = False,
        player_name: str = "Игрок",
        difficulty: str = "normal",
        speed_factor: float = 1.0,
        initial_lives: int = settings.INITIAL_LIVES,            
    ) -> None:
        """ Инициализирует pygame, экран, часы и шрифты
        
        Args:
            headless: Если ``True``, рендеринг идет в буферную поверхность без окна
            player_name: Имя игрока,
            difficulty: Выбранная уровень сложности.
            speed_factor: Множитель базовой скорости мяча.
            initial_lives: Количество игровых попыток.
        """
        if not pygame.get_init():
            pygame.init()
        
        self.headless = headless
        self.player_name = player_name
        self.difficulty = difficulty
        self.speed_factor = speed_factor
        self.initial_lives = initial_lives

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
        self.effects = EffectsManager()
        self.bricks: list[Brick] = []
        self.powerups: list[PowerUp] = []

        """Сложность влияет на скорость мяча и вероятность бонусов"""
        if difficulty == "hard":
            self.ball.set_speed_factor(speed_factor * 1.5)  # ускорение + множитель сложности
            self.powerup_chance = settings.POWERUP_DROP_CHANCE_HARD
        else:
            self.ball.set_speed_factor(speed_factor)
            self.powerup_chance = settings.POWERUP_DROP_CHANCE_NORMAL

        self.state = "menu"  # начальное состояние игры
        self.score = 0
        self.lives = initial_lives
        self.level = 1
        records = load_results()
        self.best_score = int(records[0].get("score", 0)) if records else 0
        self.saved = False

        self.start_new_game(keep_menu=True)

    def start_new_game(self, keep_menu: bool = False) -> None:
        """Сбрысывает счет, попытки и запускает игру с первого уровня.
        
        Args:
            keep_menu: Если ``True``, оставляет игру в состоянии стартового меню.
        """
        self.score = 0
        self.lives = self.initial_lives
        self.saved = False
        self.effects.phrase_timer = 0.0
        self._load_level(1)
        self.state = "menu" if keep_menu else "playing"

    def _load_level(self, level: int) -> None:
        """Загружает кирпичи уровня и сбрасывает платформу, мяч эффекты."""
        self.level = level
        self.bricks = create_level_bricks(level, difficulty=self.difficulty)
        self.powerups.clear()
        self.paddle.reset()
        self.ball.reset(self.paddle.rect)
        self.effects.clear(self.paddle, self.ball)
        if self.difficulty == "hard":
            self.ball.set_speed_factor(self.speed_factor * 1.5)
        else:
            self.ball.set_speed_factor(self.speed_factor)

    def _finish_game(self, won: bool) -> None:
        """Завершает сессию (зачет или пересдача) и сохраняет результат."""
        self.state = "victory" if won else "game_over"
        if not self.saved:
            save_result(
                self.score, 
                self.level,
                won,
                self.player_name,
                self.difficulty,
                self.initial_lives,
            )
            self.best_score = max(self.best_score, self.score)
            self.saved = True

    def handle_events(self) -> None:
        """Обрабатывает события закрытия окна и нажатия клавиш."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key in (pygame.K_SPACE, pygame.K_RETURN):
                    if self.state == "menu":
                        self.state = "playing"
                    elif self.state == "level_clear":
                        self._load_level(self.level + 1)
                        self.state = "playing"
                    elif self.state in ("victory", "game_over"):
                        self.start_new_game()
    def step(self, dt: float) -> None:
        """Выполняет один шаг обновления игровой логики и физики

        Args:
            dt: Прошедшее время кадра в секундах
        """
        self.effects.update(dt, self.paddle, self.ball)
        if self.state != "playing":
            return
        
        keys = pygame.key.get_pressed()
        direction = (keys[pygame.K_RIGHT] or keys[pygame.K_d]) - (
            keys[pygame.K_LEFT] or keys[pygame.K_a]
        )
        if direction:
            self.paddle.move(float(direction), dt)

        if self.ball.update(dt):
            self.lives -= 1
            self.effects.trigger_phrase()
            if self.lives <= 0:
                self._finish_game(won=False)
                return
            self.effects.clear(self.paddle, self.ball)
            self.paddle.reset()
            self.ball.reset(self.paddle.rect)
            return
        self.ball.bounce_off_paddle(self.paddle.rect)

        for brick in self.bricks:
            if not brick.destroyed and self.ball.bounce_off_rect(brick.rect):
                self.score += brick.hit()
                if brick.destroyed:
                    bonus = maybe_spawn_powerup(brick.rect, chance=self.powerup_chance)
                    if bonus:
                        self.powerups.append(bonus)
                break

        for powerup in self.powerups:
            powerup.update(dt)
            if powerup.active and powerup.rect.colliderect(self.paddle.rect):
                self.score += self.effects.apply(powerup, self.paddle, self.ball)
        self.powerups = [p for p in self.powerups if p.active]

        if all(b.destroyed for b in self.bricks):
            if self.level >= len(LEVELS_HARD):
                self._finish_game(won=True)
            else:
                self.state = "level_clear"

    def render(self) -> None:
        """Отрисовывает фон. HUD, все текущие сущности и оверлей состояния"""
        self.screen.fill(settings.BG_COLOR)

        pygame.draw.rect(
            self.screen,
            settings.HUD_COLOR,
            (0, 0, settings.SCREEN_WIDTH, settings.HUD_HEIGHT)
        )
        hud_text = (
            f"Билет: {self.level}/{len(LEVELS_HARD)}   |   Попытки: {self.lives}   |   "
            f"Счет: {self.score}   |   Рекорд: {self.best_score}"
        )
        
        hud_surf = self.font.render(hud_text, True, settings.TEXT_COLOR)
        self.screen.blit(hud_surf, (20, 14))

        for brick in self.bricks:
            brick.draw(self.screen, self.font, self.small_font)
        for powerup in self.powerups:
            powerup.draw(self.screen, self.small_font)

        self.paddle.draw(self.screen, self.font)
        self.ball.draw(self.screen, self.small_font)
        self.effects.draw_phrase(self.screen, self.font)

        if self.state != "playing":
            self._draw_overlay()

        if not self.headless:
            pygame.display.flip()

    def _draw_overlay(self) -> None:
        """Отрисовывает затемненный экран меню, перехода между уровнями или финала."""
        overlay = pygame.Surface((settings.SCREEN_WIDTH, settings.SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((10, 14, 24, 180))
        self.screen.blit(overlay, (0, 0))

        titles = {
            "menu": ("TERVER BREAKOUT", "Нажмите SPACE для старта (<- / -> или A / D)"),
            "level_clear": (f"Билет {self.level} СДАН!", "Нажмите SPACE для следующего билета"),
            "victory": ("ПОЗДРАВЛЯЕМ! ЗАЧЕТ ПОЛУЧЕН!", f"Счет: {self.score}. SPACE — заново, ESC — выход"),
            "game_over": ("ПЕРЕСДАЧА!", f"Счет: {self.score}. SPACE — заново, ESC — выход"),
        }
        title, subtitle = titles[self.state]
        cx, cy = settings.SCREEN_WIDTH // 2, settings.SCREEN_HEIGHT // 2
        t_surf = self.title_font.render(title, True, settings.TEXT_COLOR)
        s_surf = self.font.render(subtitle, True, settings.TEXT_COLOR)
        self.screen.blit(t_surf, t_surf.get_rect(center=(cx, cy - 25)))
        self.screen.blit(s_surf, s_surf.get_rect(center=(cx, cy + 25)))

    def run(self) -> None:
        """запускает базовый цикл окна до закрытия"""
        while self.running:
            dt = min(self.clock.tick(settings.FPS) / 1000.0, 0.05)
            self.handle_events()
            self.step(dt)
            self.render()
        pygame.quit()