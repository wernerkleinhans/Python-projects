import pygame
import random
import os
import sys
import json
from cryptography.fernet import Fernet, InvalidToken

pygame.init()

#--set resource path-----
def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)

#--cryptography settings-----
SECRET_KEY = b'B8gD19PvMFt8AI0ouLKJfqn1H0zMBViiJspGVf3_ZRE='
cipher = Fernet(SECRET_KEY)


#--Screen settings-----
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 800
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Not Flappy Bird")
icon = pygame.image.load(resource_path("assets/Flapper1.png"))
pygame.display.set_icon(icon)

#--Physics Settings-----
gravity = 25 / 60
flapper_y_speed = 0
gravity_start = False

#--Player start piston-----
flapper_x = SCREEN_WIDTH / 4
flapper_y = SCREEN_HEIGHT / 2
flapper_angle = 0

#--Ground Settings-----
ground_move_speed = -3
ground_position = 0
ground_hit = False

#--Pillar settings-----
pillar1_height = random.randint(160, 450) #160-450
pillar2_height = random.randint(160, 450) #160-450
pillar3_height = random.randint(160, 450) #160-450
pillar_height_offset = 0
pillar_hit = False

pillar_spacing = 300

pillar1_x = SCREEN_WIDTH+200
pillar2_x = pillar1_x + pillar_spacing
pillar3_x = pillar2_x + pillar_spacing

#--Start Setting-----
main_text_height = 150
main_text_dir = 1
main_text_speed = 0
waiting_for_start_action = False
waiting_for_score_action = False
click_time = 0
DELAY_MS = 500  # 0.5 seconds
start_button_height = 500
score_button_height = 500
start_screen_score_show = False
start_screen_score_x = 124.5
start_screen_score_speed = -3

#--Game settings-----
running = True
clock = pygame.time.Clock()
delta_time = 0.1
start_menu  = True
game_play = False
game_over = False
game_reset = False
font = pygame.font.Font(resource_path("assets/SHOWG.TTF"), 50)
score = 0
best_score = 0
score1_triggered = False
score2_triggered = False
score3_triggered = False

#--Game Over settings-----
end_screen_score_height = 1000
end_screen_score_speed = -30
continue_button_height = 1200
continue_button_speed = -15
continue_button_move_onto_screen = True
waiting_for_continue_button = False

#--Load Images-----
back_ground = pygame.image.load(resource_path('assets/Back_Ground.png')).convert_alpha()
ground = pygame.image.load(resource_path('assets/Ground.png')).convert_alpha()
pillar1 = pygame.image.load(resource_path('assets/Top_Bottom.png')).convert_alpha()
pillar2 = pygame.image.load(resource_path('assets/Top_Bottom.png')).convert_alpha()
pillar3 = pygame.image.load(resource_path('assets/Top_Bottom.png')).convert_alpha()
main_text = pygame.image.load(resource_path('assets/main_text.png')).convert_alpha()
start_button = pygame.image.load(resource_path('assets/start_button.png')).convert_alpha()
score_button = pygame.image.load(resource_path('assets/score_button.png')).convert_alpha()
press_space_to_start = pygame.image.load(resource_path('assets/press_space_to_start.png')).convert_alpha()
game_over_text = pygame.image.load(resource_path('assets/game_over.png')).convert_alpha()
end_screen_score = pygame.image.load(resource_path('assets/end_screen_score.png')).convert_alpha()
continue_button = pygame.image.load(resource_path('assets/continue_button.png')).convert_alpha()
start_screen_score = pygame.image.load(resource_path('assets/start_screen_score.png')).convert_alpha()
credit= pygame.image.load(resource_path('assets/credits.png')).convert_alpha()

#--Load your surfaces into a list for animation-----
frames = [
    pygame.image.load(resource_path("assets/Flapper1.png")).convert_alpha(),
    pygame.image.load(resource_path("assets/Flapper2.png")).convert_alpha(),
    pygame.image.load(resource_path("assets/Flapper3.png")).convert_alpha(),
]
current_frame = 0
animation_speed = 0.1  # Lower = slower, higher = faster



