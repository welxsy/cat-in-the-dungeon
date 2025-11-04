# level_selector.py
import pygame
from level_loader import load_level


def select_level():
    screen = pygame.display.set_mode((1000, 800))
    pygame.display.set_caption("Select Level")

    level_paths = ["level1.txt", "level2.txt"]  # список файлов уровней

    clock = pygame.time.Clock()

    selected_level = None

    while not selected_level:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    for i, level_path in enumerate(level_paths):
                        level_button_rect = pygame.Rect(100, 100 + i * 100, 200, 50)
                        if level_button_rect.collidepoint(event.pos):
                            selected_level = load_level(level_path)

        screen.fill((255, 255, 255))

        # Отрисовка кнопок выбора уровня
        for i, level_path in enumerate(level_paths):
            level_button_rect = pygame.Rect(100, 100 + i * 100, 200, 50)
            pygame.draw.rect(screen, (150, 150, 150), level_button_rect)
            level_text = pygame.font.Font(None, 36).render(f"Level {i + 1}", True, (0, 0, 0))
            level_text_rect = level_text.get_rect(center=level_button_rect.center)
            screen.blit(level_text, level_text_rect)

        pygame.display.flip()
        clock.tick(60)

    return selected_level
