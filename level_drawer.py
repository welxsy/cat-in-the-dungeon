import pygame

def draw_level(screen, walls_group, all_sprites):
    screen.fill((0, 0, 0))  # Очищаем экран перед отрисовкой уровня

    # Добавляем отрисовку всех спрайтов в группе all_sprites
    all_sprites.draw(screen)

    # Рисуем стены
    walls_group.draw(screen)

    pygame.display.flip()  # Обновляем экран
