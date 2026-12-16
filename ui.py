
import pygame

pygame.init()

# Screen setup
WIDTH, HEIGHT = 1280, 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Shark Evolution")

first_book_position = (280, 190)
second_book_position = (280, 190 + 1080*0.18)
third_book_position = (300+ 1920*0.18, 190)
fourth_book_position = (300+ 1920*0.18, 190 + 1080*0.18)

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)
small_font = pygame.font.SysFont(None, 22)
smaller_font = pygame.font.SysFont(None, 16)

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

shipping_price = 50

#Shark Images 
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

blahaj_shark_png_raw = pygame.image.load("images/blahaj.png").convert_alpha()
blahaj_shark_png = pygame.transform.smoothscale(blahaj_shark_png_raw, (160, 160))

#Shipping Box Image 
shipping_raw = pygame.image.load("images/shipping_box.PNG").convert_alpha()
shipping_img = pygame.transform.smoothscale(shipping_raw, (160, 160))

spawn_interval = 9

#Old book
book_ui_png_raw = pygame.image.load("images/book-ui.PNG").convert_alpha()
book_ui_png = pygame.transform.smoothscale(book_ui_png_raw, (960, 611))
book_rect = book_ui_png.get_rect(center=(WIDTH // 2, HEIGHT // 2))

#Upgrades + Buy sharks
note_png_raw = pygame.image.load("images/note.PNG").convert_alpha()
note_png = pygame.transform.smoothscale(note_png_raw, (1920*0.18, 1080*0.18))
note = note_png.get_rect(topleft=(first_book_position))

# exit button
exit_btn_png_raw = pygame.image.load("images/exit.PNG").convert_alpha()
exit_btn_png = pygame.transform.smoothscale(exit_btn_png_raw, (50, 50))
exit_btn_rect = exit_btn_png.get_rect(topleft=(930, 160))
exit_clicked = False

#buy button
buy_btn_png_raw = pygame.image.load("images/buy_btn.PNG").convert_alpha()
buy_btn_png = pygame.transform.smoothscale(buy_btn_png_raw, (99, 54))
buy_btn_rect = pygame.Rect(460, 280, 99, 54)

average_shark = 50
fin_price = 100
eye_price = 250
imp_price = 500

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

#upgrade and shark purchases
def buy_shipping_upgrade(coins):
    global shipping_price, spawn_interval
    if coins >= shipping_price:
        coins -= shipping_price
        spawn_interval = max(1, spawn_interval - 1)
        shipping_price = int(shipping_price * 5)
    return coins

# top buttons
def draw_button(rect, radius=12):
    pygame.draw.rect(screen, (255, 255, 255), rect, border_radius=radius)
    pygame.draw.rect(screen, (24, 96, 176), rect, width=4, border_radius=radius)


#draws the ui and all the upgrades/buy items
def draw_ui(coins, coins_per_sec, gems, unlocked, shark_clicked=False, book_clicked=False, upgrade_clicked=False, customize_clicked=False, exit_clicked=False, buy_btn_clicked=False):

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
        upgrade_screen = False
        customize_screen = False
        book_screen = False
    else:
        screen.blit(shark_btn_png, (0, HEIGHT - 100))

    if upgrade_clicked:
        darkened = upgrade_btn_png.copy()
        darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
        screen.blit(darkened, (108, HEIGHT - 96))
        upgrade_screen = True
        customize_screen = False
        shark_screen = False
        book_screen = False
    else:
        screen.blit(upgrade_btn_png, (108, HEIGHT - 96))

    if book_clicked:
        darkened = book_btn_png.copy()
        darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
        screen.blit(darkened, (WIDTH - 96, HEIGHT - 96))
        book_screen = True
        upgrade_screen = False
        customize_screen = False
        shark_screen = False
    else:
        screen.blit(book_btn_png, (WIDTH - 96, HEIGHT - 96))

    if customize_clicked:
        darkened = customize_btn_png.copy()
        darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
        screen.blit(darkened, (WIDTH - 178, HEIGHT - 96))
        customize_screen = True
        upgrade_screen = False
        shark_screen = False
        book_screen = False
    else:
        screen.blit(customize_btn_png, (WIDTH - 178, HEIGHT - 96))
    if buy_btn_clicked:
            darkened = buy_btn_png.copy()
            darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(darkened, (460, 280))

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
    if upgrade_screen:
        screen.blit(note_png, note)
        screen.blit(pygame.transform.smoothscale(shipping_raw, (80, 80)), (340, 255))

        label = small_font.render("Faster Shipments", True, (20, 20, 20))
        screen.blit(label, (450, 240))
        label = smaller_font.render(f"Decreases shark ", True, (20, 20, 20)) 
        screen.blit(label, (450, 260))
        label = smaller_font.render(f"shipment from: {int(spawn_interval)}s to {int(spawn_interval-1)}s", True, (20, 20, 20))
        screen.blit(label, (450, 270))
        if coins < shipping_price:
            darkened = buy_btn_png.copy()
            darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(darkened, (460, 280))
        else:
            screen.blit(buy_btn_png, (460, 280))
        label = small_font.render(str(int(shipping_price)), True, (20, 20, 20))
        screen.blit(label, (500, 300))
    if shark_screen:
        screen.blit(note_png, note)
        screen.blit(pygame.transform.smoothscale(normal_shark_png_raw, (80, 80)), (340, 240))

        label = small_font.render("Average Shark", True, (20, 20, 20))
        screen.blit(label, (450, 240))

        if unlocked["fin"]:
            screen.blit(note_png, note_png.get_rect(topleft=second_book_position))
            screen.blit(pygame.transform.smoothscale(fin_shark_png_raw, (80, 80)), (340, 445))

            label = small_font.render("4 Fins", True, (20, 20, 20))
            screen.blit(label, (450, 445))

            if coins < fin_price:
                darkened = buy_btn_png.copy()
                darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
                screen.blit(darkened, (450, 480))
            else:
                screen.blit(buy_btn_png, (450, 480))

            label = small_font.render(str(fin_price), True, (20, 20, 20))
            screen.blit(label, (490, 495))

        if unlocked["eye"]:
            screen.blit(note_png, note_png.get_rect(topleft=third_book_position))
            screen.blit(pygame.transform.smoothscale(eye_shark_png_raw, (80, 80)), (710, 250))

            label = small_font.render("4 Eyes?", True, (20, 20, 20))
            screen.blit(label, (815, 240))

            if coins < eye_price:
                darkened = buy_btn_png.copy()
                darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
                screen.blit(darkened, (815, 280))
            else:
                screen.blit(buy_btn_png, (815, 280))

            label = small_font.render(str(eye_price), True, (20, 20, 20))
            screen.blit(label, (855, 295))

        if unlocked["imp"]:
            screen.blit(note_png, note_png.get_rect(topleft=fourth_book_position))
            screen.blit(pygame.transform.smoothscale(imp_shark_png_raw, (80, 80)), (710, 445))

            label = small_font.render("Camouflaged", True, (20, 20, 20))
            screen.blit(label, (815, 445))

            if coins < imp_price:
                darkened = buy_btn_png.copy()
                darkened.fill((100, 100, 100, 255), special_flags=pygame.BLEND_RGBA_MULT)
                screen.blit(darkened, (815, 485))
            else:
                screen.blit(buy_btn_png, (815, 485))

            label = small_font.render(str(imp_price), True, (20, 20, 20))
            screen.blit(label, (855, 500))