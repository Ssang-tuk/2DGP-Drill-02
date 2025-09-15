from pico2d import *
from math import *

open_canvas()

grass = load_image('grass.png')
character = load_image('character.png')

x, y = 400, 90

cx, cy = 400, 300
r = 200
angle = -math.pi / 2
index = 0

while True:
    clear_canvas_now()
    grass.draw_now(400, 30)

    if index == 0:
        character.draw_now(x, y)
        delay(0.01)

        if x < 780 and y == 90:
            x += 2
        elif x == 780 and y < 550:
            y += 2
        elif y == 550 and x > 20:
            x -= 2
        elif x == 20 and y > 90:
            y -= 2
        if x == 400 and y == 90:
            index = 1
            angle = -math.pi / 2
    elif index == 1:

        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)

        character.draw_now(x, y)
        delay(0.02)
        angle -= 0.05

        if angle <= -math.pi / 2 - 2 * math.pi:
            angle = -math.pi / 2
            index = 0
            x, y = 400, 90
