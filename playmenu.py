import pygame
import sys
from pygame.mixer import init, Sound
from level_loader import load_level
from level_drawer import draw_level

HERO_SIZE = 90
HERO_SPEED = 5
WIN_GATE_SYMBOL = 'w'
NEXT_ROOM_SYMBOL = 'n'


class Hero(pygame.sprite.Sprite):
    def __init__(self, x, y, block_size, walls_group):
        super().__init__()
        self.image = pygame.image.load("images/hero.png")
        self.death_sound = Sound("sounds/death.mp3")
        self.image = pygame.transform.scale(self.image, (HERO_SIZE, HERO_SIZE))
        self.rect = self.image.get_rect(topleft=(x * block_size, y * block_size))

        self.block_size = block_size
        self.walls_group = walls_group

        self.moving_up = False
        self.moving_down = False
        self.moving_left = False
        self.moving_right = False

    def play_death_sound(self):
        self.death_sound.play()


    def check_for_objects(self, level, block_size, walls_group, screen):
        x, y = self.rect.x // block_size, self.rect.y // block_size
        current_cell = level[y][x]

    def move(self):
        new_rect = self.rect.copy()

        if self.moving_up:
            new_rect.y -= HERO_SPEED
        if self.moving_down:
            new_rect.y += HERO_SPEED
        if self.moving_left:
            new_rect.x -= HERO_SPEED
        if self.moving_right:
            new_rect.x += HERO_SPEED

        # Проверка столкновений героя со стенами
        for wall in self.walls_group:
            if new_rect.colliderect(wall.rect):
                new_rect = self.rect  # Возвращаем предыдущие координаты, чтобы предотвратить "перепрыгивание"

        self.rect = new_rect

