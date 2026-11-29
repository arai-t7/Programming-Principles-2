
import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Window settings
WIDTH = 600
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (100, 100, 100)
GREEN = (34, 139, 34)
YELLOW = (255, 220, 0)
RED = (220, 0, 0)
BLUE = (30, 30, 220)
GOLD = (255, 200, 0)

# Game clock
clock = pygame.time.Clock()

# Road settings
ROAD_WIDTH = 400
ROAD_X = (WIDTH - ROAD_WIDTH) // 2

# Player car settings
car_width = 50
car_height = 90
car_x = WIDTH // 2 - car_width // 2
car_y = HEIGHT - 130
car_speed = 5

# Enemy car settings
enemy_width = 50
enemy_height = 90
enemy_x = random.randint(
    ROAD_X + 10,
    ROAD_X + ROAD_WIDTH - enemy_width - 10
)
enemy_y = -100
enemy_speed = 5

# Coin settings
coin_radius = 15
coin_x = random.randint(ROAD_X + 20, ROAD_X + ROAD_WIDTH - 20)
coin_y = -200
coin_speed = 5
coins_collected = 0

# Font settings
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 65)

# Game states
running = True
game_over = False

# Main game loop
while running:

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Display Game Over screen
    if game_over:
        screen.fill(BLACK)

        game_over_text = big_font.render("GAME OVER", True, RED)
        score_text = font.render(
            f"Coins collected: {coins_collected}", True, WHITE
        )
        exit_text = font.render("Close window to exit", True, WHITE)

        screen.blit(game_over_text, (145, 250))
        screen.blit(score_text, (170, 330))
        screen.blit(exit_text, (170, 390))

        pygame.display.update()
        clock.tick(60)
        continue

    # Draw background
    screen.fill(GREEN)

    # Draw road
    pygame.draw.rect(
        screen, GRAY,
        (ROAD_X, 0, ROAD_WIDTH, HEIGHT)
    )

    # Draw road borders
    pygame.draw.line(
        screen, WHITE,
        (ROAD_X, 0), (ROAD_X, HEIGHT), 5
    )

    pygame.draw.line(
        screen, WHITE,
        (ROAD_X + ROAD_WIDTH, 0),
        (ROAD_X + ROAD_WIDTH, HEIGHT), 5
    )

    # Draw road markings
    for y in range(0, HEIGHT, 100):
        pygame.draw.rect(
            screen, YELLOW,
            (WIDTH // 2 - 5, y, 10, 50)
        )

    # Player movement
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and car_x > ROAD_X:
        car_x -= car_speed

    if keys[pygame.K_RIGHT] and car_x < ROAD_X + ROAD_WIDTH - car_width:
        car_x += car_speed

    # Move enemy car down
    enemy_y += enemy_speed

    # Generate a new enemy when it leaves the screen
    if enemy_y > HEIGHT:
        enemy_y = -100
        enemy_x = random.randint(
            ROAD_X + 10,
            ROAD_X + ROAD_WIDTH - enemy_width - 10
        )

    # Move coin down
    coin_y += coin_speed

    # Generate a new coin when the previous one leaves the screen
    if coin_y > HEIGHT:
        coin_y = -100
        coin_x = random.randint(
            ROAD_X + 20,
            ROAD_X + ROAD_WIDTH - 20
        )

    # Create rectangles for collision detection
    player_rect = pygame.Rect(
        car_x, car_y, car_width, car_height
    )

    enemy_rect = pygame.Rect(
        enemy_x, enemy_y, enemy_width, enemy_height
    )

    coin_rect = pygame.Rect(
        coin_x - coin_radius,
        coin_y - coin_radius,
        coin_radius * 2,
        coin_radius * 2
    )

    # Check collision with enemy car
    if player_rect.colliderect(enemy_rect):
        game_over = True

    # Check collision with coin
    if player_rect.colliderect(coin_rect):
        coins_collected += 1

        # Move coin to a random position
        coin_y = -100
        coin_x = random.randint(
            ROAD_X + 20,
            ROAD_X + ROAD_WIDTH - 20
        )

    # Draw player car
    pygame.draw.rect(
        screen, RED,
        player_rect,
        border_radius=8
    )

    # Draw enemy car
    pygame.draw.rect(
        screen, BLUE,
        enemy_rect,
        border_radius=8
    )

    # Draw coin
    pygame.draw.circle(
        screen, GOLD,
        (coin_x, coin_y),
        coin_radius
    )

    pygame.draw.circle(
        screen, YELLOW,
        (coin_x, coin_y),
        coin_radius - 5
    )

    # Display coin counter in the top right corner
    coin_text = font.render(
        f"Coins: {coins_collected}",
        True,
        WHITE
    )

    screen.blit(
        coin_text,
        (WIDTH - 150, 20)
    )

    # Update display
    pygame.display.update()

    # Set game speed to 60 FPS
    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()
