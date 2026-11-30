
import pygame
import sys

from tools import (
    draw_rectangle,
    draw_circle,
    draw_square,
    draw_right_triangle,
    draw_equilateral_triangle,
    draw_rhombus
)

# Initialize Pygame
pygame.init()

# Window settings
WIDTH = 1000
HEIGHT = 700
TOOLBAR_HEIGHT = 150

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("My Paint Application")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 180, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 220, 0)
ORANGE = (255, 140, 0)
PURPLE = (150, 0, 200)
PINK = (255, 105, 180)
GRAY = (200, 200, 200)

# Available colors
colors = [
    BLACK, RED, GREEN, BLUE,
    YELLOW, ORANGE, PURPLE, PINK
]

# Selected color and tool
selected_color = BLACK
selected_tool = "Pencil"

# Canvas settings
canvas = pygame.Surface((WIDTH, HEIGHT - TOOLBAR_HEIGHT))
canvas.fill(WHITE)

# Drawing settings
brush_size = 5
drawing = False
start_pos = None
preview_pos = None

# Fonts
font = pygame.font.SysFont(None, 22)
title_font = pygame.font.SysFont(None, 32)

clock = pygame.time.Clock()

# Available tools
tools = [
    "Pencil",
    "Rectangle",
    "Circle",
    "Square",
    "Right Triangle",
    "Equilateral Triangle",
    "Rhombus",
    "Eraser"
]

# Draw selected shape
def draw_selected_shape(surface, tool, color, start, end):
    if tool == "Rectangle":
        draw_rectangle(surface, color, start, end, brush_size)

    elif tool == "Circle":
        draw_circle(surface, color, start, end, brush_size)

    elif tool == "Square":
        draw_square(surface, color, start, end, brush_size)

    elif tool == "Right Triangle":
        draw_right_triangle(surface, color, start, end, brush_size)

    elif tool == "Equilateral Triangle":
        draw_equilateral_triangle(surface, color, start, end, brush_size)

    elif tool == "Rhombus":
        draw_rhombus(surface, color, start, end, brush_size)


# Main game loop
running = True

while running:

    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Mouse button pressed
        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                # Check toolbar area
                if mouse_pos[1] < TOOLBAR_HEIGHT:

                    # Select drawing tool
                    for i, tool in enumerate(tools):

                        row = i // 4
                        col = i % 4

                        button_rect = pygame.Rect(
                            10 + col * 150,
                            10 + row * 40,
                            140,
                            30
                        )

                        if button_rect.collidepoint(mouse_pos):
                            selected_tool = tool

                    # Select color
                    for i, color in enumerate(colors):

                        color_rect = pygame.Rect(
                            10 + i * 55,
                            105,
                            35,
                            30
                        )

                        if color_rect.collidepoint(mouse_pos):
                            selected_color = color

                else:

                    # Start drawing
                    drawing = True

                    start_pos = (
                        mouse_pos[0],
                        mouse_pos[1] - TOOLBAR_HEIGHT
                    )

                    preview_pos = start_pos

        # Mouse button released
        if event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1 and drawing:

                end_pos = (
                    mouse_pos[0],
                    max(0, min(
                        mouse_pos[1] - TOOLBAR_HEIGHT,
                        HEIGHT - TOOLBAR_HEIGHT - 1
                    ))
                )

                # Draw selected tool
                if selected_tool == "Pencil":

                    pygame.draw.line(
                        canvas,
                        selected_color,
                        start_pos,
                        end_pos,
                        brush_size
                    )

                elif selected_tool == "Eraser":

                    pygame.draw.line(
                        canvas,
                        WHITE,
                        start_pos,
                        end_pos,
                        25
                    )

                else:
                    draw_selected_shape(
                        canvas,
                        selected_tool,
                        selected_color,
                        start_pos,
                        end_pos
                    )

                drawing = False

        # Keyboard shortcuts
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_1:
                brush_size = 3

            elif event.key == pygame.K_2:
                brush_size = 5

            elif event.key == pygame.K_3:
                brush_size = 10

            # Clear canvas
            elif event.key == pygame.K_c:
                canvas.fill(WHITE)

    # Draw toolbar
    screen.fill(GRAY, (0, 0, WIDTH, TOOLBAR_HEIGHT))

    # Application title
    title = title_font.render("MY PAINT", True, BLACK)
    screen.blit(title, (820, 15))

    # Draw tool buttons
    for i, tool in enumerate(tools):

        row = i // 4
        col = i % 4

        button_rect = pygame.Rect(
            10 + col * 150,
            10 + row * 40,
            140,
            30
        )

        button_color = YELLOW if selected_tool == tool else WHITE

        pygame.draw.rect(
            screen,
            button_color,
            button_rect,
            border_radius=5
        )

        tool_text = font.render(tool, True, BLACK)

        screen.blit(
            tool_text,
            (button_rect.x + 5, button_rect.y + 8)
        )

    # Draw color palette
    for i, color in enumerate(colors):

        color_rect = pygame.Rect(
            10 + i * 55,
            105,
            35,
            30
        )

        pygame.draw.rect(screen, color, color_rect)

        if selected_color == color:
            pygame.draw.rect(
                screen,
                BLACK,
                color_rect,
                3
            )

    # Display brush size
    size_text = font.render(
        f"Brush size: {brush_size} (Press 1, 2, 3)",
        True,
        BLACK
    )

    screen.blit(size_text, (500, 110))

    # Draw canvas
    screen.blit(canvas, (0, TOOLBAR_HEIGHT))

    # Preview selected shape
    if drawing and selected_tool not in ["Pencil", "Eraser"]:

        current_pos = pygame.mouse.get_pos()

        preview_pos = (
            current_pos[0],
            max(0, min(
                current_pos[1] - TOOLBAR_HEIGHT,
                HEIGHT - TOOLBAR_HEIGHT - 1
            ))
        )

        preview_canvas = canvas.copy()

        draw_selected_shape(
            preview_canvas,
            selected_tool,
            selected_color,
            start_pos,
            preview_pos
        )

        screen.blit(
            preview_canvas,
            (0, TOOLBAR_HEIGHT)
        )

    # Update display
    pygame.display.update()

    clock.tick(60)

# Quit Pygame
pygame.quit()
sys.exit()
