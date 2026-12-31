import os
import unittest
from unittest.mock import patch

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import pygame

import main


class EnemyAttackAnimationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.init()
        pygame.display.set_mode((1, 1))

    def test_attack_frames_keep_the_enemy_height(self) -> None:
        player_frames = main.load_walk_frames()
        enemy_image = pygame.image.load(
            main.ENEMY_01_BASIC_IMAGE_PATH
        ).convert_alpha()
        enemy_image = enemy_image.subsurface(
            enemy_image.get_bounding_rect()
        ).copy()
        enemy_height = player_frames[0].get_bounding_rect().height
        enemy_width = round(
            enemy_image.get_width() * enemy_height / enemy_image.get_height()
        )

        for row_index in range(main.ENEMY_ATTACK_ROW_COUNT):
            frames = main.load_walk_frames(
                main.ENEMY_01_ATTACK_SHEET_PATH,
                (enemy_width, enemy_height),
                enemy_height,
                frame_count=main.ENEMY_ATTACK_FRAME_COUNT,
                row_count=main.ENEMY_ATTACK_ROW_COUNT,
                row_index=row_index,
                expand_width=True,
                align_right=True,
            )

            self.assertEqual(len(frames), main.ENEMY_ATTACK_FRAME_COUNT)
            self.assertTrue(
                all(
                    frame.get_bounding_rect().height == enemy_height
                    for frame in frames
                )
            )
            self.assertTrue(
                all(
                    frame.get_bounding_rect().right == frame.get_width()
                    for frame in frames
                )
            )

    def test_enemy_idle_poses_load_with_enemy_dimensions(self) -> None:
        player_frames = main.load_walk_frames()
        enemy_image = pygame.image.load(
            main.ENEMY_01_BASIC_IMAGE_PATH
        ).convert_alpha()
        enemy_image = enemy_image.subsurface(
            enemy_image.get_bounding_rect()
        ).copy()
        character_height = player_frames[0].get_bounding_rect().height
        enemy_width = round(
            enemy_image.get_width() * character_height / enemy_image.get_height()
        )
        output_size = (enemy_width, character_height)

        for image_path in (
            main.ENEMY_01_IDLE_LEFT_IMAGE_PATH,
            main.ENEMY_01_IDLE_RIGHT_IMAGE_PATH,
        ):
            frame = main.load_walk_frames(
                image_path,
                output_size,
                character_height,
                frame_count=1,
            )[0]

            self.assertEqual(frame.get_size(), output_size)
            self.assertEqual(frame.get_at((0, 0)).a, 0)

    def test_enemy_hit_reaction_frames_are_scaled_and_transparent(self) -> None:
        player_frames = main.load_walk_frames()
        enemy_image = pygame.image.load(
            main.ENEMY_01_BASIC_IMAGE_PATH
        ).convert_alpha()
        enemy_image = enemy_image.subsurface(
            enemy_image.get_bounding_rect()
        ).copy()
        enemy_height = player_frames[0].get_bounding_rect().height
        enemy_width = round(
            enemy_image.get_width() * enemy_height / enemy_image.get_height()
        )

        frames = main.load_walk_frames(
            main.ENEMY_01_HIT_SHEET_PATH,
            (enemy_width, enemy_height),
            enemy_height,
            frame_count=main.ENEMY_HIT_FRAME_COUNT,
            expand_width=True,
            align_right=True,
            background_color=(255, 255, 255),
            frame_x_bounds=main.ENEMY_01_HIT_FRAME_X_BOUNDS,
        )
        for frame in frames:
            main.remove_light_pixels_from_legs(frame)

        self.assertEqual(len(frames), main.ENEMY_HIT_FRAME_COUNT)
        self.assertTrue(
            all(
                frame.get_height() == enemy_height
                for frame in frames
            )
        )
        self.assertGreaterEqual(
            min(frame.get_bounding_rect().width for frame in frames),
            round(enemy_width * 0.85),
        )
        self.assertTrue(all(frame.get_at((0, 0)).a == 0 for frame in frames))
        for frame in frames:
            for y in range(round(frame.get_height() * 0.6), frame.get_height()):
                for x in range(frame.get_width()):
                    color = frame.get_at((x, y))
                    self.assertFalse(
                        color.a > 0
                        and min(color[:3]) >= 220
                        and max(color[:3]) - min(color[:3]) <= 32
                    )

    def test_enemy_death_animation_loads_eight_transparent_frames(self) -> None:
        player_frames = main.load_walk_frames()
        enemy_image = pygame.image.load(
            main.ENEMY_01_BASIC_IMAGE_PATH
        ).convert_alpha()
        enemy_image = enemy_image.subsurface(
            enemy_image.get_bounding_rect()
        ).copy()
        enemy_height = player_frames[0].get_bounding_rect().height
        enemy_width = round(
            enemy_image.get_width() * enemy_height / enemy_image.get_height()
        )

        frames = main.load_walk_frames(
            main.ENEMY_01_DEATH_SHEET_PATH,
            (enemy_width, enemy_height),
            enemy_height,
            frame_count=main.ENEMY_DEATH_FRAME_COUNT,
            expand_width=True,
            align_right=True,
            background_color=(255, 255, 255),
            scale_frames_uniformly=True,
        )

        self.assertEqual(len(frames), 8)
        self.assertTrue(
            all(frame.get_height() == enemy_height for frame in frames)
        )
        self.assertTrue(all(frame.get_at((0, 0)).a == 0 for frame in frames))
        self.assertLess(
            frames[6].get_bounding_rect().height,
            frames[0].get_bounding_rect().height,
        )
        self.assertLessEqual(
            max(frame.get_bounding_rect().width for frame in frames),
            round(enemy_width * 1.5),
        )

    def test_player_damage_animation_loads_eight_transparent_frames(self) -> None:
        walk_frames = main.load_walk_frames()
        player_height = walk_frames[0].get_bounding_rect().height
        frames = main.load_walk_frames(
            main.PLAYER_DAMAGE_SHEET_PATH,
            walk_frames[0].get_size(),
            player_height,
            frame_count=main.PLAYER_DAMAGE_FRAME_COUNT,
            expand_width=True,
            background_color=(255, 255, 255),
            scale_frames_uniformly=True,
        )

        self.assertEqual(len(frames), main.PLAYER_DAMAGE_FRAME_COUNT)
        self.assertTrue(
            all(
                frame.get_height() == walk_frames[0].get_height()
                for frame in frames
            )
        )
        self.assertLessEqual(
            max(frame.get_bounding_rect().height for frame in frames),
            player_height,
        )
        self.assertTrue(all(frame.get_at((0, 0)).a == 0 for frame in frames))

    def test_player_death_animation_loads_eight_transparent_frames(self) -> None:
        walk_frames = main.load_walk_frames()
        player_height = walk_frames[0].get_bounding_rect().height
        frames = main.load_walk_frames(
            main.PLAYER_DEATH_SHEET_PATH,
            walk_frames[0].get_size(),
            player_height,
            frame_count=main.PLAYER_DEATH_FRAME_COUNT,
            expand_width=True,
            background_color=(255, 255, 255),
            scale_frames_uniformly=True,
        )

        self.assertEqual(len(frames), main.PLAYER_DEATH_FRAME_COUNT)
        self.assertTrue(
            all(
                frame.get_height() == walk_frames[0].get_height()
                for frame in frames
            )
        )
        self.assertLessEqual(
            max(frame.get_bounding_rect().height for frame in frames),
            player_height,
        )
        self.assertTrue(all(frame.get_at((0, 0)).a == 0 for frame in frames))

    def test_enemy_attack_sequence_is_randomly_a_single_hit_or_a_combo(self) -> None:
        with (
            patch.object(main.random, "random", return_value=0.25),
            patch.object(main.random, "randrange", return_value=1),
        ):
            self.assertEqual(main.choose_enemy_attack_sequence(), (1,))

        with (
            patch.object(main.random, "random", return_value=0.75),
            patch.object(main.random, "sample", return_value=[1, 0]),
        ):
            self.assertEqual(main.choose_enemy_attack_sequence(), (1, 0))


if __name__ == "__main__":
    unittest.main()
