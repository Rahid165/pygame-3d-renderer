import pygame
import sys
import math

pygame.init()

width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Custom Coordinate System")

GREEN = (0, 255, 0)

camera_z = -2

# Convert (-1 to 1) coords → screen pixels
def to_screen(x, y):
    screen_x = int((x + 1) / 2 * width)
    screen_y = int((1 - y) / 2 * height)
    return screen_x, screen_y

def point(x, y):
    px, py = to_screen(x, y)
    pygame.draw.rect(screen, GREEN, (px, py, 6, 6))

def project(x, y, z):
    z = z - camera_z

    if z <= 0:
        return None

    x = x/z
    y = y/z

    return x, y

def translate(v, _dz):
    return v[0], v[1], v[2] + _dz
        

def rotate_xz(x, y, z, angle):
    c = math.cos(angle)
    s = math.sin(angle)

    return x*c - z*s, y, x*s + z*c

def line(p1, p2):
    pygame.draw.line(screen, GREEN, p1, p2, 1)

def load_obj(filename):
    vs = []
    fs = []

    with open(filename, "r") as f:
        for line in f:
            parts = line.strip().split()

            if not parts:
                continue

            if parts[0] == "v":
                x, y, z = map(float, parts[1:])
                vs.append((x, y, z))

            elif parts[0] == "f":
                face = [int(p.split('/')[0]) - 1 for p in parts[1:]]
                fs.append(face)

    return vs, fs

clock = pygame.time.Clock()

vs, fs = load_obj("model.obj")

FPS = 120
dz = 0
angle = 0

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    dt = clock.tick(FPS)/1000
    #dz += 1*dt
    angle += 2*math.pi*dt
    projected = []

    screen.fill((30, 30, 30))

    for v in vs:
        point(*project(*translate(rotate_xz(*v, angle), dz)))

    for v in vs:
        x, y, z = rotate_xz(*v, angle)
        x, y, z = translate((x, y, z), dz)

        p = project(x, y, z)

        if p is None:
            projected.append(None)
        else:
            projected.append(to_screen(*p))

    for f in fs:
        for i in range(len(f)):
            a = projected[f[i]]
            b = projected[f[(i+1)%len(f)]]
            
            if a and b:
                line(a, b)

    pygame.display.flip()

pygame.quit()
sys.exit()