while running:
    def get_save_path():
        # Resolves to: C:\Users\<Username>\AppData\Local\MyGameName\save_data.json
        app_data = os.getenv('LOCALAPPDATA')
        save_dir = os.path.join(app_data, "NotFlappyBird")

        # Creates the folder automatically if it doesn't exist yet
        os.makedirs(save_dir, exist_ok=True)

        return os.path.join(save_dir, "save_data.json")


    def save_high_score(best_score):
        encrypted_score = cipher.encrypt(str(best_score).encode('utf-8')).decode('utf-8')

        with open(get_save_path(), "w") as file:
            json.dump({"high_score": encrypted_score}, file)


    def load_high_score():
        try:
            with open(get_save_path(), "r") as file:
                data = json.load(file)

            decrypted_bytes = cipher.decrypt(data["high_score"].encode('utf-8'))
            return int(decrypted_bytes.decode('utf-8'))

        except (FileNotFoundError, InvalidToken, KeyError, ValueError):
            return 0



    get_save_path()
    best_score = load_high_score()

    current_time = pygame.time.get_ticks()


    #--Background-----
    screen.blit(back_ground, (0,0))

    if start_menu:
        screen.blit(main_text, ((SCREEN_WIDTH-main_text.get_width())/2, main_text_height))

        screen.blit(score_button, (345, score_button_height))
        score_rect = score_button.get_rect(topleft=(345, score_button_height))

        screen.blit(start_button, (75, start_button_height))
        start_rect = start_button.get_rect(topleft=(75,start_button_height))

        # --Main text motion-----
        main_text_speed = max(-0.2, min(main_text_speed, 0.2))

        main_text_height = main_text_height + main_text_speed

        if main_text_dir == 1:
            main_text_speed = main_text_speed + 0.01
        if main_text_dir == -1:
            main_text_speed = main_text_speed - 0.01

        if main_text_height > 151:
            main_text_dir = -1
        if main_text_height < 149:
            main_text_dir = 1

        if start_screen_score_show:
            screen.blit(start_screen_score,(start_screen_score_x, 280))

            start_screen_score_text = font.render(f"{best_score}", True, (46, 155, 208))
            start_screen_score.blit(start_screen_score_text, (125, 80))



            # if start_screen_score_x >= 124.5:
            #     start_screen_score_x = start_screen_score_x + start_screen_score_speed




        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if start_rect.collidepoint(event.pos) and not waiting_for_start_action and not waiting_for_score_action:
                    waiting_for_start_action = True
                    start_button_height = 510
                    print("start_clicked")
                    click_time = current_time

                elif score_rect.collidepoint(event.pos) and not waiting_for_score_action and not waiting_for_start_action:
                    waiting_for_score_action = True
                    score_button_height = 510
                    print("score_clicked")
                    click_time = current_time

                    if start_screen_score_show:
                        start_screen_score_show = False
                    elif not start_screen_score_show:
                        start_screen_score_show = True






        if waiting_for_start_action and (current_time - click_time >= (DELAY_MS/3)):
            start_button_height = 500
            print("button_up")

        if waiting_for_start_action and (current_time - click_time >= DELAY_MS):
            waiting_for_start_action = False
            start_menu = False
            game_play = True

        if waiting_for_score_action and (current_time - click_time >= (DELAY_MS/3)):
            score_button_height = 500
            print("score button_up")

        if waiting_for_score_action and (current_time - click_time >= DELAY_MS):
            waiting_for_score_action = False
            print("show_score")

    if game_play:


        if gravity_start:
            # --Gravity loop-----
            flapper_y_speed = flapper_y_speed + gravity
            flapper_y = flapper_y + flapper_y_speed

        if not gravity_start:
            screen.blit(press_space_to_start, (350, 350))

        if gravity_start:
            # --Pillar-----

            pillar1_height = max(160, min(pillar1_height, 450))
            pillar2_height = max(160, min(pillar2_height, 450))
            pillar3_height = max(160, min(pillar3_height, 450))

            pillar1_x = pillar1_x + ground_move_speed
            pillar2_x = pillar2_x + ground_move_speed
            pillar3_x = pillar3_x + ground_move_speed

            print(pillar3_x)

            if pillar1_x <= -(pillar1.get_width()):
                pillar1_x = pillar3_x + pillar_spacing
                pillar1_height = random.randint(160, 450)

            if pillar2_x <= -(pillar2.get_width()):
                pillar2_x = pillar1_x + pillar_spacing
                pillar2_height = random.randint(160, 450)

            if pillar3_x <= -(pillar3.get_width()):
                pillar3_x = pillar2_x + pillar_spacing
                pillar3_height = random.randint(160, 450)


            pillar_height_offset = pillar1.get_height() / -2

            screen.blit(pillar1, (pillar1_x, (pillar_height_offset + pillar1_height)))

            screen.blit(pillar2, (pillar2_x, (pillar_height_offset + pillar2_height)))

            screen.blit(pillar3, (pillar3_x, (pillar_height_offset + pillar3_height)))

            if pillar1_x <= flapper_x and not score1_triggered:
                score = score + 1
                score1_triggered = True
            elif not pillar1_x <= flapper_x:
                score1_triggered = False

            if pillar2_x <= flapper_x and not score2_triggered:
                score = score + 1
                score2_triggered = True
            elif not pillar2_x <= flapper_x:
                score2_triggered = False

            if pillar3_x <= flapper_x and not score3_triggered:
                score = score + 1
                score3_triggered = True
            elif not pillar3_x <= flapper_x:
                score3_triggered = False


        print("game_play")
        #--Player animation-----
        current_frame += animation_speed
        if current_frame >= len(frames):
            current_frame = 0

        # Grab the active surface using int()
        active_surface = frames[int(current_frame)]

        #--Player rotation when falling-----
        if flapper_y_speed > 1:
            flapper_angle = max(-90, flapper_angle - 2)

        #--Rotation mapping-----
        # 1. Rotate from the untouched original surface
        rotated = pygame.transform.rotate(active_surface, flapper_angle)

        # 2. Create a new rect with its center locked to the original center
        rotated_rect = rotated.get_rect(center= (flapper_x, flapper_y))

        # 3. Draw using the new rect
        screen.blit(rotated, rotated_rect)

        score_text = font.render(f"{score}", True, (46, 155, 208))

        if not game_over:
            screen.blit(score_text, (SCREEN_WIDTH/2, 50))

    if game_over:
        screen.blit(game_over_text,((SCREEN_WIDTH-game_over_text.get_width())/2, main_text_height))

        screen.blit(end_screen_score, ((SCREEN_WIDTH - end_screen_score.get_width()) / 2, end_screen_score_height))

        score_screen_text = font.render(f"{score}", True, (46, 155, 208))
        screen.blit(score_screen_text, ((SCREEN_WIDTH - end_screen_score.get_width()) / 2 + 50, end_screen_score_height + 80))

        best_score_screen_text = font.render(f"{best_score}", True, (46, 155, 208))
        screen.blit(best_score_screen_text, ((SCREEN_WIDTH - end_screen_score.get_width()) / 2 + 250, end_screen_score_height + 80))


        screen.blit(continue_button, ((SCREEN_WIDTH - continue_button.get_width()) / 2, continue_button_height))
        continue_button_rect = continue_button.get_rect(topleft=((SCREEN_WIDTH - continue_button.get_width()) / 2, continue_button_height))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if continue_button_rect.collidepoint(event.pos) and not waiting_for_start_action:
                    waiting_for_continue_button = True
                    continue_button_height = 510
                    print("continue_clicked")
                    click_time = current_time
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    waiting_for_continue_button = True
                    continue_button_height = 510
                    print("continue_clicked")
                    click_time = current_time



        if waiting_for_continue_button and (current_time - click_time >= (DELAY_MS/3)):
            continue_button_height = 500
            print("button_up")

        if waiting_for_continue_button and (current_time - click_time >= DELAY_MS):
            waiting_for_continue_button = False
            game_reset = True

        if end_screen_score_height >= 280:
            end_screen_score_height = end_screen_score_height + end_screen_score_speed

        if continue_button_height >= 500 and continue_button_move_onto_screen:
            continue_button_height = continue_button_height + continue_button_speed
        else:
            continue_button_move_onto_screen = False


        if score > best_score:
            best_score = score
            save_high_score(best_score)


    if game_reset:
        # --Physics Settings-----
        flapper_y_speed = 0
        gravity_start = False

        # --Player start piston-----
        flapper_x = SCREEN_WIDTH / 4
        flapper_y = SCREEN_HEIGHT / 2
        flapper_angle = 0

        # --Ground Settings-----
        ground_move_speed = -3
        ground_position = 0
        ground_hit = False

        # --Pillar settings-----
        pillar1_height = random.randint(160, 450)  # 160-450
        pillar2_height = random.randint(160, 450)  # 160-450
        pillar3_height = random.randint(160, 450)  # 160-450
        pillar_height_offset = 0
        pillar_hit = False

        pillar1_x = SCREEN_WIDTH + 200
        pillar2_x = pillar1_x + pillar_spacing
        pillar3_x = pillar2_x + pillar_spacing

        # --Game settings-----
        start_menu = False
        game_play = True
        game_over = False
        game_reset = False
        score = 0



    #--Ground move-----
    screen.blit(ground, (ground_position,SCREEN_HEIGHT-ground.get_height()))

    #--credit-----
    screen.blit(credit, ((SCREEN_WIDTH-credit.get_width())/2,SCREEN_HEIGHT-80))

    if ground_position <= (SCREEN_WIDTH * -1) - 4 :
        ground_position = 0
    else:
        ground_position += ground_move_speed

    if game_play:
        #--Hitbox-----
        # hitbox = pygame.Rect((flapper_x,flapper_y, active_surface.get_width(), active_surface.get_height())) #old
        hitbox = active_surface.get_rect(center=(flapper_x, flapper_y)).inflate(-10, -10)
        ground_hitbox = pygame.Rect(0, SCREEN_HEIGHT - ground.get_height(), ground.get_width(), ground.get_height())
        pillar1_top_hitbox = pygame.Rect(pillar1_x, pillar_height_offset + pillar1_height, pillar1.get_width(), 1500)
        pillar2_top_hitbox = pygame.Rect(pillar2_x, pillar_height_offset + pillar2_height, pillar2.get_width(), 1500)
        pillar3_top_hitbox = pygame.Rect(pillar3_x, pillar_height_offset + pillar3_height, pillar3.get_width(), 1500)

        pillar1_bottom_hitbox = pygame.Rect(pillar1_x, pillar1_height + 100, pillar1.get_width(), 1500)
        pillar2_bottom_hitbox = pygame.Rect(pillar2_x, pillar2_height + 100, pillar2.get_width(), 1500)
        pillar3_bottom_hitbox = pygame.Rect(pillar3_x, pillar3_height + 100, pillar3.get_width(), 1500)




        print(pillar_height_offset)




        #--Uncomment below to see the pillars hitbox

        # pygame.draw.rect(screen, (255, 0, 255), hitbox)
        # pygame.draw.rect(screen, (255, 0, 0), pillar1_top_hitbox)
        # pygame.draw.rect(screen, (0, 255, 0), pillar2_top_hitbox)
        # pygame.draw.rect(screen, (0, 0, 255), pillar3_top_hitbox)
        #
        # pygame.draw.rect(screen, (255, 255, 0), pillar1_bottom_hitbox)
        # pygame.draw.rect(screen, (255, 0, 255), pillar2_bottom_hitbox)
        # pygame.draw.rect(screen, (0, 255, 255), pillar3_bottom_hitbox)

        #--Collisions-----
        ground_collision = hitbox.colliderect(ground_hitbox)
        pillar1_top_collision = hitbox.colliderect(pillar1_top_hitbox)
        pillar2_top_collision = hitbox.colliderect(pillar2_top_hitbox)
        pillar3_top_collision = hitbox.colliderect(pillar3_top_hitbox)

        pillar1_bottom_collision = hitbox.colliderect(pillar1_bottom_hitbox)
        pillar2_bottom_collision = hitbox.colliderect(pillar2_bottom_hitbox)
        pillar3_bottom_collision = hitbox.colliderect(pillar3_bottom_hitbox)

        print(pillar1_top_collision, pillar2_top_collision, pillar3_top_collision)
        print(pillar1_bottom_collision, pillar2_bottom_collision, pillar3_bottom_collision)

        if ground_collision:
            flapper_y_speed = 0
            gravity = 0
            ground_move_speed = 0
            ground_hit = True
            game_over = True
        if pillar1_top_collision or pillar2_top_collision or pillar3_top_collision or pillar1_bottom_collision or pillar2_bottom_collision or pillar3_bottom_collision:
            print("Rocket:", hitbox)
            print("Pillar 1 Top:", pillar1_top_hitbox)
            print("Pillar 1 Bottom:", pillar1_bottom_hitbox)
            ground_move_speed = 0
            pillar_hit = True

    #--User inputs-----
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if not ground_hit and not pillar_hit:
                if event.key == pygame.K_SPACE:
                    flapper_y_speed = -8.7
                    flapper_angle = 20
                    gravity = 25 / 60
                    ground_move_speed = -3
                    gravity_start = True



    pygame.display.flip()

    delta_time = clock.tick(60) / 1000
    delta_time = max(0.001, min(0.1, delta_time))

pygame.quit()
