import unittest

import pygame

from src.enemies import EnemyManager, Encounter, SpawnPoint
from src.world import LevelManager, StageDefinition


class LevelManagerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.first_background = pygame.Surface((1000, 50))
        self.first_background.fill((255, 0, 0))
        self.second_background = pygame.Surface((1000, 50))
        self.second_background.fill((0, 255, 0))
        spawn_points = (SpawnPoint("middle", 500, 1),)
        encounters = (Encounter(("enemy_01",), ("middle",)),)
        self.level = LevelManager(
            (
                StageDefinition(
                    "Stage 1",
                    self.first_background,
                    0,
                    spawn_points,
                    encounters,
                    1000,
                ),
                StageDefinition(
                    "Stage 2",
                    self.second_background,
                    0,
                    spawn_points,
                    encounters,
                    1000,
                ),
            )
        )

    def test_stages_share_continuous_world_coordinates(self) -> None:
        self.assertEqual(self.level.world_width, 2000)
        self.assertEqual(self.level.stage_start(1), 1000)
        self.assertEqual(self.level.stage_end(0), 1000)
        self.assertEqual(self.level.stage_index_at(999), 0)
        self.assertEqual(self.level.stage_index_at(1000), 1)

    def test_draw_places_backgrounds_next_to_each_other(self) -> None:
        screen = pygame.Surface((100, 50))
        self.level.draw(screen, camera_x=980)

        self.assertEqual(screen.get_at((10, 10))[:3], (255, 0, 0))
        self.assertEqual(screen.get_at((30, 10))[:3], (0, 255, 0))

    def test_stage_spawn_points_are_translated_to_world_coordinates(self) -> None:
        enemies = EnemyManager()
        spawn_manager = self.level.create_spawn_manager(
            1,
            enemy_width=50,
            player_width=50,
            lane_positions={1: 40},
        )

        spawn_manager.update(1.0, enemies, player_center_x=1000)

        self.assertEqual(len(enemies.enemies), 1)
        self.assertEqual(enemies.enemies[0].x, 1475)
        self.assertEqual(enemies.enemies[0].stage_index, 1)

    def test_exit_unlocks_only_after_encounter_and_death_finish(self) -> None:
        enemies = EnemyManager()
        spawn_manager = self.level.create_spawn_manager(
            0,
            enemy_width=50,
            player_width=50,
            lane_positions={1: 40},
        )
        self.assertFalse(self.level.can_exit_stage(0, spawn_manager, enemies))

        spawn_manager.update(1.0, enemies, player_center_x=0)
        self.assertFalse(self.level.can_exit_stage(0, spawn_manager, enemies))
        for _ in range(4):
            enemies.enemies[0].take_punch()
        enemies.update(1.99)
        spawn_manager.update(0, enemies, player_center_x=0)
        self.assertFalse(self.level.can_exit_stage(0, spawn_manager, enemies))

        enemies.update(0.02)
        spawn_manager.update(0, enemies, player_center_x=0)
        spawn_manager.update(2.0, enemies, player_center_x=0)

        self.assertTrue(spawn_manager.is_complete)
        self.assertTrue(self.level.can_exit_stage(0, spawn_manager, enemies))
        self.assertFalse(self.level.can_exit_stage(1, spawn_manager, enemies))


if __name__ == "__main__":
    unittest.main()
