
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
prev_clicked = False
next_clicked = False

coins_per_sec = 0
coins = 50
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

                prev_rect = ui.prev_png.get_rect(topleft=(550, 520))
                next_rect = ui.next_png.get_rect(topleft=(680, 520))

                if prev_rect.collidepoint(event.pos):
                    prev_clicked = True
                    ui.notebook_page = max(0, ui.notebook_page - 1)

                elif next_rect.collidepoint(event.pos):
                    next_clicked = True
                    ui.notebook_page = min(
                        len(ui.shark_information) - 1,
                        ui.notebook_page + 1
                    )

            #Shark shop
            if ui.shark_screen:

                if ui.average_buy_rect.collidepoint(event.pos):
                    coins, success = sharks.purchase_shark("normal", coins)

                elif ui.fin_buy_rect.collidepoint(event.pos):
                    coins, success = sharks.purchase_shark("fin", coins)

                elif ui.eye_buy_rect.collidepoint(event.pos):
                    coins, success = sharks.purchase_shark("eye", coins)

                elif ui.imp_buy_rect.collidepoint(event.pos):
                    coins, success = sharks.purchase_shark("imp", coins)
                
            if ui.buy_btn_rect.collidepoint(mouse_pos):
                coins = ui.buy_shipping_upgrade(coins)
                buy_btn_clicked = True

            #ui elements
            if ui.shark_btn.collidepoint(mouse_pos):
                shark_clicked = True

            elif ui.upgrade_btn.collidepoint(mouse_pos):
                upgrade_clicked = True

            elif ui.book_btn.collidepoint(mouse_pos):
                book_clicked = True

            elif ui.customize_btn.collidepoint(mouse_pos):
                customize_clicked = True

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
            prev_clicked = False
            next_clicked = False

    #draw everything

    ui.draw_ui(coins, coins_per_sec, gems, sharks.unlocked, shark_clicked, book_clicked, upgrade_clicked, customize_clicked, exit_clicked, buy_btn_clicked, prev_clicked, next_clicked, dt)
    sharks.drag_shark(pygame.mouse.get_pos())
    sharks.move_shark()

    if not ui.window_on_screen:
        sharks.draw_shark()
        sharks.draw_shipping()
    pygame.display.flip()
pygame.quit()
