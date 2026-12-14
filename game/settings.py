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

BALL_RADIUS = 10
BALL_BASE_SPEED = 360.0
BALL_MIN_SPEED = 240.0
BALL_MAX_SPEED = 560.0

BRICK_WIDTH = 128
BRICK_HEIGHT = 36
BRICK_GAP = 8
BRICK_TOP = HUD_HEIGHT + 48

BASIC_TOPICS = ("P(A)", "Дисперсия", "М.О.", "События", "Бернулли")
ARMORED_TOPICS = ("Муавр-Лаплас", "ЦПТ", "Байес", "Чебышев")
ARMORED_DAMAGED_TEXT = "А теперь без конспекта!"

POWERUP_DROP_CHANCE_NORMAL = 0.25
POWERUP_DROP_CHANCE_HARD = 0.10
POWERUP_SPEED = 170.0
POWERUP_DURATION = 8.0
PHRASE_DURATION = 3.0

PROFESSOR_PHRASES = (
    "Это вы на первом курсе должны были знать!",
    "Неверно, идите готовьтесь!",
    "Формулу Байеса ночью разбуди - должны ответить!",
    "Встретимся на пересдаче в субботу",
    "Пока-пока",
)

BG_COLOR = (20, 26, 40)
HUD_COLOR = (14, 18, 30)
TEXT_COLOR = (240, 244, 250)
GOLD_COLOR = (245, 196, 81)

PADDLE_COLOR = (128, 28, 44)
BALL_COLOR = (250, 232, 148)
BASIC_COLOR = (58, 122, 196)

ARMORED_COLOR = (128, 72, 178) 
ARMORED_DAMAGED_COLOR = (214, 118, 44)

BONUS_GREEN = (46, 178, 96)
BONUS_CYAN = (56, 182, 236)
PENALTY_RED = (214, 58, 68)