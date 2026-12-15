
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

#Old book
book_ui_png_raw = pygame.image.load("images/book-ui.PNG").convert_alpha()
book_ui_png = pygame.transform.smoothscale(book_ui_png_raw, (960, 611))
book_rect = book_ui_png.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#Upgrades + Buy sharks
shipping_upgrade_png_raw = pygame.image.load("images/shipping_upgrade.PNG").convert_alpha()
shipping_upgrade_png = pygame.transform.smoothscale(shipping_upgrade_png_raw, (960, 611))
shipping_upgrade = shipping_upgrade_png.get_rect(center=(WIDTH // 2, HEIGHT // 2))

normal_shark_buy_png_raw = pygame.image.load("images/normal_shark_buy.PNG").convert_alpha()
normal_shark_buy_png = pygame.transform.smoothscale(normal_shark_buy_png_raw, (960, 611))
normal_shark_buy = normal_shark_buy_png.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#fin_shark_buy_png_raw = pygame.image.load("images/fin_shark_buy.PNG").convert_alpha()
#fin_shark_buy_png = pygame.transform.smoothscale(fin_shark_buy_png_raw, (960, 611))
#fin_shark_buy = fin_shark_buy_png.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#eye_shark_buy_png_raw = pygame.image.load("images/eye_shark_buy.PNG").convert_alpha()
#eye_shark_buy_png = pygame.transform.smoothscale(eye_shark_buy_png_raw, (960, 611))
#eye_shark_buy = eye_shark_buy_png.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#leg_shark_buy_png_raw = pygame.image.load("images/leg_shark_buy.PNG").convert_alpha()
#leg_shark_buy_png = pygame.transform.smoothscale(leg_shark_buy_png_raw, (960, 611))
#leg_shark_buy = leg_shark_buy_png.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#imp_shark_buy_png_raw = pygame.image.load("images/imp_shark_buy.PNG").convert_alpha()
#imp_shark_buy_png = pygame.transform.smoothscale(imp_shark_buy_png_raw, (960, 611))
#imp_shark_buy = imp_shark_buy_png.get_rect(center=(WIDTH // 2, HEIGHT // 2))

# exit button
exit_btn_png_raw = pygame.image.load("images/exit.PNG").convert_alpha()
exit_btn_png = pygame.transform.smoothscale(exit_btn_png_raw, (50, 50))
exit_btn_rect = exit_btn_png.get_rect(topleft=(930, 160))
exit_clicked = False

#button rectangles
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

# top buttons
def draw_button(rect, radius=12):
    pygame.draw.rect(screen, (255, 255, 255), rect, border_radius=radius)
    pygame.draw.rect(screen, (24, 96, 176), rect, width=4, border_radius=radius)

#draws the ui and all the upgrades/buy items
def draw_ui(coins, coins_per_sec, gems, shark_clicked=False, book_clicked=False, upgrade_clicked=False, customize_clicked=False, exit_clicked=False):

    global shark_screen
    global customize_screen
    global upgrade_screen
    global book_screen
    global window_on_screen
    
    #Background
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

    #top left info
    draw_button(crate_btn) #shipping box
    pygame.draw.rect(screen, (255, 255, 255), pill_rect, border_radius=32)        #
    pygame.draw.rect(screen, (24, 96, 176), pill_rect, width=4, border_radius=32) # coins/sec
    label = font.render(f"{int(coins_per_sec)} coins/sec", True, (20, 20, 20))    # monitor
    screen.blit(label, label.get_rect(center=pill_rect.center))                   #

    #top right info
    draw_button(diamond_btn)
    label1 = font.render(str(int(gems)), True, (20, 20, 20)) #number of gems
    screen.blit(label1, label1.get_rect(center=diamond_btn.center))
    draw_button(fish_btn)
    label2 = font.render(str(int(coins)), True, (20, 20, 20)) #number of coins
    screen.blit(label2, label2.get_rect(center=fish_btn.center))

    #all book screen
    if shark_screen or customize_screen or upgrade_screen or book_screen:
        screen.blit(book_ui_png, book_rect)
        window_on_screen = True
        if window_on_screen:
            screen.blit(exit_btn_png, exit_btn_rect)
            if exit_clicked:
                    darkened = exit_btn_png.copy()
                    darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
                    screen.blit(darkened, (930, 160))
                    shark_screen = False 
                    customize_screen = False 
                    upgrade_screen = False
                    book_screen = False
                    window_on_screen = False

    pygame.display.flip()