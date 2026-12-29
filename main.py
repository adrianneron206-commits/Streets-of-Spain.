from pathlib import Path

import pygame

from config import FPS, GAME_TITLE, SCREEN_HEIGHT, SCREEN_WIDTH


MENU_OPTIONS = ("Iniciar partida", "Ajustes")
MENU_BACKGROUND_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "menus"
    / "menu_background.png"
)
MENU_MUSIC_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "sounds"
    / "music"
    / "menu_music.mp3"
)


def load_menu_background() -> tuple[pygame.Surface, pygame.Rect]:
    image = pygame.image.load(MENU_BACKGROUND_PATH).convert()
    scale = max(SCREEN_WIDTH / image.get_width(), SCREEN_HEIGHT / image.get_height())
    size = (
        round(image.get_width() * scale),
        round(image.get_height() * scale),
    )
    image = pygame.transform.smoothscale(image, size)
    return image, image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(GAME_TITLE)
    clock = pygame.time.Clock()

    pygame.mixer.music.load(str(MENU_MUSIC_PATH))
    pygame.mixer.music.play(-1)

    background, background_rect = load_menu_background()
    font = pygame.font.SysFont("arial", 32, bold=True)
    gap = 80
    option_rects = []
    total_width = sum(font.size(option)[0] for option in MENU_OPTIONS) + gap
    option_x = (SCREEN_WIDTH - total_width) // 2

    for option in MENU_OPTIONS:
        option_rect = font.render(option, True, (255, 255, 255)).get_rect()
        option_rect.midbottom = (
            option_x + option_rect.width // 2,
            SCREEN_HEIGHT - 36,
        )
        option_rects.append(option_rect)
        option_x += option_rect.width + gap

    selected_option = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key in (pygame.K_UP, pygame.K_DOWN):
                    selected_option = 1 - selected_option
                elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    if selected_option == 0:
                        pygame.mixer.music.stop()
            elif event.type == pygame.MOUSEMOTION:
                for index, option_rect in enumerate(option_rects):
                    if option_rect.collidepoint(event.pos):
                        selected_option = index
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for index, option_rect in enumerate(option_rects):
                    if option_rect.collidepoint(event.pos):
                        selected_option = index
                        if index == 0:
                            pygame.mixer.music.stop()
                        break

        screen.blit(background, background_rect)

        for index, (option, option_rect) in enumerate(
            zip(MENU_OPTIONS, option_rects)
        ):
            color = (255, 205, 65) if index == selected_option else (255, 255, 255)
            shadow = font.render(option, True, (0, 0, 0))
            label = font.render(option, True, color)
            screen.blit(shadow, option_rect.move(3, 3))
            screen.blit(label, option_rect)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
