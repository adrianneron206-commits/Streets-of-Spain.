from pathlib import Path

import pygame

from config import FPS, GAME_TITLE, SCREEN_HEIGHT, SCREEN_WIDTH
from levels.level_01.level import LEVEL_01_STAGE_BACKGROUNDS


MENU_OPTIONS = ("Iniciar partida", "Ajustes")
CHARACTERS = ("El Xokas", "Personaje 2", "Personaje 3")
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
CHARACTER_IMAGE_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "portraits"
    / "el_xokas.png"
)


def load_background(image_path: Path) -> tuple[pygame.Surface, pygame.Rect]:
    image = pygame.image.load(image_path).convert()
    scale = max(SCREEN_WIDTH / image.get_width(), SCREEN_HEIGHT / image.get_height())
    size = (
        round(image.get_width() * scale),
        round(image.get_height() * scale),
    )
    image = pygame.transform.smoothscale(image, size)
    return image, image.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))


def load_menu_background() -> tuple[pygame.Surface, pygame.Rect]:
    return load_background(MENU_BACKGROUND_PATH)


def load_stage_background() -> tuple[pygame.Surface, pygame.Rect]:
    image_path = LEVEL_01_STAGE_BACKGROUNDS[0]
    if image_path is None:
        raise ValueError("El nivel 1 no tiene un fondo para su primera etapa.")
    return load_background(image_path)


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(GAME_TITLE)
    clock = pygame.time.Clock()

    pygame.mixer.music.load(str(MENU_MUSIC_PATH))
    pygame.mixer.music.play(-1)

    background, background_rect = load_menu_background()
    stage_background, stage_background_rect = load_stage_background()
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

    character_title_font = pygame.font.SysFont("arial", 42, bold=True)
    character_font = pygame.font.SysFont("arial", 30, bold=True)
    placeholder_font = pygame.font.SysFont("arial", 20)
    instruction_font = pygame.font.SysFont("arial", 20, bold=True)
    card_width = 300
    card_height = 440
    card_gap = 32
    cards_width = len(CHARACTERS) * card_width + (len(CHARACTERS) - 1) * card_gap
    card_x = (SCREEN_WIDTH - cards_width) // 2
    character_card_rects = [
        pygame.Rect(
            card_x + index * (card_width + card_gap),
            150,
            card_width,
            card_height,
        )
        for index in range(len(CHARACTERS))
    ]
    portrait_rects = [
        card_rect.inflate(-40, -100).move(0, 10)
        for card_rect in character_card_rects
    ]
    character_images: list[pygame.Surface | None] = [None] * len(CHARACTERS)
    character_image = pygame.image.load(CHARACTER_IMAGE_PATH).convert_alpha()
    character_images[0] = pygame.transform.smoothscale(
        character_image,
        portrait_rects[0].size,
    )
    back_button_rect = pygame.Rect(28, 24, 130, 48)

    selected_option = 0
    selected_character = 0
    chosen_character = None
    current_screen = "main"
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if current_screen == "main":
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key in (pygame.K_UP, pygame.K_DOWN):
                        selected_option = 1 - selected_option
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        if selected_option == 0:
                            current_screen = "characters"
                            pygame.mixer.music.stop()
                elif current_screen == "characters":
                    if event.key == pygame.K_ESCAPE:
                        current_screen = "main"
                        pygame.mixer.music.play(-1)
                    elif event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                        direction = 1 if event.key == pygame.K_RIGHT else -1
                        selected_character = (
                            selected_character + direction
                        ) % len(CHARACTERS)
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        chosen_character = selected_character
                        current_screen = "map"
                elif event.key == pygame.K_ESCAPE:
                    current_screen = "characters"
            elif event.type == pygame.MOUSEMOTION:
                if current_screen == "main":
                    for index, option_rect in enumerate(option_rects):
                        if option_rect.collidepoint(event.pos):
                            selected_option = index
                elif current_screen == "characters":
                    for index, card_rect in enumerate(character_card_rects):
                        if card_rect.collidepoint(event.pos):
                            selected_character = index
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if current_screen == "main":
                    for index, option_rect in enumerate(option_rects):
                        if option_rect.collidepoint(event.pos):
                            selected_option = index
                            if index == 0:
                                current_screen = "characters"
                                pygame.mixer.music.stop()
                            break
                elif current_screen == "characters":
                    if back_button_rect.collidepoint(event.pos):
                        current_screen = "main"
                        pygame.mixer.music.play(-1)
                    else:
                        for index, card_rect in enumerate(character_card_rects):
                            if card_rect.collidepoint(event.pos):
                                selected_character = index
                                chosen_character = index
                                if getattr(event, "clicks", 1) >= 2:
                                    current_screen = "map"
                                break

        if current_screen == "main":
            screen.blit(background, background_rect)
            for index, (option, option_rect) in enumerate(
                zip(MENU_OPTIONS, option_rects)
            ):
                color = (
                    (255, 205, 65)
                    if index == selected_option
                    else (255, 255, 255)
                )
                shadow = font.render(option, True, (0, 0, 0))
                label = font.render(option, True, color)
                screen.blit(shadow, option_rect.move(3, 3))
                screen.blit(label, option_rect)
        elif current_screen == "characters":
            screen.fill((0, 0, 0))
            title = character_title_font.render(
                "ELIGE TU PERSONAJE", True, (255, 255, 255)
            )
            screen.blit(
                title,
                title.get_rect(center=(SCREEN_WIDTH // 2, 90)),
            )

            pygame.draw.rect(
                screen,
                (20, 20, 25),
                back_button_rect,
                border_radius=8,
            )
            back_label = font.render("Volver", True, (255, 255, 255))
            screen.blit(
                back_label,
                back_label.get_rect(center=back_button_rect.center),
            )

            for index, (
                character,
                card_rect,
                portrait_rect,
                character_image,
            ) in enumerate(
                zip(
                    CHARACTERS,
                    character_card_rects,
                    portrait_rects,
                    character_images,
                )
            ):
                card_surface = pygame.Surface(card_rect.size, pygame.SRCALPHA)
                card_surface.fill((0, 0, 0, 205))
                screen.blit(card_surface, card_rect.topleft)
                outline_color = (
                    (255, 205, 65)
                    if index == selected_character
                    else (210, 210, 210)
                )
                pygame.draw.rect(
                    screen,
                    outline_color,
                    card_rect,
                    width=4,
                    border_radius=12,
                )
                if character_image is None:
                    pygame.draw.rect(
                        screen,
                        (45, 45, 50),
                        portrait_rect,
                        border_radius=8,
                    )
                    placeholder = placeholder_font.render(
                        "Espacio para imagen", True, (200, 200, 200)
                    )
                    screen.blit(
                        placeholder,
                        placeholder.get_rect(center=portrait_rect.center),
                    )
                else:
                    screen.blit(character_image, portrait_rect)
                pygame.draw.rect(
                    screen,
                    (160, 160, 160),
                    portrait_rect,
                    width=2,
                    border_radius=8,
                )
                if index != 0:
                    name_label = character_font.render(
                        character, True, (255, 255, 255)
                    )
                    screen.blit(
                        name_label,
                        name_label.get_rect(
                            center=(card_rect.centerx, card_rect.bottom - 72)
                        ),
                    )
                if chosen_character == index:
                    chosen_label = placeholder_font.render(
                        "SELECCIONADO", True, (255, 205, 65)
                    )
                    screen.blit(
                        chosen_label,
                        chosen_label.get_rect(
                            center=(card_rect.centerx, card_rect.bottom - 34)
                        ),
                    )

            instructions = instruction_font.render(
                "Flechas: cambiar  |  Enter/Espacio o doble clic: ir al mapa  |  Esc: volver",
                True,
                (255, 255, 255),
            )
            screen.blit(
                instructions,
                instructions.get_rect(
                    center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30)
                ),
            )
        else:
            screen.blit(stage_background, stage_background_rect)
            stage_title = font.render(
                "Nivel 1 - Etapa 1", True, (255, 255, 255)
            )
            stage_title_shadow = font.render(
                "Nivel 1 - Etapa 1", True, (0, 0, 0)
            )
            title_rect = stage_title.get_rect(topleft=(24, 20))
            screen.blit(stage_title_shadow, title_rect.move(2, 2))
            screen.blit(stage_title, title_rect)
            return_hint = placeholder_font.render(
                "Esc: volver a personajes", True, (255, 255, 255)
            )
            screen.blit(
                return_hint,
                return_hint.get_rect(
                    bottomright=(SCREEN_WIDTH - 20, SCREEN_HEIGHT - 18)
                ),
            )

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
