import pygame
from utils import get_random_color

class Ball:
    """Класс, представляющий шар, движущийся внутри круга."""

    def __init__(self, center, radius, color, outer_radius, speed=(5, 7)):
        self.center = pygame.Vector2(center)
        self.position = pygame.Vector2(center[0], center[1] - 200)
        self.radius = radius
        self.color = color
        self.outer_radius = outer_radius
        self.velocity = pygame.Vector2(speed)

    def move(self):
        """Перемещает шар и отражает его от границы при необходимости."""
        self.position += self.velocity
        offset = self.position - self.center
        distance = offset.length()

        # Проверка столкновения с границей
        if distance + self.radius >= self.outer_radius:
            self._bounce(offset, distance)
            self.radius += 5  # Пример динамического изменения размера (можно убрать)
            self.color = get_random_color()

    def _bounce(self, offset, distance):
        """Обрабатывает отражение от стенки."""
        # Единичный вектор нормали
        normal = offset.normalize()

        # Отражение вектора скорости относительно нормали
        dot = self.velocity.dot(normal)
        self.velocity -= 2 * dot * normal

        # Коррекция позиции (чтобы шар не залипал)
        overlap = (distance + self.radius) - self.outer_radius
        self.position -= normal * overlap

    def draw(self, surface):
        """Отрисовывает шар."""
        pygame.draw.circle(surface, self.color, self.position, self.radius)



