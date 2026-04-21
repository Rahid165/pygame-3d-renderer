import pygame
from transforms import to_screen

GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def draw_point(screen, x, y):
    px, py = to_screen(x, y)
    pygame.draw.rect(screen, GREEN, (px, py, 6, 6))


def draw_line(screen, p1, p2):
    pygame.draw.line(screen, BLACK, p1, p2, 1)


def build_projected(vs, angle, dz, rotate_xz, translate, project):
    projected = []
    world = []

    for v in vs:
        x, y, z = rotate_xz(*v, angle)
        x, y, z = translate((x, y, z), dz)

        world.append((x, y, z))

        p = project(x, y, z)
        if p is None:
            projected.append(None)
        else:
            projected.append(to_screen(*p))

    return projected, world


def draw_wireframe(screen, fs, projected):
    for f in fs:
        for i in range(len(f)):
            a = projected[f[i]]
            b = projected[f[(i + 1) % len(f)]]

            if a is not None and b is not None:
                draw_line(screen, a, b)


def draw_faces(screen, fs, projected, color):
    for f in fs:
        poly = []
        valid = True

        for idx in f:
            p = projected[idx]
            if p is None:
                valid = False
                break
            poly.append(p)

        if valid and len(poly) >= 3:
            pygame.draw.polygon(screen, color, poly)