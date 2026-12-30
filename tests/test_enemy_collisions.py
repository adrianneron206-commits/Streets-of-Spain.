import unittest

from main import (
    actors_are_in_contact,
    enemy_attack_hits_player,
    stop_before_horizontal_collision,
)


class EnemyCollisionTests(unittest.TestCase):
    def test_player_stops_at_enemy_when_moving_from_either_side(self) -> None:
        self.assertEqual(
            stop_before_horizontal_collision(10, 100, 30, 50, 30, overlap=10),
            30,
        )
        self.assertEqual(
            stop_before_horizontal_collision(100, 0, 30, 50, 30, overlap=10),
            70,
        )

    def test_movement_without_a_collision_is_unchanged(self) -> None:
        self.assertEqual(
            stop_before_horizontal_collision(10, 20, 20, 50, 20),
            20,
        )

    def test_enemy_attack_range_matches_physical_contact(self) -> None:
        self.assertTrue(actors_are_in_contact(50, 68, 64, 16))
        self.assertTrue(actors_are_in_contact(-50, 68, 64, 16))
        self.assertFalse(actors_are_in_contact(51, 68, 64, 16))

    def test_each_enemy_checks_its_own_hit_and_lane(self) -> None:
        hits = [
            enemy_attack_hits_player(enemy_x, 700, 100, 700, 64, 68)
            for enemy_x in (52, 52)
        ]
        self.assertEqual(hits, [True, True])
        self.assertFalse(enemy_attack_hits_player(51, 700, 100, 700, 64, 68))
        self.assertFalse(enemy_attack_hits_player(52, 595, 100, 700, 64, 68))


if __name__ == "__main__":
    unittest.main()
