import math

WIDTH = 800
HEIGHT = 600
CAMERA_Z = -2


def to_screen(x, y):
    screen_x = int((x + 1) / 2 * WIDTH)
    screen_y = int((1 - y) / 2 * HEIGHT)
    return screen_x, screen_y


def project(x, y, z):
    z = z - CAMERA_Z
    if z <= 0:
        return None
    return x / z, y / z


def translate(v, dz):
    return v[0], v[1], v[2] + dz


def rotate_xz(x, y, z, angle):
    c = math.cos(angle)
    s = math.sin(angle)
    return x * c - z * s, y, x * s + z * c