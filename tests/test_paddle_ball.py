"""Тесты платформы («Зачетка») и мяча («Формула Байеса»)."""

import unittest
from game import settings
from game.ball import Ball
from game.paddle import Paddle


class TestPaddleAndBall(unittest.TestCase):
    """Проверяет движение зачетки, границы экрана и физику отскоков мяча."""
    
    def test_paddle_bounds_and_width(self) -> None:
        """Проверяет удержание платформы в границах экрана и изменение её ширины"""
        paddle = Paddle(screen_width=800, screen_height=600)
        paddle.move(-1.0, 5.0)
        self.assertEqual(paddle.rect.left, 0)
        paddle.move(1.0, 5.0)
        self.assertEqual(paddle.rect.right, 800)
        
        paddle.set_width_factor(1.5)
        self.assertGreater(paddle.rect.width, paddle.base_width)
        paddle.set_width_factor(0.1)
        self.assertEqual(paddle.rect.width, settings.PADDLE_MIN_WIDTH)
        
    def test_ball_walls_and_miss(self) -> None:
        """Проверяет отскок мяча от левой стены и фиксацию промаха снизу."""
        ball = Ball(x=12, y=100, speed=300, screen_width=800, screen_height=600, top_bound=50)
        ball.vx, ball.vy = -200.0, -100.0
        self.assertFalse(ball.update(0.1))
        self.assertGreater(ball.vx, 0)
        
        ball.x, ball.y = 400, 595
        ball.vx, ball.vy = 0.0, 300.0
        self.assertTrue(ball.update(0.1))
        
    def test_ball_paddle_bounce_angle(self) -> None:
        """Проверяет зависимость направления X-отскоков от точки попадания по зачетке."""
        paddle = Paddle(screen_width=800, screen_height=600)
        ball = Ball(x=paddle.rect.left + 10, y=paddle.rect.top - 5, speed=400)
        ball.vy = 300.0
        self.assertTrue(ball.bounce_off_paddle(paddle.rect))
        self.assertLess(ball.vx, 0)
        
        ball.x = float(paddle.rect.right - 10)
        ball.y = float(paddle.rect.top - 5)
        ball.vy = 300.0
        self.assertTrue(ball.bounce_off_paddle(paddle.rect))
        self.assertGreater(ball.vx, 0)
        

if __name__ == "__main__":
    unittest.main()