import pygame
import random

pygame.init()

# Window settings
WIDTH, HEIGHT = 400, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - Python")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 32)

# Colors
WHITE = (255, 255, 255)
BLUE = (50, 150, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

# Bird
bird_x = 50
bird_y = HEIGHT // 2
bird_radius = 15
gravity = 0.5
bird_velocity = 0

# Pipes
pipe_width = 60
pipe_gap = 150
pipe_speed = 3
pipes = []

score = 0
game_over = False

def create_pipe():
    height = random.randint(100, HEIGHT - 200)
    top = pygame.Rect(WIDTH, 0, pipe_width, height)
    bottom = pygame.Rect(WIDTH, height + pipe_gap, pipe_width, HEIGHT)
    return {"top": top, "bottom": bottom, "scored": False}

pipes.append(create_pipe())

running = True
while running:
    clock.tick(45)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not game_over:
                bird_velocity = -8
            if event.key == pygame.K_r and game_over:
                # Restart
                bird_y = HEIGHT // 2
                bird_velocity = 0
                pipes.clear()
                pipes.append(create_pipe())
                score = 0
                game_over = False

    if not game_over:
        # Bird physics
        bird_velocity += gravity
        bird_y += bird_velocity

        # Move pipes
        for pipe in pipes:
            pipe["top"].x -= pipe_speed
            pipe["bottom"].x -= pipe_speed

        # Add new pipes
        if pipes[-1]["top"].x < WIDTH - 200:
            pipes.append(create_pipe())

        # Remove off-screen pipes
        if pipes[0]["top"].x < -pipe_width:
            pipes.pop(0)

        # Collision
        bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius,
                                bird_radius * 2, bird_radius * 2)

        for pipe in pipes:
            if bird_rect.colliderect(pipe["top"]) or bird_rect.colliderect(pipe["bottom"]):
                game_over = True

        # Ground/ceiling
        if bird_y > HEIGHT or bird_y < 0:
            game_over = True

        # Score
        for pipe in pipes:
            if pipe["top"].x + pipe_width < bird_x and not pipe["scored"]:
                score += 1
                pipe["scored"] = True

    # Draw
    win.fill(BLUE)

    # Bird
    pygame.draw.circle(win, RED, (bird_x, int(bird_y)), bird_radius)

    # Pipes
    for pipe in pipes:
        pygame.draw.rect(win, GREEN, pipe["top"])
        pygame.draw.rect(win, GREEN, pipe["bottom"])

    # Score
    score_text = font.render(str(score), True, WHITE)
    win.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 20))

    if game_over:
        over_text = font.render("Game Over! Press R", True, WHITE)
        win.blit(over_text, (WIDTH // 2 - over_text.get_width() // 2, HEIGHT // 2))

    pygame.display.update()

pygame.quit()
