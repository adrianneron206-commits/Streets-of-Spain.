import unittest
from unittest.mock import patch

import main


class EnemyBehaviorTests(unittest.TestCase):
    def test_enemy_can_choose_each_of_its_three_behaviors(self) -> None:
        with patch.object(
            main.random,
            "choice",
            side_effect=main.ENEMY_BEHAVIORS,
        ):
            chosen_behaviors = tuple(
                main.choose_enemy_behavior()
                for _ in main.ENEMY_BEHAVIORS
            )

        self.assertEqual(chosen_behaviors, main.ENEMY_BEHAVIORS)

    def test_lane_change_moves_smoothly_without_overshooting(self) -> None:
        self.assertEqual(main.move_toward_lane(700, 595, 100, 0.5), 650)
        self.assertEqual(main.move_toward_lane(605, 595, 100, 0.5), 595)


if __name__ == "__main__":
    unittest.main()
