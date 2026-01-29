import pygame
import random

# Initialize pygame
pygame.init()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Screen size
WIDTH = 600
HEIGHT = 400
BLOCK = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

def draw_text(text, color, x, y):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def game_loop():
    x = WIDTH // 2
    y = HEIGHT // 2
    dx = 0
    dy = 0

    snake = []
    length = 1

    

    game_over = False

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx = -BLOCK
                    dy = 0
                elif event.key == pygame.K_RIGHT:
                    dx = BLOCK
                    dy = 0
                elif event.key == pygame.K_UP:
                    dy = -BLOCK
                    dx = 0
                elif event.key == pygame.K_DOWN:
                    dy = BLOCK
                    dx = 0

        x += dx
        y += dy

        # Wall collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_over = True

        screen.fill(BLACK)
       
        head = [x, y]
        snake.append(head)
        if len(snake) > length:
            del snake[0]

        # Self collision
        for segment in snake[:-1]:
            if segment == head:
                game_over = True

        for segment in snake:
            pygame.draw.rect(screen, GREEN, (segment[0], segment[1], BLOCK, BLOCK))

       
        draw_text(f"Score: {length - 1}", WHITE, 10, 10)

        pygame.display.update()
        clock.tick(10)

    pygame.quit()

game_loop()
