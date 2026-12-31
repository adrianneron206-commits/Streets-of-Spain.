import unittest

import main


class GameOverCountdownTests(unittest.TestCase):
    def test_countdown_displays_zero_before_automatic_continue(self) -> None:
        countdown = main.GAME_OVER_COUNTDOWN_START
        elapsed = 0.0

        for expected_countdown in range(8, -1, -1):
            countdown, elapsed, finished = main.advance_game_over_countdown(
                countdown,
                elapsed,
                main.GAME_OVER_COUNTDOWN_INTERVAL,
            )
            self.assertEqual(countdown, expected_countdown)
            self.assertFalse(finished)

        countdown, elapsed, finished = main.advance_game_over_countdown(
            countdown,
            elapsed,
            main.GAME_OVER_COUNTDOWN_INTERVAL,
        )
        self.assertEqual(countdown, 0)
        self.assertTrue(finished)


if __name__ == "__main__":
    unittest.main()
