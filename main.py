import pygame
import sys
import math

from object_loader import load_obj
from transforms import rotate_xz, translate, project
from renderer import build_projected, draw_wireframe, draw_faces

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Custom Coordinate System")

clock = pygame.time.Clock()
FPS = 120

GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
GREY = (128, 128, 128)
BG = (30, 30, 30)

vs, fs = load_obj("model.obj")

dz = 0
angle = 0

running = True
while running:
    dt = clock.tick(FPS) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    angle += 2 * math.pi * 0.005

    screen.fill(BG)

    projected, world = build_projected(
        vs,
        angle,
        dz,
        rotate_xz,
        translate,
        project
    )

    fs_sorted = sorted(
        fs,
        key=lambda f: sum(world[i][2] for i in f) / len(f),
        reverse=True
    )

    draw_faces(screen, fs_sorted, projected, GREY)
    draw_wireframe(screen, fs_sorted, projected)

    pygame.display.flip()

pygame.quit()
sys.exit()