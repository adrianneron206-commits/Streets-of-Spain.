from src.enemies.spawn_manager import Encounter, SpawnPoint


STAGE_02_SPAWN_REFERENCE_WIDTH = 1000
STAGE_02_SPAWN_POINTS = (
    SpawnPoint("stage_02_lower_20", 200, 1),
    SpawnPoint("stage_02_upper_20", 200, 2),
    SpawnPoint("stage_02_lower_50", 500, 1),
    SpawnPoint("stage_02_upper_50", 500, 2),
    SpawnPoint("stage_02_lower_80", 800, 1),
    SpawnPoint("stage_02_upper_80", 800, 2),
)

STAGE_02_ENCOUNTERS = (
    Encounter(
        ("enemy_01", "enemy_01"),
        (
            "stage_02_lower_20",
            "stage_02_upper_50",
            "stage_02_upper_80",
        ),
    ),
    Encounter(
        ("enemy_01", "enemy_01", "enemy_01"),
        (
            "stage_02_upper_20",
            "stage_02_lower_50",
            "stage_02_lower_80",
            "stage_02_lower_20",
        ),
    ),
    Encounter(
        ("enemy_01", "enemy_01", "enemy_01", "enemy_01"),
        tuple(point.name for point in STAGE_02_SPAWN_POINTS),
    ),
    Encounter(
        ("enemy_01", "enemy_01", "enemy_01", "enemy_01"),
        tuple(point.name for point in STAGE_02_SPAWN_POINTS),
    ),
)
