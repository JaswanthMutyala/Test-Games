import pygame
import random
import time
import os

pygame.init()

# Window size
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Python")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)
big_font = pygame.font.SysFont("arial", 36)

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 120, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)

# High score file
HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HIGHSCORE_FILE):
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read())
    return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

high_score = load_highscore()

def reset_game():
    global snake, direction, food, score, game_over
    snake = [(100, 100), (80, 100), (60, 100)]
    direction = (CELL_SIZE, 0)
    food = (random.randrange(0, WIDTH, CELL_SIZE),
            random.randrange(0, HEIGHT, CELL_SIZE))
    score = 0
    game_over = False

reset_game()

def draw():
    win.fill(BLACK)

    # Draw head
    pygame.draw.rect(win, DARK_GREEN, (*snake[0], CELL_SIZE, CELL_SIZE))

    # Draw body
    for part in snake[1:]:
        pygame.draw.rect(win, GREEN, (*part, CELL_SIZE, CELL_SIZE))

    # Draw food
    pygame.draw.rect(win, RED, (*food, CELL_SIZE, CELL_SIZE))

    # Draw score
    score_text = font.render(f"Score: {score}", True, WHITE)
    high_text = font.render(f"High: {high_score}", True, WHITE)
    win.blit(score_text, (10, 10))
    win.blit(high_text, (WIDTH - high_text.get_width() - 10, 10))

    if game_over:
        over_text = big_font.render("Game Over", True, WHITE)
        retry_text = font.render("Press R to Retry", True, WHITE)
        win.blit(over_text, (WIDTH//2 - over_text.get_width()//2, HEIGHT//2 - 40))
        win.blit(retry_text, (WIDTH//2 - retry_text.get_width()//2, HEIGHT//2 + 10))

    pygame.display.update()

running = True
while running:
    clock.tick(3)   # slow speed

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if not game_over:
                if event.key == pygame.K_UP and direction != (0, CELL_SIZE):
                    direction = (0, -CELL_SIZE)
                elif event.key == pygame.K_DOWN and direction != (0, -CELL_SIZE):
                    direction = (0, CELL_SIZE)
                elif event.key == pygame.K_LEFT and direction != (CELL_SIZE, 0):
                    direction = (-CELL_SIZE, 0)
                elif event.key == pygame.K_RIGHT and direction != (-CELL_SIZE, 0):
                    direction = (CELL_SIZE, 0)
            else:
                if event.key == pygame.K_r:
                    reset_game()

    if not game_over:
        # Move snake
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])

        # Check collisions
        if (new_head in snake or
            new_head[0] < 0 or new_head[0] >= WIDTH or
            new_head[1] < 0 or new_head[1] >= HEIGHT):
            game_over = True
            if score > high_score:
                high_score = score
                save_highscore(high_score)

        if not game_over:
            snake.insert(0, new_head)

            # Eat food
            if new_head == food:
                score += 1
                food = (random.randrange(0, WIDTH, CELL_SIZE),
                        random.randrange(0, HEIGHT, CELL_SIZE))
            else:
                snake.pop()

    draw()

pygame.quit()
