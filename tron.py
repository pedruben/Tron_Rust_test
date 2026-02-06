from __future__ import annotations

import sys

import pygame


SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60
BACKGROUND_COLOR = (10, 10, 10)
GRID_SIZE = 5
TRAIL_COLOR = (0, 200, 255)
PLAYER_COLOR = (120, 255, 255)


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Tron")
    clock = pygame.time.Clock()
    grid_columns = SCREEN_WIDTH // GRID_SIZE
    grid_rows = SCREEN_HEIGHT // GRID_SIZE
    player_x = grid_columns // 2
    player_y = grid_rows // 2
    trail_positions: set[tuple[int, int]] = set()

    running = True
    while running:
        move_x = 0
        move_y = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    move_x = -1
                elif event.key in (pygame.K_RIGHT, pygame.K_d):
                    move_x = 1
                elif event.key in (pygame.K_UP, pygame.K_w):
                    move_y = -1
                elif event.key in (pygame.K_DOWN, pygame.K_s):
                    move_y = 1

        if move_x or move_y:
            trail_positions.add((player_x, player_y))
            player_x = (player_x + move_x) % grid_columns
            player_y = (player_y + move_y) % grid_rows

        screen.fill(BACKGROUND_COLOR)
        for x, y in trail_positions:
            pygame.draw.rect(
                screen,
                TRAIL_COLOR,
                pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE),
            )
        pygame.draw.rect(
            screen,
            PLAYER_COLOR,
            pygame.Rect(player_x * GRID_SIZE, player_y * GRID_SIZE, GRID_SIZE, GRID_SIZE),
        )

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
