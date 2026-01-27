import pygame
import sys

pygame.init()

# Window
WIDTH, HEIGHT = 300, 350
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 48)
small_font = pygame.font.SysFont("arial", 24)

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
RED = (200, 0, 0)
BLUE = (0, 0, 200)

# Board
board = [["" for _ in range(3)] for _ in range(3)]
current_player = "X"
game_over = False
winner = None

def draw_grid():
    win.fill(WHITE)

    # Lines
    pygame.draw.line(win, BLACK, (100, 0), (100, 300), 3)
    pygame.draw.line(win, BLACK, (200, 0), (200, 300), 3)
    pygame.draw.line(win, BLACK, (0, 100), (300, 100), 3)
    pygame.draw.line(win, BLACK, (0, 200), (300, 200), 3)

    # Draw marks (CENTERED)
    for r in range(3):
        for c in range(3):
            if board[r][c] == "X":
                text = font.render("X", True, RED)
                rect = text.get_rect(center=(c*100 + 50, r*100 + 50))
                win.blit(text, rect)

            elif board[r][c] == "O":
                text = font.render("O", True, BLUE)
                rect = text.get_rect(center=(c*100 + 50, r*100 + 50))
                win.blit(text, rect)

    # Status
    if game_over:
        if winner:
            status = f"{winner} Wins! Press R"
        else:
            status = "Draw! Press R"
    else:
        status = f"Turn: {current_player}"

    status_text = small_font.render(status, True, BLACK)
    win.blit(status_text, (WIDTH//2 - status_text.get_width()//2, 310))

    pygame.display.update()

def check_winner():
    global winner, game_over

    lines = []

    for i in range(3):
        lines.append(board[i])
        lines.append([board[0][i], board[1][i], board[2][i]])

    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for line in lines:
        if line[0] and line.count(line[0]) == 3:
            winner = line[0]
            game_over = True
            return

    if all(board[r][c] for r in range(3) for c in range(3)):
        game_over = True
        winner = None

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            x, y = pygame.mouse.get_pos()
            row = y // 100
            col = x // 100

            if row < 3 and col < 3 and board[row][col] == "":
                board[row][col] = current_player
                check_winner()
                if not game_over:
                    current_player = "O" if current_player == "X" else "X"

        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_r:
                board = [["" for _ in range(3)] for _ in range(3)]
                current_player = "X"
                game_over = False
                winner = None

    draw_grid()

pygame.quit()
