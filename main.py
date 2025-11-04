import pygame
import sys
from playmenu import show_play_menu


def show_main_menu():
    pygame.init()
    width, height = 1000, 800
    white = (255, 255, 255)
    black = (0, 0, 0)
    yellow = (255, 255, 0)

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Cat in the Dungeon")

    background_image_path = "images/фон.jpg"
    background_image = pygame.image.load(background_image_path)
    background_rect = background_image.get_rect()

    logo_path = "images/лого.png"
    logo = pygame.image.load(logo_path)
    logo_rect = logo.get_rect(center=(width // 2, 200))

    logo_set_path = "images/logo_set.png"

    button_font = pygame.font.Font(None, 36)

    play_button = pygame.Rect(350, 500, 300, 50)
    play_text = button_font.render("Играть", True, white)
    play_text_rect = play_text.get_rect(center=play_button.center)

    settings_button = pygame.Rect(350, 570, 300, 50)
    settings_text = button_font.render("Настройки", True, white)
    settings_text_rect = settings_text.get_rect(center=settings_button.center)

    exit_button = pygame.Rect(350, 640, 300, 50)
    exit_text = button_font.render("Выход", True, white)
    exit_text_rect = exit_text.get_rect(center=exit_button.center)

    pygame.mixer.init()

    pygame.mixer.music.load("music/sinnesloschen-beam-117362.mp3")
    pygame.mixer.music.play(-1)

    click_sound = pygame.mixer.Sound("sounds/тык.mp3")

    show_level_menu = False
    show_settings_menu = False
    music_volume = 0.5
    mute_music = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if logo_rect.collidepoint(event.pos):
                        click_sound.play()
                    elif play_button.collidepoint(event.pos):
                        show_level_menu = True
                    elif settings_button.collidepoint(event.pos):
                        show_settings_menu = True
                    elif exit_button.collidepoint(event.pos):
                        pygame.quit()
                        sys.exit()

        screen.blit(background_image, background_rect)
        screen.blit(logo, logo_rect)

        pygame.draw.rect(screen, (50, 50, 50), play_button)
        screen.blit(play_text, play_text_rect)

        pygame.draw.rect(screen, (50, 50, 50), settings_button)
        screen.blit(settings_text, settings_text_rect)

        pygame.draw.rect(screen, (50, 50, 50), exit_button)
        screen.blit(exit_text, exit_text_rect)

        pygame.display.flip()

        if show_level_menu:
            result = show_play_menu()
            if result == "menu":
                show_level_menu = False

        if show_settings_menu:
            settings_running = True

            while settings_running:  # 1 уровень вложенности
                for event in pygame.event.get():  # 2 уровень вложенности
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    elif event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:
                            # проверка на чекбокс
                            if (600 < event.pos[0] < 750) and (500 < event.pos[1] < 550):
                                mute_music = not mute_music
                                if mute_music:
                                    pygame.mixer.music.pause()
                                else:
                                    pygame.mixer.music.unpause()
                            # выход из настроек
                            elif (300 <= event.pos[0] <= 700) and (300 <= event.pos[1] <= 500):
                                settings_running = False

                # ПЕРЕРИСОВКА — всё на 1 уровень от while, не внутри for
                screen.blit(background_image, background_rect)

                logo_set_image = pygame.image.load(logo_set_path)
                vertical_offset = -150
                logo_set_rect = logo_set_image.get_rect(center=(width // 2, height // 2 + vertical_offset))
                screen.blit(logo_set_image, logo_set_rect)

                pygame.draw.rect(screen, (50, 50, 50), (600, 500, 30, 30))
                pygame.draw.rect(screen, white if not mute_music else black, (605, 505, 20, 20))
                mute_music_text = button_font.render("Выключить музыку", True, white)
                mute_music_text_rect = mute_music_text.get_rect(center=(450, 515))
                screen.blit(mute_music_text, mute_music_text_rect)

                pygame.display.flip()


if __name__ == "__main__":
    show_play_menu()