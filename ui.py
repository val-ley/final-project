
import pygame

pygame.init()

# Screen setup
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ocean Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)

# Background and images
bg_raw = pygame.image.load("images/ocean-bg.jpg").convert()
bg = pygame.transform.smoothscale(bg_raw, (WIDTH, HEIGHT))

shark_btn_png_raw = pygame.image.load("images/shark-btn.PNG").convert_alpha()
shark_btn_png = pygame.transform.smoothscale(shark_btn_png_raw, (100,100))

customize_btn_png_raw = pygame.image.load("images/customize.PNG").convert_alpha()
customize_btn_png = pygame.transform.smoothscale(customize_btn_png_raw, (80,80))

book_btn_png_raw = pygame.image.load("images/notebook.PNG").convert_alpha()
book_btn_png = pygame.transform.smoothscale(book_btn_png_raw, (80,80))

upgrade_btn_png_raw = pygame.image.load("images/upgrade.PNG").convert_alpha()
upgrade_btn_png = pygame.transform.smoothscale(upgrade_btn_png_raw, (80,80))

# Button rectangles
crate_btn = pygame.Rect(24, 24, 72, 72)
pill_rect = pygame.Rect(112, 28, 190, 64)

shark_btn = shark_btn_png.get_rect(topleft=(0, HEIGHT - 100))
upgrade_btn = upgrade_btn_png.get_rect(topleft=(108, HEIGHT - 96))

diamond_btn = pygame.Rect(WIDTH - 160, 24, 130, 72)
fish_btn = pygame.Rect(WIDTH - 380, 24, 200, 72)

rectangle = pygame.Rect(140, 110, 1000, 500)

customize_btn = customize_btn_png.get_rect(topleft=(WIDTH - 178, HEIGHT - 96))
book_btn = book_btn_png.get_rect(topleft=(WIDTH - 96, HEIGHT - 96))

#ui variables
shark_screen = False
customize_screen = False
upgrade_screen = False
book_screen = False
window_on_screen = False

# Draw a standard button
def draw_button(rect, radius=12):
    pygame.draw.rect(screen, (255, 255, 255), rect, border_radius=radius)
    pygame.draw.rect(screen, (24, 96, 176), rect, width=4, border_radius=radius)


# Draw the entire UI
def draw_ui(coins, coins_per_sec, gems, shark_clicked=False, book_clicked=False, upgrade_clicked=False, customize_clicked=False):

    global shark_screen
    global customize_screen
    global upgrade_screen
    global book_screen
    global window_on_screen
     
    if shark_screen or customize_screen or upgrade_screen or book_screen:
        window_on_screen = True
    else:
        window_on_screen = False

    # Background
    screen.blit(bg, (0, 0))
    screen.blit(shark_btn_png,(0, HEIGHT - 100))
    screen.blit(upgrade_btn_png,(108, HEIGHT - 96))
    screen.blit(book_btn_png, (WIDTH - 96, HEIGHT - 96))
    screen.blit(customize_btn_png, (WIDTH - 178, HEIGHT - 96))

    if shark_clicked:
        darkened = shark_btn_png.copy()
        darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
        screen.blit(darkened, (0, HEIGHT - 100))
        shark_screen = True
    else:
        screen.blit(shark_btn_png, (0, HEIGHT - 100))

    if upgrade_clicked:
        darkened = upgrade_btn_png.copy()
        darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
        screen.blit(darkened, (108, HEIGHT - 96))
        upgrade_screen = True
    else:
        screen.blit(upgrade_btn_png, (108, HEIGHT - 96))

    if book_clicked:
        darkened = book_btn_png.copy()
        darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
        screen.blit(darkened, (WIDTH - 96, HEIGHT - 96))
        book_screen = True
    else:
        screen.blit(book_btn_png, (WIDTH - 96, HEIGHT - 96))

    if customize_clicked:
        darkened = customize_btn_png.copy()
        darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
        screen.blit(darkened, (WIDTH - 178, HEIGHT - 96))
        customize_screen = True
    else:
        screen.blit(customize_btn_png, (WIDTH - 178, HEIGHT - 96))

    # Top-left info
    draw_button(crate_btn)

    pygame.draw.rect(screen, (255, 255, 255), pill_rect, border_radius=32)
    pygame.draw.rect(screen, (24, 96, 176), pill_rect, width=4, border_radius=32)

    label = font.render(f"{int(coins_per_sec)} coins/sec", True, (20, 20, 20))
    screen.blit(label, label.get_rect(center=pill_rect.center))

    # Bottom-left buttons

    # Top-right info
    draw_button(diamond_btn)

    label1 = font.render(str(int(gems)), True, (20, 20, 20))
    screen.blit(label1, label1.get_rect(center=diamond_btn.center))

    draw_button(fish_btn)

    label2 = font.render(str(int(coins)), True, (20, 20, 20))
    screen.blit(label2, label2.get_rect(center=fish_btn.center))

    # Shark Screen
    if shark_screen:
        pygame.draw.rect(screen, (255, 255, 255), rectangle, border_radius=10)
    if customize_screen:
        pygame.draw.rect(screen, (255, 255, 255), rectangle, border_radius=10)
    if upgrade_screen:
        pygame.draw.rect(screen, (255, 255, 255), rectangle, border_radius=10)
    if book_screen:
        pygame.draw.rect(screen, (255, 255, 255), rectangle, border_radius=10)


    pygame.display.flip()