class Slime(pygame.sprite.Sprite):
    def __init__(self, x, y, block_size, walls_group):
        super().__init__()

        self.images_right = ["images/slime_1.png", "images/slime_2.png"]
        self.images_left = ["images/slime_3.png", "images/slime_4.png"]
        self.direction = 1  # 1 - движение вправо, -1 - движение влево
        self.current_frame = 0

        self.load_images()

        self.image = self.images_right[self.current_frame]
        self.image = pygame.transform.scale(self.image, (HERO_SIZE, HERO_SIZE))
        self.rect = self.image.get_rect(topleft=(x * block_size, y * block_size))

        self.block_size = block_size
        self.walls_group = walls_group

    def load_images(self):
        self.images_right = [pygame.image.load(image_path) for image_path in self.images_right]
        self.images_left = [pygame.image.load(image_path) for image_path in self.images_left]

        for i in range(len(self.images_right)):
            self.images_right[i] = pygame.transform.scale(self.images_right[i], (288 // 3, 176 // 3))

        for i in range(len(self.images_left)):
            self.images_left[i] = pygame.transform.scale(self.images_left[i], (288 // 3, 176 // 3))

    def reset_position(self, x, y, block_size):
        self.rect.topleft = (x * block_size, y * block_size)
        self.rect = self.image.get_rect(topleft=(x * block_size, y * block_size))

    def move(self):
        new_rect = self.rect.copy()

        new_rect.x += self.direction * (HERO_SPEED - 1)
        # Проверка столкновений слайма со стенами
        for wall in self.walls_group:
            if new_rect.colliderect(wall.rect):
                self.direction *= -1  # Изменяем направление при столкновении
                new_rect.x += self.direction * (HERO_SPEED - 1)

        self.rect = new_rect

        # Обновление изображения для анимации
        if pygame.time.get_ticks() % 30 == 0:  # Измените значение 180 на свою нужную частоту анимации
            if self.direction == 1:
                self.current_frame = (self.current_frame + 1) % len(self.images_right)
                self.image = self.images_right[self.current_frame]
            else:
                self.current_frame = (self.current_frame + 1) % len(self.images_left)
                self.image = self.images_left[self.current_frame]

            self.image = pygame.transform.scale(self.image, (288 // 3, 176 // 3))


def create_walls(level, block_size):
    all_sprites = pygame.sprite.Group()
    win_gate = None
    next_room = None

    for y, row in enumerate(level):
        for x, cell in enumerate(row):
            if cell == '1':
                wall = pygame.sprite.Sprite()
                wall_size = block_size   # Уменьшаем размер стены на 15%
                wall_image_path = "images/wall_1.png"  # Updated image path
                wall.image = pygame.image.load(wall_image_path)
                wall.image = pygame.transform.scale(wall.image, (wall_size, wall_size))
                wall.rect = wall.image.get_rect(topleft=(x * wall_size, y * wall_size))
                all_sprites.add(wall)
            elif cell == '2':
                wall = pygame.sprite.Sprite()
                wall_size = block_size   # Уменьшаем размер стены на 15%
                wall_image_path = "images/wall_2.png"  # Updated image path
                wall.image = pygame.image.load(wall_image_path)
                wall.image = pygame.transform.scale(wall.image, (wall_size, wall_size))
                wall.rect = wall.image.get_rect(topleft=(x * wall_size, y * wall_size))
                all_sprites.add(wall)
            elif cell == '3':
                wall = pygame.sprite.Sprite()
                wall_size = block_size   # Уменьшаем размер стены на 15%
                wall_image_path = "images/wall_3.png"  # Updated image path
                wall.image = pygame.image.load(wall_image_path)
                wall.image = pygame.transform.scale(wall.image, (wall_size, wall_size))
                wall.rect = wall.image.get_rect(topleft=(x * wall_size, y * wall_size))
                all_sprites.add(wall)
            elif cell == '4':
                wall = pygame.sprite.Sprite()
                wall_size = block_size   # Уменьшаем размер стены на 15%
                wall_image_path = "images/wall_4.png"  # Updated image path
                wall.image = pygame.image.load(wall_image_path)
                wall.image = pygame.transform.scale(wall.image, (wall_size, wall_size))
                wall.rect = wall.image.get_rect(topleft=(x * wall_size, y * wall_size))
                all_sprites.add(wall)
            elif cell == 'W':
                win_gate = pygame.sprite.Sprite()
                gate_size = block_size  # Уменьшаем размер ворот на 15%
                gate_image_path = "images/win_gate.png"  # Путь к изображению для ворот
                win_gate.image = pygame.image.load(gate_image_path)
                win_gate.image = pygame.transform.scale(win_gate.image, (gate_size, gate_size))
                win_gate.rect = win_gate.image.get_rect(topleft=(x * gate_size, y * gate_size))
                all_sprites.add(win_gate)

            elif cell == 'N':
                next_room = pygame.sprite.Sprite()
                next_room_size = block_size  # Уменьшаем размер для следующей комнаты на 15%
                next_room_image_path = "images/next_room.png"  # Путь к изображению для следующей комнаты
                next_room.image = pygame.image.load(next_room_image_path)
                next_room.image = pygame.transform.scale(next_room.image, (next_room_size, next_room_size))
                next_room.rect = next_room.image.get_rect(topleft=(x * next_room_size, y * next_room_size))
                all_sprites.add(next_room)

    return all_sprites, win_gate, next_room


def draw_pause_menu(screen):
    button_font = pygame.font.Font(None, 36)
    backgound_1 = pygame.image.load("images/фон_1.jpg")

    continue_button = pygame.Rect(350, 300, 300, 50)
    continue_text = button_font.render("Продолжить", True, (255, 255, 255))
    continue_text_rect = continue_text.get_rect(center=continue_button.center)

    exit_to_menu_button = pygame.Rect(350, 370, 300, 50)
    exit_to_menu_text = button_font.render("В меню", True, (255, 255, 255))
    exit_to_menu_text_rect = exit_to_menu_text.get_rect(center=exit_to_menu_button.center)

    main_menu_button = pygame.Rect(350, 440, 300, 50)
    main_menu_text = button_font.render("Главное меню", True, (255, 255, 255))
    main_menu_text_rect = main_menu_text.get_rect(center=main_menu_button.center)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if continue_button.collidepoint(event.pos):
                        return "continue"
                    elif exit_to_menu_button.collidepoint(event.pos):
                        select_level()
                    elif main_menu_button.collidepoint(event.pos):
                        main_menu()

        screen.blit(backgound_1, (0, 0))  # Используем фон из главного меню

        pygame.draw.rect(screen, (100, 100, 100), continue_button)
        screen.blit(continue_text, continue_text_rect)

        pygame.draw.rect(screen, (100, 100, 100), exit_to_menu_button)
        screen.blit(exit_to_menu_text, exit_to_menu_text_rect)

        pygame.draw.rect(screen, (100, 100, 100), main_menu_button)
        screen.blit(main_menu_text, main_menu_text_rect)

        pygame.display.flip()


def draw_death_menu(screen):
    button_font = pygame.font.Font(None, 36)
    backgound_1 = pygame.image.load("images/фон_1.jpg")

    # Load the "Game Over" logo
    game_over_logo_path = "images/game_over.png"
    game_over_logo = pygame.image.load(game_over_logo_path)
    game_over_logo_rect = game_over_logo.get_rect(center=(screen.get_width() // 2, 200))

    restart_button = pygame.Rect(350, 300, 300, 50)
    restart_text = button_font.render("Рестарт", True, (255, 255, 255))
    restart_text_rect = restart_text.get_rect(center=restart_button.center)

    exit_to_menu_button = pygame.Rect(350, 370, 300, 50)
    exit_to_menu_text = button_font.render("В меню", True, (255, 255, 255))
    exit_to_menu_text_rect = exit_to_menu_text.get_rect(center=exit_to_menu_button.center)

    main_menu_button = pygame.Rect(350, 440, 300, 50)
    main_menu_text = button_font.render("Главное меню", True, (255, 255, 255))
    main_menu_text_rect = main_menu_text.get_rect(center=main_menu_button.center)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "exit"
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if restart_button.collidepoint(event.pos):
                        return "restart"
                    elif exit_to_menu_button.collidepoint(event.pos):
                        select_level()
                    elif main_menu_button.collidepoint(event.pos):
                        main_menu()

        screen.blit(backgound_1, (0, 0))  # Use the background from the main menu

        # Display the "Game Over" logo
        screen.blit(game_over_logo, game_over_logo_rect)

        pygame.draw.rect(screen, (100, 100, 100), restart_button)
        screen.blit(restart_text, restart_text_rect)

        pygame.draw.rect(screen, (100, 100, 100), exit_to_menu_button)
        screen.blit(exit_to_menu_text, exit_to_menu_text_rect)

        pygame.draw.rect(screen, (100, 100, 100), main_menu_button)
        screen.blit(main_menu_text, main_menu_text_rect)

        pygame.display.flip()


def draw_win_screen(screen, slime, block_size):
    button_font = pygame.font.Font(None, 36)
    background_image_path = "images/фон_1.jpg"
    background_image = pygame.image.load(background_image_path)
    background_rect = background_image.get_rect()

    win_logo_path = "images/win.png"  # Замените на ваш путь к изображению "game_over.png"
    win_logo = pygame.image.load(win_logo_path)
    win_logo_rect = win_logo.get_rect(center=(screen.get_width() // 2, 200))

    menu_button = pygame.Rect(350, 370, 300, 50)
    menu_text = button_font.render("В меню", True, (255, 255, 255))
    menu_text_rect = menu_text.get_rect(center=menu_button.center)

    next_level_button = pygame.Rect(350, 440, 300, 50)
    next_level_text = button_font.render("Следующий уровень", True, (255, 255, 255))
    next_level_text_rect = next_level_text.get_rect(center=next_level_button.center)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if menu_button.collidepoint(event.pos):
                        return "menu"
                    elif next_level_button.collidepoint(event.pos):
                        return "next_level"
                if slime:
                    slime_initial_position = \
                    [(x, y) for y, row in enumerate(load_level(selected_level)) for x, cell in enumerate(row) if
                    cell == 'S'][0]
                    slime.reset_position(slime_initial_position[0], slime_initial_position[1], block_size)

        def handle_next_room(self, level, block_size):
            global selected_level, walls_group, win_gate, next_room
            # Обработка перехода в следующую комнату
            if selected_level == "level2.txt":
                selected_level = "level2_1.txt"
            elif selected_level == "level2_1.txt":
                selected_level = "level3.txt"
            # ... (добавьте логику для других уровней по мере необходимости)
            walls_group, win_gate, next_room = create_walls(load_level(selected_level), block_size)
            self.rect.topleft = (1 * block_size, 1 * block_size)
        screen.blit(background_image, background_rect)
        screen.blit(win_logo, win_logo_rect)

        pygame.draw.rect(screen, (100, 100, 100), menu_button)
        screen.blit(menu_text, menu_text_rect)

        pygame.draw.rect(screen, (100, 100, 100), next_level_button)
        screen.blit(next_level_text, next_level_text_rect)

        pygame.display.flip()

# Внесенные изменения в функцию select_level
def select_level():
    """
    Показывает меню выбора уровня и возвращает путь к выбранному файлу уровня.
    """
    pygame.init()
    screen = pygame.display.set_mode((1000, 800))
    pygame.display.set_caption("Select Level")

    level_paths = ["level1.txt", "level2.txt", "level3.txt"]  # список файлов уровней
    selected_level_file = None

    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)

    while not selected_level_file:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                # Проверка клика по кнопкам уровней
                for i, level_path in enumerate(level_paths):
                    level_button_rect = pygame.Rect(100, 100 + i * 100, 200, 50)
                    if level_button_rect.collidepoint(event.pos):
                        selected_level_file = level_path

                # Крестик для возврата в главное меню
                cross_rect = pygame.Rect(20, 20, 20, 20)
                if cross_rect.collidepoint(event.pos):
                    main_menu()

        # Отрисовка
        screen.fill((255, 255, 255))

        # Крестик
        cross_rect = pygame.Rect(20, 20, 20, 20)
        pygame.draw.line(screen, (0, 0, 0), cross_rect.topleft, cross_rect.bottomright, 3)
        pygame.draw.line(screen, (0, 0, 0), cross_rect.bottomleft, cross_rect.topright, 3)

        # Кнопки уровней
        for i, level_path in enumerate(level_paths):
            rect = pygame.Rect(100, 100 + i * 100, 200, 50)
            pygame.draw.rect(screen, (150, 150, 150), rect)
            text = font.render(f"Level {i+1}", True, (0, 0, 0))
            text_rect = text.get_rect(center=rect.center)
            screen.blit(text, text_rect)

        pygame.display.flip()
        clock.tick(60)

    return selected_level_file  # возвращаем путь к файлу уровня


def show_play_menu():
    """
    Главная игровая функция. Загружает выбранный уровень, создает спрайты и запускает цикл игры.
    """
    selected_level_file = select_level()
    if not selected_level_file:
        return "menu"

    pygame.init()
    screen = pygame.display.set_mode((1200, 900))
    pygame.display.set_caption("Игровое меню")
    clock = pygame.time.Clock()

    # Загружаем уровень
    level = load_level(selected_level_file)
    block_size = screen.get_width() // len(level[0])

    # Создание стен и объектов
    walls_group, win_gate, next_room = create_walls(level, block_size)

    # Создание героя
    hero = Hero(1, 1, block_size, walls_group)

    # Создание слизи (если есть)
    slime_positions = [(x, y) for y, row in enumerate(level) for x, cell in enumerate(row) if cell == 'S']
    slime = None
    if slime_positions:
        slime_initial_position = slime_positions[0]
        slime = Slime(slime_initial_position[0], slime_initial_position[1], block_size, walls_group)

    # Все спрайты для отрисовки
    all_sprites = pygame.sprite.Group()
    all_sprites.add(hero)
    if slime:
        all_sprites.add(slime)
    all_sprites.add(walls_group)  # добавляем стены для отображения

    # Пауза
    is_paused = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    is_paused = not is_paused
                elif event.key == pygame.K_w:
                    hero.moving_up = True
                elif event.key == pygame.K_s:
                    hero.moving_down = True
                elif event.key == pygame.K_a:
                    hero.moving_left = True
                elif event.key == pygame.K_d:
                    hero.moving_right = True

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_w:
                    hero.moving_up = False
                elif event.key == pygame.K_s:
                    hero.moving_down = False
                elif event.key == pygame.K_a:
                    hero.moving_left = False
                elif event.key == pygame.K_d:
                    hero.moving_right = False

        if is_paused:
            action = draw_pause_menu(screen)
            if action == "menu" or action == "main_menu":
                return "menu"
            elif action == "continue":
                is_paused = False
        else:
            # Движение героя
            hero.move()
            # Движение слизи
            if slime:
                slime.move()

            # Проверка столкновения героя со слизью
            if slime and hero.rect.colliderect(slime.rect):
                hero.play_death_sound()  # проигрываем звук смерти
                action = draw_death_menu(screen)  # показываем меню смерти
                if action == "restart":
                    return show_play_menu()  # рестарт уровня
                elif action == "menu":
                    return "menu"

        # Очистка экрана
        screen.fill((0, 0, 0))

        # Отрисовка всех спрайтов
        walls_group.draw(screen)

        if slime:
            screen.blit(slime.image, slime.rect)

        screen.blit(hero.image, hero.rect)

        pygame.display.flip()
        clock.tick(60)



def main_menu():
    pygame.init()
    width, height = 1000, 800

    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Cat in the Dungeon")

    background_image_path = "images/фон.jpg"
    background_image = pygame.image.load(background_image_path)
    background_rect = background_image.get_rect()

    logo_path = "images/лого.png"
    logo = pygame.image.load(logo_path)
    logo_rect = logo.get_rect(center=(width // 2, 200))

    play_button_image = pygame.image.load("images/play (1).png")
    play_button = pygame.Rect(350, 335, play_button_image.get_width(), play_button_image.get_height())
    play_text_rect = play_button_image.get_rect(topleft=(play_button.x, play_button.y))

    settings_button_image = pygame.image.load("images/setting_butt (1).png")
    settings_button = pygame.Rect(350, 445, settings_button_image.get_width(), settings_button_image.get_height())
    settings_text_rect = settings_button_image.get_rect(topleft=(settings_button.x, settings_button.y))

    exit_button_image = pygame.image.load("images/exit (1).png")
    exit_button = pygame.Rect(350, 555, exit_button_image.get_width(), exit_button_image.get_height())
    exit_text_rect = exit_button_image.get_rect(topleft=(exit_button.x, exit_button.y))

    pygame.mixer.init()

    pygame.mixer.music.load("music/sinnesloschen-beam-117362.mp3")
    pygame.mixer.music.play(-1)

    click_sound = pygame.mixer.Sound("sounds/тык.mp3")

    show_level_menu = False
    show_settings_menu = False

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

        screen.blit(play_button_image, play_text_rect)
        screen.blit(settings_button_image, settings_text_rect)
        screen.blit(exit_button_image, exit_text_rect)

        pygame.display.flip()

        if show_level_menu:
            result = show_play_menu()
            if result == "menu":
                show_level_menu = False

        if show_settings_menu:
            settings_result = settings_menu_function(screen, background_image, background_rect)
            if settings_result == "menu":
                show_settings_menu = False


def settings_menu_function(screen, background_image, background_rect):
    settings_running = True
    mute_music = False
    black = (0, 0, 0)
    button_font = pygame.font.Font(None, 36)

    while settings_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if (600 < event.pos[0] < 750) and (500 < event.pos[1] < 550):
                        mute_music = not mute_music
                        if mute_music:
                            pygame.mixer.music.pause()
                        else:
                            pygame.mixer.music.unpause()
                    elif (300 <= event.pos[0] <= 700) and (300 <= event.pos[1] <= 500):
                        settings_running = False

        screen.blit(background_image, background_rect)

        logo_set_path = "images/logo_set.png"
        logo_set_image = pygame.image.load(logo_set_path)
        vertical_offset = -150
        logo_set_rect = logo_set_image.get_rect(
            center=(screen.get_width() // 2, screen.get_height() // 2 + vertical_offset))
        screen.blit(logo_set_image, logo_set_rect)

        pygame.draw.rect(screen, (50, 50, 50), (600, 500, 30, 30))
        pygame.draw.rect(screen, black if not mute_music else (0, 0, 0), (605, 505, 20, 20))
        mute_music_text = button_font.render("Выключить музыку", True, black)
        mute_music_text_rect = mute_music_text.get_rect(center=(450, 515))
        screen.blit(mute_music_text, mute_music_text_rect)

        pygame.display.flip()

    return "settings"


if __name__ == "__main__":
    main_menu()