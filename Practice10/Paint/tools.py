
import pygame

# Draw a rectangle between two mouse positions
def draw_rectangle(surface, color, start_pos, end_pos, width=3):
    rect = pygame.Rect(start_pos, end_pos)
    rect.normalize()

    pygame.draw.rect(
        surface,
        color,
        rect,
        width
    )


# Draw a circle using the start and end positions
def draw_circle(surface, color, start_pos, end_pos, width=3):
    center_x = (start_pos[0] + end_pos[0]) // 2
    center_y = (start_pos[1] + end_pos[1]) // 2

    radius_x = abs(end_pos[0] - start_pos[0]) // 2
    radius_y = abs(end_pos[1] - start_pos[1]) // 2

    radius = max(radius_x, radius_y)

    pygame.draw.circle(
        surface,
        color,
        (center_x, center_y),
        radius,
        width
    )
