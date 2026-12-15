
import pygame
import ui
import random

shipping_raw = pygame.image.load("images/shipping_box.PNG").convert_alpha()
shipping_img = pygame.transform.smoothscale(shipping_raw, (160, 160))

normal_shark_png_raw = pygame.image.load("images/normal_shark.PNG").convert_alpha()
normal_shark_png = pygame.transform.smoothscale(normal_shark_png_raw, (140, 140))

fin_shark_png_raw = pygame.image.load("images/fin_shark.PNG").convert_alpha()
fin_shark_png = pygame.transform.smoothscale(fin_shark_png_raw, (160, 160))

eye_shark_png_raw = pygame.image.load("images/eye_shark.PNG").convert_alpha()
eye_shark_png = pygame.transform.smoothscale(eye_shark_png_raw, (160, 160))

imp_shark_png_raw = pygame.image.load("images/imp_shark.PNG").convert_alpha()
imp_shark_png = pygame.transform.smoothscale(imp_shark_png_raw, (160, 160))

leg_shark_png_raw = pygame.image.load("images/leg_shark.PNG").convert_alpha()
leg_shark_png = pygame.transform.smoothscale(leg_shark_png_raw, (160, 160))

sharks = []
shark_images = {
    "normal": normal_shark_png,
    "fin": fin_shark_png,
    "eye": eye_shark_png,
    "imp": imp_shark_png,
    "leg": leg_shark_png
}

#Dragging the shark
dragging = False
drag_offset_x = 0
drag_offset_y = 0

#merging sharks
shark_evolution = ["normal", "fin", "eye", "imp", "leg"]

#Shipping Box 
shipping_boxes = []

def create_shipping_box(x, y):
    rect = shipping_img.get_rect(topleft=(x, y))

    shipping_boxes.append({
        "image": shipping_img,
        "rect": rect,
        "x": float(x),
        "y": float(y)
    })

def create_shark(shark_type, x, y):

    image = shark_images[shark_type]
    rect = image.get_rect(topleft=(x, y))

    sharks.append({
        "type": shark_type,
        "image": image,
        "rect": rect,
        "x": float(x),
        "y": float(y),
        "target_x": random.randint(0, ui.WIDTH - 160),
        "target_y": random.randint(0, ui.HEIGHT - 160),
        "dragging": False,
        "offset_x": 0,
        "offset_y": 0
    })


# Spawn initial shipping boxes
create_shipping_box(300, 250)
create_shipping_box(500, 250)


def click_shipping(mouse_pos):

    for box in shipping_boxes[:]:

        if box["rect"].collidepoint(mouse_pos):

            x = box["x"]
            y = box["y"]

            shipping_boxes.remove(box)

            create_shark(shark_evolution[0], x, y)

            break

def move_shark():

    for shark in sharks:
        if shark["dragging"]:
            continue

        dx = shark["target_x"] - shark["x"]
        dy = shark["target_y"] - shark["y"]

        shark["x"] += dx * 0.01
        shark["y"] += dy * 0.01

        shark["rect"].topleft = (round(shark["x"]), round(shark["y"]))

        #pick a new destination when the shark is too close
        if abs(dx) < 2 and abs(dy) < 2:
            shark["x"] = float(shark["target_x"])
            shark["y"] = float(shark["target_y"])

            shark["target_x"] = random.randint(0, ui.screen.get_width() - shark["image"].get_width())
            shark["target_y"] = random.randint(0, ui.screen.get_height() - shark["image"].get_height())

def draw_shark():
    for shark in sharks:
        ui.screen.blit(shark["image"], shark["rect"])

def start_drag(mouse_pos):
    for shark in reversed(sharks):
        if shark["rect"].collidepoint(mouse_pos):
            shark["dragging"] = True
            shark["offset_x"] = shark["x"] - mouse_pos[0]
            shark["offset_y"] = shark["y"] - mouse_pos[1]
            break

def drag_shark(mouse_pos):
    for shark in sharks:    
        if shark["dragging"]:
            shark["x"] = mouse_pos[0] + shark["offset_x"]
            shark["y"] = mouse_pos[1] + shark["offset_y"]

            shark["x"] = max(0, min(shark["x"], ui.screen.get_width() - shark["image"].get_width()))
            shark["y"] = max(0, min(shark["y"], ui.screen.get_height() - shark["image"].get_height()))

            shark["rect"].topleft = (round(shark["x"]), round(shark["y"]))

            # Set next swimming destination
            shark["target_x"] = int(shark["x"])
            shark["target_y"] = int(shark["y"])

def stop_drag():
    for shark in sharks:
        shark["dragging"] = False


def check_collisions():
    sharks_to_remove = [] #new list 
    new_sharks = []#evolved shark list to add

    for i, shark1 in enumerate(sharks):
        for shark2 in sharks[i + 1:]:

            if shark1["type"] == shark2["type"]:
                if shark1["rect"].colliderect(shark2["rect"]):

                    current_index = shark_evolution.index(shark1["type"])

                    if current_index < len(shark_evolution) - 1:

                        next_shark_type = shark_evolution[current_index + 1]
                        new_x = (shark1["x"] + shark2["x"]) / 2
                        new_y = (shark1["y"] + shark2["y"]) / 2
                        new_image = shark_images[next_shark_type]
                        new_rect = new_image.get_rect(
                            topleft=(round(new_x), round(new_y))
                        )

                        new_shark = {
                            "type": next_shark_type,
                            "image": new_image,
                            "rect": new_rect,
                            "x": new_x,
                            "y": new_y,
                            "target_x": random.randint(0, ui.screen.get_width() - new_image.get_width()),
                            "target_y": random.randint(0, ui.screen.get_height() - new_image.get_height()),
                            "dragging": False,
                            "offset_x": 0,
                            "offset_y": 0
                        }

                        sharks_to_remove.extend([shark1, shark2])
                        new_sharks.append(new_shark)

                        break

    for shark in sharks_to_remove:
        if shark in sharks:
            sharks.remove(shark)

    sharks.extend(new_sharks)

                    
def draw_shipping():

    for box in shipping_boxes:
        ui.screen.blit(box["image"], box["rect"])
