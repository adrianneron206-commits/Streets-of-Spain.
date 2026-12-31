from src.enemies.spawn_manager import (
    SPAWN_POINT_REFERENCE_WIDTH,
    Encounter,
    SpawnPoint,
)
from levels.level_01.stage_02_enemies import (
    STAGE_02_ENCOUNTERS,
    STAGE_02_SPAWN_POINTS,
    STAGE_02_SPAWN_REFERENCE_WIDTH,
)


PLAYER_SPAWN_REFERENCE_X = 66

ENEMY_01_SPAWN_POINTS = (
    SpawnPoint("upper_west", 208, 2),
    SpawnPoint("lower_west", 421, 1),
    SpawnPoint("upper_midwest", 321, 2),
    SpawnPoint("lower_mid", 941, 1),
    SpawnPoint("upper_mid", 453, 2),
    SpawnPoint("lower_center", 695, 1),
    SpawnPoint("upper_east", 904, 2),
    SpawnPoint("upper_east_2", 982, 2),
    SpawnPoint("upper_far", 1218, 2),
    SpawnPoint("lower_far", 1555, 1),
    SpawnPoint("upper_far_2", 1536, 2),
    SpawnPoint("lower_edge", 1618, 1),
    SpawnPoint("upper_edge", 1603, 2),
)

LEVEL_01_ENCOUNTERS = (
    Encounter(
        ("enemy_01", "enemy_01"),
        ("upper_west", "lower_west", "upper_midwest", "upper_far"),
    ),
    Encounter(
        ("enemy_01", "enemy_01", "enemy_01"),
        (
            "upper_mid",
            "lower_center",
            "lower_mid",
            "upper_east",
            "lower_edge",
        ),
    ),
    Encounter(
        ("enemy_01", "enemy_01", "enemy_01", "enemy_01"),
        (
            "upper_east",
            "upper_east_2",
            "upper_far",
            "lower_center",
            "lower_mid",
        ),
    ),
    Encounter(
        ("enemy_01", "enemy_01", "enemy_01", "enemy_01"),
        (
            "lower_far",
            "upper_far_2",
            "lower_edge",
            "upper_edge",
            "upper_far",
        ),
    ),
)

LEVEL_01_STAGE_ENEMY_CONFIGS = (
    (
        ENEMY_01_SPAWN_POINTS,
        LEVEL_01_ENCOUNTERS,
        SPAWN_POINT_REFERENCE_WIDTH,
    ),
    (
        STAGE_02_SPAWN_POINTS,
        STAGE_02_ENCOUNTERS,
        STAGE_02_SPAWN_REFERENCE_WIDTH,
    ),
    None,
    None,
    None,
)