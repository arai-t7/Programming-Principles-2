
import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Window settings
WIDTH = 600
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 120, 0)
RED = (220, 0, 0)
GRAY = (100, 100, 100)
YELLOW = (255, 220, 0)

# Game settings
CELL_SIZE = 20
FPS = 10

# Calculate number of cells
COLS = WIDTH // CELL_SIZE
ROWS = HEIGHT // CELL_SIZE

# Game clock and fonts
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 65)

# Snake starting position
snake = [(10, 10), (9, 10), (8, 10)]

# Initial direction
direction = (1, 0)

# Score and level
score = 0
level = 1

# Game states
running = True
game_over = False

# Generate food in a free position
def generate_food():
    while True:
        food = (
            random.randint(0, COLS - 1),
            random.randint(0, ROWS - 1)
        )

        # Food must not appear inside the snake
        if food not in snake:
            return food

# Create first food
food = generate_food()

# Main game loop
while running:

    # Handle keyboard and window events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Change snake direction
        if event.type == pygame.KEYDOWN and not game_over:

            if event.key == pygame.K_UP and direction != (0, 1):
                direction = (0, -1)

            elif event.key == pygame.K_DOWN and direction != (0, -1):
                direction = (0, 1)

            elif event.key == pygame.K_LEFT and direction != (1, 0):
                direction = (-1, 0)

            elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                direction = (1, 0)

        # Restart game after Game Over
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_SPACE:

                snake = [(10, 10), (9, 10), (8, 10)]
                direction = (1, 0)
                score = 0
                level = 1
                FPS = 10
                food = generate_food()
                game_over = False

    # Game logic
    if not game_over:

        # Calculate new head position
        head_x = snake[0][0] + direction[0]
        head_y = snake[0][1] + direction[1]

        new_head = (head_x, head_y)

        # Check wall collision
        if (
            head_x < 0 or head_x >= COLS
            or head_y < 0 or head_y >= ROWS
        ):
            game_over = True

        else:

            # Check if snake eats food
            eating_food = new_head == food

            # The tail moves away if no food is eaten
            body_to_check = snake if eating_food else snake[:-1]

            # Check collision with snake body
            if new_head in body_to_check:
                game_over = True

            else:

                # Add new head
                snake.insert(0, new_head)

                # Increase score and length
                if eating_food:
                    score += 1
                    food = generate_food()

                    # Increase level every 3 foods
                    new_level = score // 3 + 1

                    if new_level > level:
                        level = new_level
                        FPS += 3

                else:
                    # Remove tail when food is not eaten
                    snake.pop()

    # Draw background
    screen.fill(BLACK)

    # Draw grid
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT), 1)

    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y), 1)

    # Draw snake
    for index, segment in enumerate(snake):

        x = segment[0] * CELL_SIZE
        y = segment[1] * CELL_SIZE

        # Different colors for head and body
        color = DARK_GREEN if index == 0 else GREEN

        pygame.draw.rect(
            screen,
            color,
            (x, y, CELL_SIZE, CELL_SIZE)
        )

    # Draw food
    food_x = food[0] * CELL_SIZE
    food_y = food[1] * CELL_SIZE

    pygame.draw.rect(
        screen,
        RED,
        (food_x, food_y, CELL_SIZE, CELL_SIZE)
    )

    # Display score and level
    score_text = font.render(f"Score: {score}", True, WHITE)
    level_text = font.render(f"Level: {level}", True, YELLOW)

    screen.blit(score_text, (10, 10))
    screen.blit(level_text, (480, 10))

    # Display Game Over screen
    if game_over:

        game_over_text = big_font.render(
            "GAME OVER", True, RED
        )

        restart_text = font.render(
            "Press SPACE to restart", True, WHITE
        )

        screen.blit(
            game_over_text,
            (150, 250)
        )

        screen.blit(
            restart_text,
            (180, 320)
        )

    # Update display
    pygame.display.update()

    # Control snake speed
    clock.tick(FPS)

# Close Pygame
pygame.quit()
sys.exit()
