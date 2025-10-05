import pygame
from utils import get_random_color
from ball import Ball

class Game:
    """Основной игровой цикл."""

    def __init__(self, width, height, background = (255, 255, 255), limit = (0, 0, 0)):
        pygame.init()
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Bouncing Ball Inside Circle")
        self.clock = pygame.time.Clock()

        self.center = pygame.Vector2(width // 2, height // 2)
        self.outer_radius = width // 2 - 10
        self.ball = Ball(
            center=self.center,
            radius=20,
            color=get_random_color(),
            outer_radius=self.outer_radius
        )
        self.background = background
        self.limit = limit

        self.running = True

    def run(self, fps):
        """Запускает главный цикл игры."""
        while self.running:
            self._handle_events()
            self._update()
            self._draw()
            self.clock.tick(fps)

        pygame.quit()

    def _handle_events(self):
        """Обрабатывает события."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

    def _update(self):
        """Обновляет состояние объектов."""
        self.ball.move()

    def _draw(self):
        """Отрисовывает сцену."""
        self.screen.fill(self.background)
        pygame.draw.circle(self.screen, self.limit, self.center, self.outer_radius, 2)
        self.ball.draw(self.screen)
        pygame.display.flip()
