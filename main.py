import pygame
import random
from game import Game

# === Константы ===
WIDTH, HEIGHT = 800, 800
FPS = 60

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

if __name__ == "__main__":
    game = Game(WIDTH, HEIGHT)
    game.run(FPS)
