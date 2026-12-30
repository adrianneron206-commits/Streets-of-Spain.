import unittest

import pygame

from src.ui.health_bar import HealthBar


class HealthBarTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.font.init()

    def test_damage_and_healing_stay_within_health_limits(self) -> None:
        health_bar = HealthBar(10, 30)
        self.assertEqual(health_bar.max_health, 300)

        for _ in range(health_bar.max_health // 15 + 1):
            health_bar.take_damage(15)
        self.assertEqual(health_bar.health, 0)

        for _ in range(health_bar.max_health + 1):
            health_bar.heal()
        self.assertEqual(health_bar.health, health_bar.max_health)

    def test_health_bar_animates_the_decrease(self) -> None:
        health_bar = HealthBar(10, 30)
        health_bar.take_damage(15)

        self.assertEqual(health_bar.health, 285)
        self.assertEqual(health_bar.displayed_health, 300)
        health_bar.update(0.1)
        self.assertEqual(health_bar.displayed_health, 294)

    def test_two_simultaneous_enemy_hits_each_remove_fifteen_health(self) -> None:
        health_bar = HealthBar(10, 30)

        health_bar.take_damage(15)
        health_bar.take_damage(15)

        self.assertEqual(health_bar.health, 270)

    def test_bar_changes_color_and_hides_after_animated_death(self) -> None:
        health_bar = HealthBar(10, 30)
        screen = pygame.Surface((400, 100))
        screen.fill((0, 0, 0))

        health_bar.draw(screen)
        self.assertEqual(screen.get_at((15, 35))[:3], (37, 211, 102))

        health_bar.take_damage(100)
        health_bar.update(2)
        screen.fill((0, 0, 0))
        health_bar.draw(screen)
        self.assertEqual(screen.get_at((15, 35))[:3], (245, 211, 40))
        self.assertEqual(screen.get_at((200, 35))[:3], (40, 40, 40))

        health_bar.take_damage(100)
        health_bar.update(2)
        screen.fill((0, 0, 0))
        health_bar.draw(screen)
        self.assertEqual(screen.get_at((15, 35))[:3], (242, 140, 40))
        self.assertEqual(screen.get_at((110, 35))[:3], (40, 40, 40))

        health_bar.take_damage(100)
        health_bar.update(2)
        screen.fill((0, 0, 0))
        health_bar.draw(screen)
        self.assertEqual(screen.get_at((15, 35)), (0, 0, 0, 255))


if __name__ == "__main__":
    unittest.main()
