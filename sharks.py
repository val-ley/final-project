
import pygame
import ui
import random

fin_shark_png_raw = pygame.image.load("images/fin_shark.PNG").convert_alpha()
fin_shark_png = pygame.transform.smoothscale(fin_shark_png_raw, (160, 160))

fin_shark = fin_shark_png.get_rect(topleft=(0, 0))

target_x = random.randint(0, ui.screen.get_width() - fin_shark.width)
target_y = random.randint(0, ui.screen.get_height() - fin_shark.height)

shark_x = float(fin_shark.x)
shark_y = float(fin_shark.y)

#Dragging the shark
dragging = False
drag_offset_x = 0
drag_offset_y = 0

def move_shark():

    global dragging
    if dragging:
        return
    
    global target_x, target_y, shark_x, shark_y

    dx = target_x - shark_x
    dy = target_y - shark_y

    shark_x += dx * 0.01
    shark_y += dy * 0.01

    fin_shark.topleft = (round(shark_x), round(shark_y))

    # Pick a new destination when close enough
    if abs(dx) < 2 and abs(dy) < 2:
        shark_x = float(target_x)
        shark_y = float(target_y)

        target_x = random.randint(0, ui.screen.get_width() - fin_shark.width)
        target_y = random.randint(0, ui.screen.get_height() - fin_shark.height)

def draw_shark():
    ui.screen.blit(fin_shark_png, fin_shark)

def start_drag(mouse_pos):
    global dragging, drag_offset_x, drag_offset_y

    if fin_shark.collidepoint(mouse_pos):
        dragging = True

        drag_offset_x = fin_shark.x - mouse_pos[0]
        drag_offset_y = fin_shark.y - mouse_pos[1]

def drag_shark(mouse_pos):
    global shark_x, shark_y, target_x, target_y

    if dragging:
        shark_x = mouse_pos[0] + drag_offset_x
        shark_y = mouse_pos[1] + drag_offset_y

        shark_x = max(0, min(shark_x, ui.screen.get_width() - fin_shark.width))
        shark_y = max(0, min(shark_y, ui.screen.get_height() - fin_shark.height))

        fin_shark.topleft = (round(shark_x), round(shark_y))

        # Set next swimming destination
        target_x = int(shark_x)
        target_y = int(shark_y)

def stop_drag():
    global dragging
    dragging = False