import math
import random
from pathlib import Path

import pygame

from config import FPS, GAME_TITLE, SCREEN_HEIGHT, SCREEN_WIDTH
from levels.level_01.enemies import (
    LEVEL_01_STAGE_ENEMY_CONFIGS,
    PLAYER_SPAWN_REFERENCE_X,
)
from levels.level_01.level import LEVEL_01_STAGE_BACKGROUNDS
from src.enemies import EnemyManager
from src.ui.health_bar import HealthBar
from src.world import LevelManager, StageDefinition


MENU_OPTIONS = ("Iniciar partida", "Ajustes")
CHARACTERS = ("El Xokas", "Personaje 2", "Personaje 3")
MENU_BACKGROUND_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "menus"
    / "menu_background.png"
)
GAME_OVER_IMAGE_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "menus"
    / "game_over.png"
)
MENU_MUSIC_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "sounds"
    / "music"
    / "menu_music.mp3"
)
PLAYER_WALK_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "walk"
    / "el_xokas_walk.png"
)
PLAYER_WALK_LEFT_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "walk"
    / "el_xokas_walk_left.png"
)
PLAYER_DAMAGE_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "damage"
    / "el_xokas_damage.png"
)
PLAYER_DEATH_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "death"
    / "el_xokas_death.png"
)
ENEMY_01_IDLE_LEFT_IMAGE_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "enemies"
    / "enemy_01"
    / "enemy_01_idle_left.png"
)
ENEMY_01_IDLE_RIGHT_IMAGE_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "enemies"
    / "enemy_01"
    / "enemy_01_idle_right.png"
)
PLAYER_PUNCH_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "attack"
    / "el_xokas_punch.png"
)
PLAYER_SECOND_PUNCH_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "attack"
    / "el_xokas_punch_2.png"
)
PLAYER_THIRD_PUNCH_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "attack"
    / "el_xokas_punch_3.png"
)
PLAYER_FOURTH_PUNCH_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "attack"
    / "el_xokas_punch_4.png"
)
ENEMY_01_BASIC_IMAGE_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "enemies"
    / "enemy_01"
    / "enemy_01_basic.png"
)
ENEMY_01_WALK_LEFT_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "enemies"
    / "enemy_01"
    / "enemy_01_walk.png"
)
ENEMY_01_WALK_RIGHT_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "enemies"
    / "enemy_01"
    / "enemy_01_walk_right.png"
)
ENEMY_01_ATTACK_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "enemies"
    / "enemy_01"
    / "enemy_01_attacks.png"
)
ENEMY_01_HIT_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "enemies"
    / "enemy_01"
    / "enemy_01_hit.png"
)
ENEMY_01_DEATH_SHEET_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "enemies"
    / "enemy_01"
    / "enemy_01_death.png"
)
CHARACTER_IMAGE_PATH = (
    Path(__file__).resolve().parent
    / "assets"
    / "images"
    / "player"
    / "portraits"
    / "el_xokas.png"
)
WALK_FRAME_COUNT = 5
ENEMY_WALK_FRAME_COUNT = 8
ENEMY_ATTACK_FRAME_COUNT = 5
ENEMY_ATTACK_ROW_COUNT = 2
ENEMY_HIT_FRAME_COUNT = 8
ENEMY_01_HIT_FRAME_X_BOUNDS = (0, 116, 226, 339, 450, 558, 657, 764, 877)
WALK_ANIMATION_FPS = 10
ENEMY_WALK_ANIMATION_FPS = 10
ENEMY_ATTACK_ANIMATION_FPS = 10
ENEMY_HIT_ANIMATION_FPS = 10
ENEMY_DEATH_FRAME_COUNT = 8
ENEMY_DEATH_ANIMATION_FPS = ENEMY_HIT_ANIMATION_FPS
ENEMY_ATTACK_HIT_FRAME = 2
PLAYER_DAMAGE_FRAME_COUNT = 8
PLAYER_DAMAGE_ANIMATION_FPS = 10
PLAYER_DEATH_FRAME_COUNT = 8
PLAYER_DEATH_ANIMATION_FPS = 10
GAME_OVER_COUNTDOWN_START = 9
GAME_OVER_COUNTDOWN_INTERVAL = 1.0
GAME_OVER_COUNTER_SOURCE_RECT = (724, 495, 38, 38)
PUNCH_ANIMATION_FPS = 10
PLAYER_PUNCH_HIT_FRAME = 2
PLAYER_SPEED = 150
PLAYER_SCALE = 1.15
ENEMY_SPEED = 90
ENEMY_ATTACK_COOLDOWN = (0.6, 1.1)
ACTOR_COLLISION_OVERLAP = 16
ENEMY_BEHAVIORS = ("approach", "dodge", "feint")
ENEMY_BEHAVIOR_DURATION = (1.2, 2.6)
ENEMY_LANE_CHANGE_SPEED = 120
ENEMY_RETREAT_SPEED = 90
LANE_POSITIONS = {
    1: SCREEN_HEIGHT - 20,
    2: SCREEN_HEIGHT - 125,
}
LANE_CHANGE_SPEED = 120


def choose_enemy_behavior() -> str:
    return random.choice(ENEMY_BEHAVIORS)


def move_toward_lane(
    current_lane: float,
    target_lane: int,
    speed: float,
    delta_time: float,
) -> float:
    if current_lane < target_lane:
        return min(target_lane, current_lane + speed * delta_time)
    return max(target_lane, current_lane - speed * delta_time)


def choose_enemy_attack_sequence() -> tuple[int, ...]:
    if random.random() < 0.5:
        return (random.randrange(ENEMY_ATTACK_ROW_COUNT),)
    return tuple(random.sample(range(ENEMY_ATTACK_ROW_COUNT), ENEMY_ATTACK_ROW_COUNT))


