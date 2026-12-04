"""Основные настройки и константы игры «Teorver Breakout»."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RESULTS_FILE = BASE_DIR / "results" / "results.json"

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 660
FPS = 60
GAME_TITLE = "Teorver Breakout: Прорвись к зачету"

INITIAL_LIVES = 3
HUD_HEIGHT = 50

BG_COLOR = (20, 26, 40)
HUD_COLOR = (14, 18, 30)
TEXT_COLOR = (240, 244, 250)
GOLD_COLOR = (245, 196, 81)