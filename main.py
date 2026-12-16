
import pygame
import ui
import sharks

#UI elements
shark_clicked = False
book_clicked = False
upgrade_clicked = False
customize_clicked = False
exit_clicked = False
tutorial = False
buy_btn_clicked = False

coins_per_sec = 0
coins = 0.0
gems = 0

running = True

while running:
    coins_per_sec = sharks.update_coins_per_sec()
    dt = ui.clock.tick(60) / 1000.0
    coins += coins_per_sec * dt
    if not tutorial:
        sharks.update_shipping_boxes(dt)
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        if event.type == pygame.MOUSEBUTTONDOWN:
            #Dragging the sharks
            if event.button == 1:
                sharks.click_shipping(event.pos)
                sharks.start_drag(event.pos)

            if ui.buy_btn_rect.collidepoint(mouse_pos):
                coins = ui.buy_shipping_upgrade(coins)
                buy_btn_clicked = True

            #ui elements
            if ui.shark_btn.collidepoint(mouse_pos):
                shark_clicked = True
                global shark_screen
                shark_screen = True

            elif ui.upgrade_btn.collidepoint(mouse_pos):
                upgrade_clicked = True
                global upgrade_screen
                upgrade_screen = True

            elif ui.book_btn.collidepoint(mouse_pos):
                book_clicked = True
                global book_screen
                book_screen = True

            elif ui.customize_btn.collidepoint(mouse_pos):
                customize_clicked = True
                global customize_screen
                customize_screen = True

            elif ui.exit_btn_rect.collidepoint(mouse_pos):
                exit_clicked = True

        if event.type == pygame.MOUSEBUTTONUP:
            #Dragging the sharks
            if event.button == 1:
                sharks.stop_drag()

            #ui elements
            shark_clicked = False
            book_clicked = False
            upgrade_clicked = False
            customize_clicked = False
            exit_clicked = False
            buy_btn_clicked = False

    #draw everything

    ui.draw_ui(coins, coins_per_sec, gems, sharks.unlocked, shark_clicked, book_clicked, upgrade_clicked, customize_clicked, exit_clicked, buy_btn_clicked)
    sharks.drag_shark(pygame.mouse.get_pos())
    sharks.move_shark()

    if not ui.window_on_screen:
        sharks.draw_shark()
        sharks.draw_shipping()
    pygame.display.flip()
pygame.quit()
