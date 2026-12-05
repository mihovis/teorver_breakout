"""Основные настройки и константы игры «Teorver Breakout»."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_FILE = BASE_DIR / "results" / "results.json"

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 660
FPS = 60
GAME_TITLE = "Teorver Breakout"

INITIAL_LIVES = 3
HUD_HEIGHT = 50

PADDLE_WIDTH = 140
PADDLE_HEIGHT = 24
PADDLE_MIN_WIDTH = 80
PADDLE_MAX_WIDTH = 220
PADDLE_SPEED = 520.0
PADDLE_LABEL = "ЗАЧЕТКА"

BALL_BASE_SPEED = 360.0

BG_COLOR = (20, 26, 40)
HUD_COLOR = (14, 18, 30)
TEXT_COLOR = (240, 244, 250)
GOLD_COLOR = (245, 196, 81)

PADDLE_COLOR = (128, 28, 44)