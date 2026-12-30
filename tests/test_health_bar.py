import unittest

import pygame

from src.ui.health_bar import HealthBar


class HealthBarTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.font.init()

    def test_damage_and_healing_stay_within_health_limits(self) -> None:
        health_bar = HealthBar(10, 30)

        for _ in range(health_bar.max_health + 1):
            health_bar.take_damage()
        self.assertEqual(health_bar.health, 0)

        for _ in range(health_bar.max_health + 1):
            health_bar.heal()
        self.assertEqual(health_bar.health, health_bar.max_health)

    def test_bar_is_not_drawn_when_health_is_empty(self) -> None:
        health_bar = HealthBar(10, 30)
        health_bar.health = 0
        screen = pygame.Surface((400, 100))
        screen.fill((0, 0, 0))

        health_bar.draw(screen)

        self.assertEqual(screen.get_at((10, 30)), (0, 0, 0, 255))

    def test_segments_decrease_from_orange_to_green(self) -> None:
        health_bar = HealthBar(10, 30)
        screen = pygame.Surface((400, 100))

        screen.fill((0, 0, 0))
        health_bar.draw(screen)
        self.assertEqual(screen.get_at((15, 35))[:3], (37, 211, 102))
        self.assertEqual(screen.get_at((108, 35))[:3], (245, 211, 40))
        self.assertEqual(screen.get_at((201, 35))[:3], (242, 140, 40))

        health_bar.take_damage()
        screen.fill((0, 0, 0))
        health_bar.draw(screen)
        self.assertEqual(screen.get_at((201, 35))[:3], (40, 40, 40))

        health_bar.take_damage()
        screen.fill((0, 0, 0))
        health_bar.draw(screen)
        self.assertEqual(screen.get_at((108, 35))[:3], (40, 40, 40))

        health_bar.take_damage()
        screen.fill((0, 0, 0))
        health_bar.draw(screen)
        self.assertEqual(screen.get_at((15, 35)), (0, 0, 0, 255))


if __name__ == "__main__":
    unittest.main()
