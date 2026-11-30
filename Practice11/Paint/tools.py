
import pygame
import math


# Draw a rectangle
def draw_rectangle(surface, color, start_pos, end_pos, width=3):
    rect = pygame.Rect(start_pos, end_pos)
    rect.normalize()
    pygame.draw.rect(surface, color, rect, width)


# Draw a circle
def draw_circle(surface, color, start_pos, end_pos, width=3):
    center_x = (start_pos[0] + end_pos[0]) // 2
    center_y = (start_pos[1] + end_pos[1]) // 2

    radius_x = abs(end_pos[0] - start_pos[0]) // 2
    radius_y = abs(end_pos[1] - start_pos[1]) // 2

    radius = max(radius_x, radius_y)

    pygame.draw.circle(
        surface, color, (center_x, center_y), radius, width
    )


# Draw a square
def draw_square(surface, color, start_pos, end_pos, width=3):
    side = max(
        abs(end_pos[0] - start_pos[0]),
        abs(end_pos[1] - start_pos[1])
    )

    left = min(start_pos[0], end_pos[0])
    top = min(start_pos[1], end_pos[1])

    rect = pygame.Rect(left, top, side, side)
    pygame.draw.rect(surface, color, rect, width)


# Draw a right triangle
def draw_right_triangle(surface, color, start_pos, end_pos, width=3):
    points = [
        start_pos,
        (start_pos[0], end_pos[1]),
        end_pos
    ]

    pygame.draw.polygon(surface, color, points, width)


# Draw an equilateral triangle
def draw_equilateral_triangle(surface, color, start_pos, end_pos, width=3):
    center_x = (start_pos[0] + end_pos[0]) // 2
    top_y = min(start_pos[1], end_pos[1])
    bottom_y = max(start_pos[1], end_pos[1])

    height = bottom_y - top_y
    half_width = height / math.sqrt(3)

    points = [
        (center_x, top_y),
        (center_x - half_width, bottom_y),
        (center_x + half_width, bottom_y)
    ]

    pygame.draw.polygon(surface, color, points, width)


# Draw a rhombus
def draw_rhombus(surface, color, start_pos, end_pos, width=3):
    center_x = (start_pos[0] + end_pos[0]) // 2
    center_y = (start_pos[1] + end_pos[1]) // 2

    points = [
        (center_x, start_pos[1]),
        (end_pos[0], center_y),
        (center_x, end_pos[1]),
        (start_pos[0], center_y)
    ]

    pygame.draw.polygon(surface, color, points, width)