def stop_before_horizontal_collision(
    current_x: float,
    next_x: float,
    actor_width: int,
    obstacle_x: float,
    obstacle_width: int,
    overlap: int = 0,
) -> float:
    overlap = min(overlap, (actor_width - 1) // 2, (obstacle_width - 1) // 2)
    if next_x > current_x:
        if (
            current_x + actor_width <= obstacle_x
            and next_x + actor_width > obstacle_x
        ):
            return obstacle_x - actor_width + overlap
        if (
            current_x < obstacle_x
            and current_x + actor_width > obstacle_x
        ):
            return current_x
    elif next_x < current_x:
        obstacle_right = obstacle_x + obstacle_width
        if current_x >= obstacle_right and next_x < obstacle_right:
            return obstacle_right - overlap
        if (
            current_x < obstacle_right
            and current_x + actor_width > obstacle_right
        ):
            return current_x
    return next_x


def actors_are_in_contact(
    horizontal_distance: float,
    actor_width: int,
    obstacle_width: int,
    overlap: int,
) -> bool:
    contact_distance = max(
        0.0,
        (actor_width + obstacle_width) / 2 - overlap,
    )
    return abs(horizontal_distance) <= contact_distance


def player_punch_hits_enemy(
    punch_hitbox: pygame.Rect,
    enemy_hitbox: pygame.Rect,
    player_center_x: float,
    facing_left: bool,
) -> bool:
    if not punch_hitbox.colliderect(enemy_hitbox):
        return False
    if facing_left:
        return enemy_hitbox.centerx < player_center_x
    return enemy_hitbox.centerx > player_center_x


def enemy_attack_hits_player(
    enemy_x: float,
    enemy_lane_bottom: float,
    player_hitbox_x: float,
    player_lane_bottom: int,
    enemy_width: int,
    player_width: int,
) -> bool:
    if round(enemy_lane_bottom) != player_lane_bottom:
        return False
    horizontal_distance = (
        player_hitbox_x
        + player_width / 2
        - enemy_x
        - enemy_width / 2
    )
    return actors_are_in_contact(
        horizontal_distance,
        player_width,
        enemy_width,
        ACTOR_COLLISION_OVERLAP,
    )


def advance_game_over_countdown(
    countdown: int,
    elapsed: float,
    delta_time: float,
) -> tuple[int, float, bool]:
    elapsed += delta_time
    while elapsed >= GAME_OVER_COUNTDOWN_INTERVAL:
        if countdown == 0:
            return countdown, elapsed - GAME_OVER_COUNTDOWN_INTERVAL, True
        countdown -= 1
        elapsed -= GAME_OVER_COUNTDOWN_INTERVAL
    return countdown, elapsed, False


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


def load_stage_background(image_path: Path) -> tuple[pygame.Surface, pygame.Rect]:
    background, background_rect = load_background(image_path)
    background_rect.left = 0
    return background, background_rect


def draw_exit_indicator(
    screen: pygame.Surface,
    world_x: float,
    camera_x: float,
    animation_time: float,
    font: pygame.font.Font,
) -> None:
    screen_x = round(world_x - camera_x + math.sin(animation_time * 5) * 5)
    arrow_y = SCREEN_HEIGHT - 210
    color = (255, 205, 65)
    label = font.render("GO", True, color)
    screen.blit(
        label,
        label.get_rect(center=(screen_x - 8, arrow_y - 18)),
    )
    pygame.draw.rect(
        screen,
        color,
        pygame.Rect(screen_x - 42, arrow_y + 7, 28, 7),
        border_radius=3,
    )
    pygame.draw.polygon(
        screen,
        color,
        (
            (screen_x - 16, arrow_y),
            (screen_x + 2, arrow_y + 10),
            (screen_x - 16, arrow_y + 21),
        ),
    )


def remove_connected_background(
    image: pygame.Surface,
    background_color: tuple[int, int, int],
    tolerance: int = 16,
) -> None:
    width, height = image.get_size()
    visited = bytearray(width * height)
    pending: list[int] = []

    def enqueue(x: int, y: int) -> None:
        index = y * width + x
        if not visited[index]:
            visited[index] = 1
            pending.append(index)

    for x in range(width):
        enqueue(x, 0)
        enqueue(x, height - 1)
    for y in range(height):
        enqueue(0, y)
        enqueue(width - 1, y)

    image.lock()
    try:
        while pending:
            index = pending.pop()
            x = index % width
            y = index // width
            color = image.get_at((x, y))
            if max(
                abs(color[channel] - background_color[channel])
                for channel in range(3)
            ) > tolerance:
                continue

            image.set_at((x, y), (*color[:3], 0))
            if x > 0:
                enqueue(x - 1, y)
            if x + 1 < width:
                enqueue(x + 1, y)
            if y > 0:
                enqueue(x, y - 1)
            if y + 1 < height:
                enqueue(x, y + 1)
    finally:
        image.unlock()


def remove_light_pixels_from_legs(image: pygame.Surface) -> None:
    leg_top = round(image.get_height() * 0.6)
    image.lock()
    try:
        for y in range(leg_top, image.get_height()):
            for x in range(image.get_width()):
                color = image.get_at((x, y))
                if (
                    color.a > 0
                    and min(color[:3]) >= 220
                    and max(color[:3]) - min(color[:3]) <= 32
                ):
                    image.set_at((x, y), (*color[:3], 0))
    finally:
        image.unlock()


def load_walk_frames(
    image_path: Path = PLAYER_WALK_SHEET_PATH,
    output_size: tuple[int, int] | None = None,
    character_height: int | None = None,
    frame_count: int = WALK_FRAME_COUNT,
    row_count: int = 1,
    row_index: int = 0,
    expand_width: bool = False,
    align_right: bool = False,
    background_color: tuple[int, int, int] | None = None,
    frame_x_bounds: tuple[int, ...] | None = None,
    scale_frames_uniformly: bool = False,
) -> list[pygame.Surface]:
    sheet = pygame.image.load(image_path).convert_alpha()
    if background_color is not None:
        remove_connected_background(sheet, background_color)
    if frame_count < 1 or row_count < 1 or not 0 <= row_index < row_count:
        raise ValueError("El spritesheet debe tener filas y fotogramas válidos.")
    if frame_x_bounds is None:
        frame_x_bounds = tuple(
            round(index * sheet.get_width() / frame_count)
            for index in range(frame_count + 1)
        )
    elif (
        len(frame_x_bounds) != frame_count + 1
        or frame_x_bounds[0] != 0
        or frame_x_bounds[-1] != sheet.get_width()
        or any(
            start >= end
            for start, end in zip(frame_x_bounds, frame_x_bounds[1:])
        )
    ):
        raise ValueError("Los límites de fotogramas del spritesheet no son válidos.")
    row_top = round(row_index * sheet.get_height() / row_count)
    row_bottom = round((row_index + 1) * sheet.get_height() / row_count)
    frame_height = row_bottom - row_top
    frame_width = max(
        right - left
        for left, right in zip(frame_x_bounds, frame_x_bounds[1:])
    )
    if output_size is None:
        output_size = (
            round(frame_width * PLAYER_SCALE),
            round(frame_height * PLAYER_SCALE),
        )
    source_frames = []

    for index in range(frame_count):
        left = frame_x_bounds[index]
        right = frame_x_bounds[index + 1]
        frame = sheet.subsurface(
            pygame.Rect(left, row_top, right - left, frame_height)
        ).copy()
        bounds = frame.get_bounding_rect()
        if bounds.width == 0 or bounds.height == 0:
            raise ValueError(f"El fotograma {index + 1} de {image_path} está vacío.")
        source_frames.append(frame.subsurface(bounds).copy())

    if character_height is None:
        character_height = min(
            output_size[1],
            round(max(frame.get_height() for frame in source_frames) * PLAYER_SCALE),
        )
    shared_scale = (
        character_height
        / max(frame.get_height() for frame in source_frames)
        if scale_frames_uniformly
        else None
    )
    if expand_width:
        required_width = max(
            round(
                frame.get_width()
                * (
                    shared_scale
                    if shared_scale is not None
                    else character_height / frame.get_height()
                )
            )
            for frame in source_frames
        )
        output_size = (max(output_size[0], required_width), output_size[1])

    frames = []
    for source_frame in source_frames:
        scale = (
            shared_scale
            if shared_scale is not None
            else character_height / source_frame.get_height()
        )
        frame_size = (
            round(source_frame.get_width() * scale),
            round(source_frame.get_height() * scale),
        )
        if frame_size[0] > output_size[0]:
            scale = output_size[0] / source_frame.get_width()
            frame_size = (
                output_size[0],
                round(source_frame.get_height() * scale),
            )
        frame = pygame.transform.scale(source_frame, frame_size)
        canvas = pygame.Surface(output_size, pygame.SRCALPHA)
        canvas.blit(
            frame,
            (
                (
                    output_size[0] - frame_size[0]
                    if align_right
                    else (output_size[0] - frame_size[0]) // 2
                ),
                output_size[1] - frame_size[1],
            ),
        )
        frames.append(canvas)

    return frames


def is_punch_key(event: pygame.event.Event) -> bool:
    key_character = getattr(event, "unicode", "").lower()
    # SDL may report the physical Ñ key as semicolon without Unicode.
    return key_character == "ñ" or (
        event.key == pygame.K_SEMICOLON
        and key_character in ("", "\ufffd")
    )


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(GAME_TITLE)
    clock = pygame.time.Clock()
    health_bar = HealthBar(20, 86)

    pygame.mixer.music.load(str(MENU_MUSIC_PATH))
    pygame.mixer.music.play(-1)

    background, background_rect = load_menu_background()
    game_over_image = pygame.image.load(GAME_OVER_IMAGE_PATH).convert()
    game_over_counter_source_rect = pygame.Rect(
        GAME_OVER_COUNTER_SOURCE_RECT
    )
    pygame.draw.rect(
        game_over_image,
        (0, 0, 0),
        game_over_counter_source_rect,
    )
    game_over_counter_center = (
        round(
            game_over_counter_source_rect.centerx
            * SCREEN_WIDTH
            / game_over_image.get_width()
        ),
        round(
            game_over_counter_source_rect.centery
            * SCREEN_HEIGHT
            / game_over_image.get_height()
        ),
    )
    game_over_background = pygame.transform.smoothscale(
        game_over_image,
        (SCREEN_WIDTH, SCREEN_HEIGHT),
    )
    if len(LEVEL_01_STAGE_BACKGROUNDS) != len(LEVEL_01_STAGE_ENEMY_CONFIGS):
        raise ValueError("Faltan datos de enemigos para alguna etapa del nivel.")
    stage_definitions = []
    for stage_index, (background_path, enemy_config) in enumerate(
        zip(LEVEL_01_STAGE_BACKGROUNDS, LEVEL_01_STAGE_ENEMY_CONFIGS)
    ):
        if background_path is None:
            if any(
                path is not None
                for path in LEVEL_01_STAGE_BACKGROUNDS[stage_index + 1 :]
            ):
                raise ValueError("Las etapas del nivel deben estar en orden.")
            break
        if enemy_config is None:
            raise ValueError(
                f"La etapa {stage_index + 1} no tiene encuentros configurados."
            )
        stage_background, stage_rect = load_stage_background(background_path)
        spawn_points, encounters, reference_width = enemy_config
        stage_definitions.append(
            StageDefinition(
                f"Etapa {stage_index + 1}",
                stage_background,
                stage_rect.top,
                spawn_points,
                encounters,
                reference_width,
            )
        )
    level_manager = LevelManager(tuple(stage_definitions))
    walk_frames = load_walk_frames()
    player_collision_bounds = walk_frames[0].get_bounding_rect()
    for frame in walk_frames[1:]:
        player_collision_bounds.union_ip(frame.get_bounding_rect())
    walk_frames_left = load_walk_frames(
        PLAYER_WALK_LEFT_SHEET_PATH,
        walk_frames[0].get_size(),
        walk_frames[0].get_bounding_rect().height,
    )
    player_damage_frames_left = load_walk_frames(
        PLAYER_DAMAGE_SHEET_PATH,
        walk_frames[0].get_size(),
        walk_frames[0].get_bounding_rect().height,
        frame_count=PLAYER_DAMAGE_FRAME_COUNT,
        expand_width=True,
        background_color=(255, 255, 255),
        scale_frames_uniformly=True,
    )
    player_damage_frames_right = [
        pygame.transform.flip(frame, True, False)
        for frame in player_damage_frames_left
    ]
    player_death_frames_left = load_walk_frames(
        PLAYER_DEATH_SHEET_PATH,
        walk_frames[0].get_size(),
        walk_frames[0].get_bounding_rect().height,
        frame_count=PLAYER_DEATH_FRAME_COUNT,
        expand_width=True,
        background_color=(255, 255, 255),
        scale_frames_uniformly=True,
    )
    player_death_frames_right = [
        pygame.transform.flip(frame, True, False)
        for frame in player_death_frames_left
    ]
    for frame in walk_frames_left:
        player_collision_bounds.union_ip(frame.get_bounding_rect())
    punch_frames = load_walk_frames(
        PLAYER_PUNCH_SHEET_PATH,
        walk_frames[0].get_size(),
        walk_frames[0].get_bounding_rect().height,
        expand_width=True,
    )
    second_punch_frames = load_walk_frames(
        PLAYER_SECOND_PUNCH_SHEET_PATH,
        walk_frames[0].get_size(),
        walk_frames[0].get_bounding_rect().height,
        expand_width=True,
    )
    third_punch_frames = load_walk_frames(
        PLAYER_THIRD_PUNCH_SHEET_PATH,
        walk_frames[0].get_size(),
        walk_frames[0].get_bounding_rect().height,
        expand_width=True,
    )
    fourth_punch_frames = load_walk_frames(
        PLAYER_FOURTH_PUNCH_SHEET_PATH,
        walk_frames[0].get_size(),
        walk_frames[0].get_bounding_rect().height,
        expand_width=True,
    )
    punch_frames_left = [
        pygame.transform.flip(frame, True, False) for frame in punch_frames
    ]
    second_punch_frames_left = [
        pygame.transform.flip(frame, True, False)
        for frame in second_punch_frames
    ]
    third_punch_frames_left = [
        pygame.transform.flip(frame, True, False)
        for frame in third_punch_frames
    ]
    fourth_punch_frames_left = [
        pygame.transform.flip(frame, True, False)
        for frame in fourth_punch_frames
    ]
    punch_animations: dict[
        str, tuple[list[pygame.Surface], list[pygame.Surface]]
    ] = {
        "normal": (punch_frames, punch_frames_left),
        "second": (second_punch_frames, second_punch_frames_left),
        "third": (third_punch_frames, third_punch_frames_left),
        "fourth": (fourth_punch_frames, fourth_punch_frames_left),
    }
    player_rect = walk_frames[0].get_rect()
    enemy_image = pygame.image.load(ENEMY_01_BASIC_IMAGE_PATH).convert_alpha()
    enemy_bounds = enemy_image.get_bounding_rect()
    if enemy_bounds.width == 0 or enemy_bounds.height == 0:
        raise ValueError(
            f"La imagen de enemigo está vacía: {ENEMY_01_BASIC_IMAGE_PATH}"
        )
    enemy_image = enemy_image.subsurface(enemy_bounds).copy()
    enemy_height = walk_frames[0].get_bounding_rect().height
    enemy_width = round(
        enemy_image.get_width() * enemy_height / enemy_image.get_height()
    )
    enemy_image = pygame.transform.scale(
        enemy_image,
        (enemy_width, enemy_height),
    )
    enemy_idle_left_frames = load_walk_frames(
        ENEMY_01_IDLE_LEFT_IMAGE_PATH,
        enemy_image.get_size(),
        enemy_height,
        frame_count=1,
    )
    enemy_idle_right_frames = load_walk_frames(
        ENEMY_01_IDLE_RIGHT_IMAGE_PATH,
        enemy_image.get_size(),
        enemy_height,
        frame_count=1,
    )
    enemy_walk_left_frames = load_walk_frames(
        ENEMY_01_WALK_LEFT_SHEET_PATH,
        enemy_image.get_size(),
        enemy_height,
        frame_count=ENEMY_WALK_FRAME_COUNT,
    )
    enemy_walk_right_frames = load_walk_frames(
        ENEMY_01_WALK_RIGHT_SHEET_PATH,
        enemy_image.get_size(),
        enemy_height,
        frame_count=ENEMY_WALK_FRAME_COUNT,
    )
    enemy_attack_left_frames: list[list[pygame.Surface]] = []
    enemy_attack_right_frames: list[list[pygame.Surface]] = []
    for row_index in range(ENEMY_ATTACK_ROW_COUNT):
        attack_frames = load_walk_frames(
            ENEMY_01_ATTACK_SHEET_PATH,
            enemy_image.get_size(),
            enemy_height,
            frame_count=ENEMY_ATTACK_FRAME_COUNT,
            row_count=ENEMY_ATTACK_ROW_COUNT,
            row_index=row_index,
            expand_width=True,
            align_right=True,
        )
        enemy_attack_left_frames.append(attack_frames)
        enemy_attack_right_frames.append(
            [pygame.transform.flip(frame, True, False) for frame in attack_frames]
        )
    enemy_hit_left_frames = load_walk_frames(
        ENEMY_01_HIT_SHEET_PATH,
        enemy_image.get_size(),
        enemy_height,
        frame_count=ENEMY_HIT_FRAME_COUNT,
        expand_width=True,
        align_right=True,
        background_color=(255, 255, 255),
        frame_x_bounds=ENEMY_01_HIT_FRAME_X_BOUNDS,
    )
    for frame in enemy_hit_left_frames:
        remove_light_pixels_from_legs(frame)
    enemy_hit_right_frames = [
        pygame.transform.flip(frame, True, False)
        for frame in enemy_hit_left_frames
    ]
    enemy_death_left_frames = load_walk_frames(
        ENEMY_01_DEATH_SHEET_PATH,
        enemy_image.get_size(),
        enemy_height,
        frame_count=ENEMY_DEATH_FRAME_COUNT,
        expand_width=True,
        align_right=True,
        background_color=(255, 255, 255),
        scale_frames_uniformly=True,
    )
    enemy_death_right_frames = [
        pygame.transform.flip(frame, True, False)
        for frame in enemy_death_left_frames
    ]
    player_spawn_x = max(
        0,
        round(
            level_manager.stages[0].background.get_width()
            * PLAYER_SPAWN_REFERENCE_X
            / level_manager.stages[0].reference_width
            - player_rect.width / 2
        ),
    )
    player_rect.bottomleft = (player_spawn_x, SCREEN_HEIGHT - 20)
    player_x = float(player_spawn_x)
    current_lane = 1
    player_lane_y = float(LANE_POSITIONS[current_lane])
    target_lane_y = player_lane_y
    camera_x = 0.0
    walk_animation_time = 0.0
    movement_direction = 0
    facing_left = False
    player_damage_animation_time: float | None = None
    player_damage_facing_left = False
    player_death_animation_time: float | None = None
    player_death_facing_left = False
    punch_animation_time: float | None = None
    punch_animation_type: str | None = None
    punch_hit_applied = False
    queued_punch_animations: list[str] = []
    punch_key_down = False
    punch_key_code: int | None = None
    enemy_manager = EnemyManager()
    spawn_managers = [
        level_manager.create_spawn_manager(
            stage_index,
            enemy_width=enemy_width,
            player_width=player_collision_bounds.width,
            lane_positions=LANE_POSITIONS,
        )
        for stage_index in range(level_manager.stage_count)
    ]
    current_stage_index = 0
    go_indicator_time = 0.0
    go_indicator_font = pygame.font.SysFont("arial", 30, bold=True)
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
    game_over_countdown_font = pygame.font.SysFont(
        "consolas",
        30,
        bold=True,
    )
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
    game_over_countdown = GAME_OVER_COUNTDOWN_START
    game_over_countdown_elapsed = 0.0

    def reset_map_state() -> None:
        nonlocal camera_x
        nonlocal current_lane
        nonlocal current_stage_index
        nonlocal facing_left
        nonlocal game_over_countdown
        nonlocal game_over_countdown_elapsed
        nonlocal movement_direction
        nonlocal player_damage_animation_time
        nonlocal player_damage_facing_left
        nonlocal player_death_animation_time
        nonlocal player_death_facing_left
        nonlocal player_lane_y
        nonlocal player_x
        nonlocal punch_animation_time
        nonlocal punch_animation_type
        nonlocal punch_hit_applied
        nonlocal punch_key_code
        nonlocal punch_key_down
        nonlocal target_lane_y
        nonlocal walk_animation_time

        movement_direction = 0
        player_damage_animation_time = None
        player_damage_facing_left = False
        player_death_animation_time = None
        player_death_facing_left = False
        punch_animation_time = None
        punch_animation_type = None
        punch_hit_applied = False
        queued_punch_animations.clear()
        punch_key_down = False
        punch_key_code = None
        enemy_manager.reset()
        for stage_spawn_manager in spawn_managers:
            stage_spawn_manager.reset()
        health_bar.reset()
        facing_left = False
        current_lane = 1
        player_lane_y = float(LANE_POSITIONS[current_lane])
        target_lane_y = player_lane_y
        walk_animation_time = 0.0
        player_x = float(player_spawn_x)
        camera_x = 0.0
        player_rect.bottomleft = (player_spawn_x, SCREEN_HEIGHT - 20)
        current_stage_index = 0
        game_over_countdown = GAME_OVER_COUNTDOWN_START
        game_over_countdown_elapsed = 0.0

    while running:
        delta_time = clock.tick(FPS) / 1000
        go_indicator_time += delta_time
        health_bar.update(delta_time)
        if current_screen == "game_over":
            (
                game_over_countdown,
                game_over_countdown_elapsed,
                countdown_finished,
            ) = advance_game_over_countdown(
                game_over_countdown,
                game_over_countdown_elapsed,
                delta_time,
            )
            if countdown_finished:
                reset_map_state()
                current_screen = "map"
        elif player_death_animation_time is not None:
            player_death_animation_time = min(
                player_death_animation_time + delta_time,
                PLAYER_DEATH_FRAME_COUNT / PLAYER_DEATH_ANIMATION_FPS,
            )
            if player_death_animation_time >= (
                PLAYER_DEATH_FRAME_COUNT / PLAYER_DEATH_ANIMATION_FPS
            ):
                current_screen = "game_over"
                game_over_countdown = GAME_OVER_COUNTDOWN_START
                game_over_countdown_elapsed = 0.0
        elif player_damage_animation_time is not None:
            player_damage_animation_time += delta_time
            if player_damage_animation_time >= (
                PLAYER_DAMAGE_FRAME_COUNT / PLAYER_DAMAGE_ANIMATION_FPS
            ):
                player_damage_animation_time = None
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
                elif current_screen == "map":
                    if event.key == pygame.K_ESCAPE:
                        current_screen = "characters"
                        reset_map_state()
                    elif (
                        chosen_character == 0
                        and player_damage_animation_time is None
                        and player_death_animation_time is None
                    ):
                        if is_punch_key(event):
                            if not punch_key_down:
                                punch_key_down = True
                                punch_key_code = event.key
                                if punch_animation_time is None:
                                    punch_animation_time = 0.0
                                    punch_animation_type = "normal"
                                    punch_hit_applied = False
                                    queued_punch_animations.clear()
                                else:
                                    assert punch_animation_type is not None
                                    last_animation = (
                                        queued_punch_animations[-1]
                                        if queued_punch_animations
                                        else punch_animation_type
                                    )
                                    next_animation = {
                                        "normal": "second",
                                        "second": "third",
                                        "third": "fourth",
                                    }.get(last_animation)
                                    if next_animation is not None:
                                        queued_punch_animations.append(
                                            next_animation
                                        )
                        elif event.key in (pygame.K_d, pygame.K_RIGHT):
                            movement_direction = 1
                            facing_left = False
                        elif event.key in (pygame.K_a, pygame.K_LEFT):
                            movement_direction = -1
                            facing_left = True
                        elif event.key == pygame.K_w:
                            current_lane = 2
                            target_lane_y = float(LANE_POSITIONS[current_lane])
                        elif event.key == pygame.K_s:
                            current_lane = 1
                            target_lane_y = float(LANE_POSITIONS[current_lane])
                elif current_screen == "game_over":
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                        reset_map_state()
                        current_screen = "map"
            elif event.type == pygame.KEYUP:
                if punch_key_down and event.key == punch_key_code:
                    punch_key_down = False
                    punch_key_code = None
                if (
                    event.key in (pygame.K_d, pygame.K_RIGHT)
                    and movement_direction == 1
                ):
                    movement_direction = 0
                elif (
                    event.key in (pygame.K_a, pygame.K_LEFT)
                    and movement_direction == -1
                ):
                    movement_direction = 0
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
        elif current_screen == "game_over":
            screen.blit(game_over_background, (0, 0))
            countdown_label = game_over_countdown_font.render(
                str(game_over_countdown),
                False,
                (255, 255, 255),
            )
            screen.blit(
                countdown_label,
                countdown_label.get_rect(center=game_over_counter_center),
            )
        else:
            punch_frame_index = None
            punch_frames_for_display = punch_animations["normal"]
            if chosen_character == 0:
                if punch_animation_time is not None:
                    assert punch_animation_type is not None
                    punch_frames_for_display = punch_animations[
                        punch_animation_type
                    ]
                    punch_frame_index = min(
                        int(punch_animation_time * PUNCH_ANIMATION_FPS),
                        len(punch_frames_for_display[0]) - 1,
                    )
                    punch_animation_time += delta_time
                    if (
                        not punch_hit_applied
                        and punch_frame_index >= PLAYER_PUNCH_HIT_FRAME
                    ):
                        punch_image = punch_frames_for_display[
                            int(facing_left)
                        ][PLAYER_PUNCH_HIT_FRAME]
                        punch_rect = punch_image.get_rect()
                        punch_rect.midbottom = (
                            round(player_x + player_rect.width / 2),
                            round(player_lane_y),
                        )
                        punch_hitbox = punch_image.get_bounding_rect().move(
                            punch_rect.topleft
                        )
                        player_center_x = (
                            player_x
                            + player_collision_bounds.left
                            + player_collision_bounds.width / 2
                        )
                        for enemy in enemy_manager.enemies:
                            if enemy.health <= 0:
                                continue
                            enemy_rect = enemy_image.get_rect(
                                topleft=(round(enemy.x), 0)
                            )
                            enemy_rect.bottom = round(enemy.lane_bottom)
                            if player_punch_hits_enemy(
                                punch_hitbox,
                                enemy_rect,
                                player_center_x,
                                facing_left,
                            ):
                                enemy.hit_facing_left = (
                                    player_center_x < enemy_rect.centerx
                                )
                                enemy.take_punch()
                        punch_hit_applied = True
                    if punch_animation_time >= (
                        len(punch_frames_for_display[0]) / PUNCH_ANIMATION_FPS
                    ):
                        if queued_punch_animations:
                            punch_animation_type = (
                                queued_punch_animations.pop(0)
                            )
                            punch_animation_time = 0.0
                            punch_hit_applied = False
                        else:
                            punch_animation_time = None
                            punch_animation_type = None
                            punch_hit_applied = False

                if punch_frame_index is None:
                    active_spawn_manager = spawn_managers[current_stage_index]
                    exit_unlocked = level_manager.can_exit_stage(
                        current_stage_index,
                        active_spawn_manager,
                        enemy_manager,
                    )
                    max_player_x = level_manager.world_width - player_rect.width
                    if (
                        current_stage_index + 1 < level_manager.stage_count
                        and not exit_unlocked
                    ):
                        max_player_x = min(
                            max_player_x,
                            level_manager.stage_end(current_stage_index)
                            - player_rect.width,
                        )
                    next_player_x = max(
                        0,
                        min(
                            max_player_x,
                            player_x
                            + movement_direction * PLAYER_SPEED * delta_time,
                        ),
                    )
                    if player_lane_y < target_lane_y:
                        player_lane_y = min(
                            target_lane_y,
                            player_lane_y + LANE_CHANGE_SPEED * delta_time,
                        )
                    elif player_lane_y > target_lane_y:
                        player_lane_y = max(
                            target_lane_y,
                            player_lane_y - LANE_CHANGE_SPEED * delta_time,
                        )
                    lane_movement = player_lane_y != target_lane_y
                    for enemy in enemy_manager.enemies:
                        if (
                            enemy.health > 0
                            and round(enemy.lane_bottom) == round(player_lane_y)
                        ):
                            next_player_collision_x = (
                                stop_before_horizontal_collision(
                                    player_x + player_collision_bounds.left,
                                    next_player_x
                                    + player_collision_bounds.left,
                                    player_collision_bounds.width,
                                    enemy.x,
                                    enemy_width,
                                    ACTOR_COLLISION_OVERLAP,
                                )
                            )
                            next_player_x = (
                                next_player_collision_x
                                - player_collision_bounds.left
                            )
                    horizontal_movement = next_player_x != player_x
                    player_x = next_player_x
                    current_stage_index = level_manager.stage_index_at(player_x)
                else:
                    horizontal_movement = False
                    lane_movement = False
                is_walking = horizontal_movement or lane_movement
                if is_walking:
                    walk_animation_time += delta_time
                else:
                    walk_animation_time = 0.0
                animation_frames = (
                    walk_frames_left if facing_left else walk_frames
                )
                frame_index = (
                    int(walk_animation_time * WALK_ANIMATION_FPS)
                    % len(animation_frames)
                    if is_walking
                    else 0
                )
                max_camera_x = max(
                    0,
                    level_manager.world_width - SCREEN_WIDTH,
                )
                camera_x = max(
                    0.0,
                    min(player_x - SCREEN_WIDTH * 0.45, max_camera_x),
                )
                player_rect.x = round(player_x - camera_x)
                player_rect.bottom = round(player_lane_y)
                for enemy in enemy_manager.enemies:
                    if player_death_animation_time is not None:
                        continue
                    if enemy.death_animation_time is not None:
                        continue
                    enemy.attack_cooldown = max(
                        0.0,
                        enemy.attack_cooldown - delta_time,
                    )
                    if enemy.hit_animation_time is not None:
                        enemy.is_moving = False
                        enemy.animation_time = 0.0
                        enemy.hit_animation_time += delta_time
                        if enemy.hit_animation_time >= (
                            ENEMY_HIT_FRAME_COUNT / ENEMY_HIT_ANIMATION_FPS
                        ):
                            enemy.hit_animation_time = None
                        continue
                    horizontal_distance = (
                        player_x
                        + player_collision_bounds.left
                        + player_collision_bounds.width / 2
                        - enemy.x
                        - enemy_width / 2
                    )
                    same_lane = (
                        round(enemy.lane_bottom) == player_rect.bottom
                    )
                    if enemy.attack_animation is not None:
                        enemy.is_moving = False
                        enemy.animation_time = 0.0
                        enemy.attack_time += delta_time
                        if (
                            not enemy.attack_damage_applied
                            and enemy.attack_time
                            >= ENEMY_ATTACK_HIT_FRAME
                            / ENEMY_ATTACK_ANIMATION_FPS
                        ):
                            if enemy_manager.apply_attack_damage(
                                enemy,
                                player_rect.bottom,
                                health_bar,
                            ):
                                if health_bar.health <= 0:
                                    player_death_animation_time = 0.0
                                    player_death_facing_left = (
                                        horizontal_distance > 0
                                    )
                                    player_damage_animation_time = None
                                    target_lane_y = player_lane_y
                                else:
                                    player_damage_animation_time = 0.0
                                    player_damage_facing_left = (
                                        horizontal_distance > 0
                                    )
                                movement_direction = 0
                                punch_animation_time = None
                                punch_animation_type = None
                                punch_hit_applied = False
                                queued_punch_animations.clear()
                        if enemy.attack_time >= (
                            ENEMY_ATTACK_FRAME_COUNT
                            / ENEMY_ATTACK_ANIMATION_FPS
                        ):
                            if enemy.queued_attacks:
                                enemy.attack_animation = enemy.queued_attacks[0]
                                enemy.queued_attacks = enemy.queued_attacks[1:]
                                enemy.attack_time = 0.0
                                enemy.attack_damage_applied = False
                            else:
                                enemy.attack_animation = None
                                enemy.attack_direction = None
                                enemy.attack_time = 0.0
                                enemy.attack_cooldown = random.uniform(
                                    *ENEMY_ATTACK_COOLDOWN
                                )
                        continue

                    if enemy.behavior_timer <= 0:
                        # Puede perseguir, esquivar cambiando de carril o amagar.
                        # El amago alterna al azar entre esperar y retroceder.
                        enemy.behavior = choose_enemy_behavior()
                        enemy.behavior_timer = random.uniform(
                            *ENEMY_BEHAVIOR_DURATION
                        )
                        enemy.target_lane_bottom = None
                        enemy.retreating = False
                        if enemy.behavior == "dodge":
                            nearest_enemy_lane = min(
                                LANE_POSITIONS.values(),
                                key=lambda lane: abs(
                                    lane - enemy.lane_bottom
                                ),
                            )
                            other_lanes = [
                                lane
                                for lane in LANE_POSITIONS.values()
                                if lane != nearest_enemy_lane
                            ]
                            enemy.target_lane_bottom = random.choice(other_lanes)
                        elif enemy.behavior == "feint":
                            enemy.retreating = random.choice((True, False))
                    else:
                        enemy.behavior_timer = max(
                            0.0,
                            enemy.behavior_timer - delta_time,
                        )

                    previous_x = enemy.x
                    previous_lane = enemy.lane_bottom
                    if enemy.behavior == "approach":
                        enemy.lane_bottom = move_toward_lane(
                            enemy.lane_bottom,
                            player_rect.bottom,
                            ENEMY_LANE_CHANGE_SPEED,
                            delta_time,
                        )
                        horizontal_distance = (
                            player_x
                            + player_collision_bounds.left
                            + player_collision_bounds.width / 2
                            - enemy.x
                            - enemy_width / 2
                        )
                        same_lane = (
                            round(enemy.lane_bottom) == player_rect.bottom
                        )
                        if enemy_attack_hits_player(
                            enemy.x,
                            enemy.lane_bottom,
                            player_x + player_collision_bounds.left,
                            player_rect.bottom,
                            enemy_width,
                            player_collision_bounds.width,
                        ) and enemy.attack_cooldown == 0:
                            enemy.queued_attacks = choose_enemy_attack_sequence()
                            enemy.attack_animation = enemy.queued_attacks[0]
                            enemy.queued_attacks = enemy.queued_attacks[1:]
                            if horizontal_distance > 0:
                                enemy.attack_direction = 1
                            elif horizontal_distance < 0:
                                enemy.attack_direction = -1
                            else:
                                enemy.attack_direction = enemy.direction
                            enemy.attack_time = 0.0
                            enemy.attack_damage_applied = False
                        else:
                            if horizontal_distance > 0:
                                enemy.direction = 1
                            elif horizontal_distance < 0:
                                enemy.direction = -1
                            if horizontal_distance != 0:
                                next_enemy_x = (
                                    enemy.x
                                    + enemy.direction * ENEMY_SPEED * delta_time
                                )
                                if same_lane:
                                    next_enemy_x = (
                                        stop_before_horizontal_collision(
                                            enemy.x,
                                            next_enemy_x,
                                            enemy_width,
                                            player_x
                                            + player_collision_bounds.left,
                                            player_collision_bounds.width,
                                            ACTOR_COLLISION_OVERLAP,
                                        )
                                    )
                                enemy.x = next_enemy_x
                    elif enemy.behavior == "dodge":
                        if enemy.target_lane_bottom is not None:
                            enemy.lane_bottom = move_toward_lane(
                                enemy.lane_bottom,
                                enemy.target_lane_bottom,
                                ENEMY_LANE_CHANGE_SPEED,
                                delta_time,
                            )
                    elif enemy.retreating:
                        horizontal_distance = (
                            player_x
                            + player_collision_bounds.left
                            + player_collision_bounds.width / 2
                            - enemy.x
                            - enemy_width / 2
                        )
                        same_lane = (
                            round(enemy.lane_bottom) == player_rect.bottom
                        )
                        if horizontal_distance > 0:
                            enemy.direction = -1
                        elif horizontal_distance < 0:
                            enemy.direction = 1
                        next_enemy_x = (
                            enemy.x
                            + enemy.direction * ENEMY_RETREAT_SPEED * delta_time
                        )
                        if same_lane:
                            next_enemy_x = stop_before_horizontal_collision(
                                enemy.x,
                                next_enemy_x,
                                enemy_width,
                                player_x + player_collision_bounds.left,
                                player_collision_bounds.width,
                                ACTOR_COLLISION_OVERLAP,
                            )
                        enemy.x = next_enemy_x

                    enemy.is_moving = (
                        enemy.x != previous_x
                        or enemy.lane_bottom != previous_lane
                    )
                    enemy_min_x = level_manager.stage_start(enemy.stage_index)
                    enemy_max_x = (
                        level_manager.stage_end(enemy.stage_index) - enemy_width
                    )
                    enemy.x = max(
                        enemy_min_x,
                        min(enemy.x, enemy_max_x),
                    )
                    if enemy.is_moving:
                        enemy.animation_time += delta_time
                    else:
                        enemy.animation_time = 0.0
                if player_death_animation_time is None:
                    enemy_manager.update(delta_time)
                    player_center_x = (
                        player_x
                        + player_collision_bounds.left
                        + player_collision_bounds.width / 2
                    )
                    spawn_managers[current_stage_index].update(
                        delta_time,
                        enemy_manager,
                        player_center_x,
                    )
            else:
                camera_x = 0.0

            level_manager.draw(screen, camera_x)
            active_spawn_manager = spawn_managers[current_stage_index]
            if level_manager.can_exit_stage(
                current_stage_index,
                active_spawn_manager,
                enemy_manager,
            ):
                draw_exit_indicator(
                    screen,
                    level_manager.stage_end(current_stage_index) - 55,
                    camera_x,
                    go_indicator_time,
                    go_indicator_font,
                )
            if chosen_character == 0:
                if player_death_animation_time is not None:
                    death_frame_index = min(
                        int(
                            player_death_animation_time
                            * PLAYER_DEATH_ANIMATION_FPS
                        ),
                        PLAYER_DEATH_FRAME_COUNT - 1,
                    )
                    death_frames = (
                        player_death_frames_left
                        if player_death_facing_left
                        else player_death_frames_right
                    )
                    player_image = death_frames[death_frame_index]
                    player_draw_rect = player_image.get_rect()
                    player_draw_rect.midbottom = player_rect.midbottom
                elif player_damage_animation_time is not None:
                    damage_frame_index = min(
                        int(
                            player_damage_animation_time
                            * PLAYER_DAMAGE_ANIMATION_FPS
                        ),
                        PLAYER_DAMAGE_FRAME_COUNT - 1,
                    )
                    damage_frames = (
                        player_damage_frames_left
                        if player_damage_facing_left
                        else player_damage_frames_right
                    )
                    player_image = damage_frames[damage_frame_index]
                    player_draw_rect = player_image.get_rect()
                    player_draw_rect.midbottom = player_rect.midbottom
                elif punch_frame_index is not None:
                    player_image = punch_frames_for_display[int(facing_left)][
                        punch_frame_index
                    ]
                    player_draw_rect = player_image.get_rect()
                    player_draw_rect.midbottom = player_rect.midbottom
                else:
                    player_image = animation_frames[frame_index]
                    player_draw_rect = player_rect
                actor_sprites = []
                for enemy in enemy_manager.enemies:
                    enemy_rect = enemy_image.get_rect()
                    enemy_rect.x = round(enemy.x - camera_x)
                    enemy_rect.bottom = round(enemy.lane_bottom)
                    if enemy_rect.right > 0 and enemy_rect.left < SCREEN_WIDTH:
                        if enemy.death_animation_time is not None:
                            enemy_frame_index = min(
                                int(
                                    enemy.death_animation_time
                                    * ENEMY_DEATH_ANIMATION_FPS
                                ),
                                ENEMY_DEATH_FRAME_COUNT - 1,
                            )
                            enemy_frames = (
                                enemy_death_left_frames
                                if enemy.hit_facing_left
                                else enemy_death_right_frames
                            )
                            enemy_image_for_display = enemy_frames[
                                enemy_frame_index
                            ]
                            enemy_draw_rect = enemy_image_for_display.get_rect()
                            if enemy.hit_facing_left:
                                enemy_draw_rect.bottomright = (
                                    enemy_rect.bottomright
                                )
                            else:
                                enemy_draw_rect.bottomleft = (
                                    enemy_rect.bottomleft
                                )
                        elif enemy.hit_animation_time is not None:
                            enemy_frame_index = min(
                                int(
                                    enemy.hit_animation_time
                                    * ENEMY_HIT_ANIMATION_FPS
                                ),
                                ENEMY_HIT_FRAME_COUNT - 1,
                            )
                            enemy_frames = (
                                enemy_hit_left_frames
                                if enemy.hit_facing_left
                                else enemy_hit_right_frames
                            )
                            enemy_image_for_display = enemy_frames[
                                enemy_frame_index
                            ]
                            enemy_draw_rect = enemy_image_for_display.get_rect()
                            if enemy.hit_facing_left:
                                enemy_draw_rect.bottomright = (
                                    enemy_rect.bottomright
                                )
                            else:
                                enemy_draw_rect.bottomleft = (
                                    enemy_rect.bottomleft
                                )
                        elif enemy.attack_animation is not None:
                            enemy_frame_index = min(
                                int(
                                    enemy.attack_time
                                    * ENEMY_ATTACK_ANIMATION_FPS
                                ),
                                ENEMY_ATTACK_FRAME_COUNT - 1,
                            )
                            attack_direction = (
                                enemy.attack_direction
                                if enemy.attack_direction is not None
                                else enemy.direction
                            )
                            enemy_frames = (
                                enemy_attack_left_frames
                                if attack_direction < 0
                                else enemy_attack_right_frames
                            )[enemy.attack_animation]
                            enemy_image_for_display = enemy_frames[
                                enemy_frame_index
                            ]
                            enemy_draw_rect = enemy_image_for_display.get_rect()
                            if attack_direction < 0:
                                enemy_draw_rect.bottomright = enemy_rect.bottomright
                            else:
                                enemy_draw_rect.bottomleft = enemy_rect.bottomleft
                        else:
                            if enemy.is_moving:
                                enemy_frame_index = (
                                    int(
                                        enemy.animation_time
                                        * ENEMY_WALK_ANIMATION_FPS
                                    )
                                    % ENEMY_WALK_FRAME_COUNT
                                )
                                enemy_frames = (
                                    enemy_walk_left_frames
                                    if enemy.direction < 0
                                    else enemy_walk_right_frames
                                )
                                enemy_image_for_display = enemy_frames[
                                    enemy_frame_index
                                ]
                            else:
                                player_center_x = (
                                    player_x
                                    + player_collision_bounds.left
                                    + player_collision_bounds.width / 2
                                )
                                enemy_center_x = enemy.x + enemy_width / 2
                                idle_frames = (
                                    enemy_idle_left_frames
                                    if enemy_center_x > player_center_x
                                    else enemy_idle_right_frames
                                )
                                enemy_image_for_display = idle_frames[0]
                            enemy_draw_rect = enemy_rect
                        actor_sprites.append(
                            (
                                enemy_rect.bottom,
                                enemy_image_for_display,
                                enemy_draw_rect,
                            )
                        )
                actor_sprites.append(
                    (player_rect.bottom, player_image, player_draw_rect)
                )
                for _, sprite, sprite_rect in sorted(
                    actor_sprites,
                    key=lambda actor: actor[0],
                ):
                    screen.blit(sprite, sprite_rect)
                health_bar.draw(screen)

            stage_title = font.render(
                f"Nivel 1 - Etapa {current_stage_index + 1}",
                True,
                (255, 255, 255),
            )
            stage_title_shadow = font.render(
                f"Nivel 1 - Etapa {current_stage_index + 1}",
                True,
                (0, 0, 0),
            )
            title_rect = stage_title.get_rect(topleft=(24, 20))
            screen.blit(stage_title_shadow, title_rect.move(2, 2))
            screen.blit(stage_title, title_rect)
            return_hint = placeholder_font.render(
                (
                    "W/S: cambiar carril  |  A/D: caminar  |  Ñ: puñetazo  |  Esc: volver"
                    if chosen_character == 0
                    else "Esc: volver a personajes"
                ),
                True,
                (255, 255, 255),
            )
            screen.blit(
                return_hint,
                return_hint.get_rect(
                    bottomright=(SCREEN_WIDTH - 20, SCREEN_HEIGHT - 18)
                ),
            )

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
