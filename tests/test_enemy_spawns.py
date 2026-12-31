import unittest

from levels.level_01.enemies import (
    ENEMY_01_SPAWN_POINTS,
    LEVEL_01_ENCOUNTERS,
)
from src.enemies import EnemyManager, Encounter, SpawnManager, SpawnPoint


class SpawnManagerTests(unittest.TestCase):
    def test_encounters_reject_enemy_types_without_game_assets(self) -> None:
        with self.assertRaisesRegex(ValueError, "enemy_02"):
            Encounter(("enemy_02",), ("point",))

    def test_level_uses_all_marked_points_in_finite_small_encounters(self) -> None:
        self.assertEqual(len(ENEMY_01_SPAWN_POINTS), 13)
        self.assertEqual(
            [len(encounter.enemy_types) for encounter in LEVEL_01_ENCOUNTERS],
            [2, 3, 4, 4],
        )
        self.assertTrue(
            all(
                2 <= len(encounter.enemy_types) <= 4
                for encounter in LEVEL_01_ENCOUNTERS
            )
        )
        self.assertEqual(
            {point.lane for point in ENEMY_01_SPAWN_POINTS},
            {1, 2},
        )
        assigned_points = {
            point_name
            for encounter in LEVEL_01_ENCOUNTERS
            for point_name in encounter.spawn_point_names
        }
        self.assertEqual(
            assigned_points,
            {point.name for point in ENEMY_01_SPAWN_POINTS},
        )

    def test_spawn_interval_and_encounter_clear_gate(self) -> None:
        spawn_points = (
            SpawnPoint("near", 100, 2),
            SpawnPoint("middle", 400, 1),
            SpawnPoint("far", 700, 2),
            SpawnPoint("next", 900, 1),
        )
        encounters = (
            Encounter(
                ("enemy_01", "enemy_01"),
                ("near", "middle", "far"),
                spawn_interval=0.8,
            ),
            Encounter(("enemy_01",), ("near", "middle", "far", "next")),
        )
        enemies = EnemyManager()
        spawner = SpawnManager(
            encounters,
            spawn_points,
            stage_width=1000,
            enemy_width=50,
            player_width=50,
            lane_positions={1: 700, 2: 595},
            reference_width=1000,
            start_delay=1.0,
            encounter_break=0.5,
            minimum_clearance=80,
        )

        spawner.update(1.0, enemies, 100)
        self.assertEqual(len(enemies.enemies), 1)
        self.assertEqual(enemies.enemies[0].x, 375)
        self.assertEqual(enemies.enemies[0].lane_bottom, 700)

        spawner.update(0.79, enemies, 100)
        self.assertEqual(len(enemies.enemies), 1)
        spawner.update(0.02, enemies, 100)
        self.assertEqual(len(enemies.enemies), 2)
        self.assertEqual(enemies.enemies[1].x, 675)

        spawner.update(5.0, enemies, 100)
        self.assertEqual(spawner.current_encounter_index, 0)
        for enemy in enemies.enemies:
            for _ in range(4):
                enemy.take_punch()
        enemies.update(1.99)
        spawner.update(0.0, enemies, 100)
        self.assertEqual(spawner.current_encounter_index, 0)

        enemies.update(0.02)
        spawner.update(0.0, enemies, 100)
        spawner.update(0.5, enemies, 100)
        self.assertEqual(spawner.current_encounter_index, 1)
        spawner.update(1.0, enemies, 100)
        self.assertEqual(len(enemies.enemies), 1)
        self.assertEqual(enemies.enemies[0].encounter_id, 1)

    def test_reset_restarts_the_first_encounter(self) -> None:
        enemies = EnemyManager()
        spawner = SpawnManager(
            LEVEL_01_ENCOUNTERS,
            ENEMY_01_SPAWN_POINTS,
            stage_width=1677,
            enemy_width=60,
            player_width=60,
            lane_positions={1: 700, 2: 595},
        )

        spawner.update(1.0, enemies, 0)
        self.assertEqual(len(enemies.enemies), 1)
        enemies.reset()
        spawner.reset()
        spawner.update(0.99, enemies, 0)
        self.assertEqual(enemies.enemies, [])
        self.assertEqual(spawner.current_encounter_index, 0)

    def test_unsafe_and_out_of_bounds_points_are_skipped(self) -> None:
        enemies = EnemyManager()
        spawner = SpawnManager(
            (Encounter(("enemy_01",), ("near", "outside")),),
            (
                SpawnPoint("near", 100, 1),
                SpawnPoint("outside", 0, 2),
            ),
            stage_width=1000,
            enemy_width=50,
            player_width=50,
            lane_positions={1: 700, 2: 595},
            reference_width=1000,
            start_delay=0,
        )

        spawner.update(0, enemies, 100)
        self.assertEqual(enemies.enemies, [])
        spawner.update(0.25, enemies, 500)
        self.assertEqual(len(enemies.enemies), 1)
        self.assertEqual(enemies.enemies[0].x, 75)

    def test_all_four_encounters_spawn_and_finish_in_order(self) -> None:
        enemies = EnemyManager()
        spawner = SpawnManager(
            LEVEL_01_ENCOUNTERS,
            ENEMY_01_SPAWN_POINTS,
            stage_width=1677,
            enemy_width=60,
            player_width=60,
            lane_positions={1: 700, 2: 595},
            start_delay=1.0,
            encounter_break=2.0,
        )
        total_spawned = 0

        for encounter_index, encounter in enumerate(LEVEL_01_ENCOUNTERS):
            for spawn_index in range(len(encounter.enemy_types)):
                spawner.update(
                    1.0 if spawn_index == 0 else encounter.spawn_interval,
                    enemies,
                    0,
                )
                current_enemies = [
                    enemy
                    for enemy in enemies.enemies
                    if enemy.encounter_id == encounter_index
                ]
                self.assertEqual(len(current_enemies), spawn_index + 1)
                self.assertTrue(
                    all(
                        0 <= enemy.x
                        and enemy.x + 60 <= 1677
                        and enemy.lane_bottom in (595, 700)
                        for enemy in current_enemies
                    )
                )
            total_spawned += len(encounter.enemy_types)
            for enemy in tuple(enemies.enemies):
                for _ in range(4):
                    enemy.take_punch()
            enemies.update(2.01)
            spawner.update(0, enemies, 0)
            if encounter_index < len(LEVEL_01_ENCOUNTERS) - 1:
                spawner.update(2.0, enemies, 0)

        spawner.update(2.0, enemies, 0)
        self.assertEqual(total_spawned, 13)
        self.assertTrue(spawner.is_complete)


if __name__ == "__main__":
    unittest.main()
