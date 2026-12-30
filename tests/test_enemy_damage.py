import unittest

import pygame

from main import MapEnemy, apply_enemy_attack_damage
from src.ui.health_bar import HealthBar


class EnemyDamageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.font.init()

    def test_each_enemy_deals_fifteen_damage_once_per_attack(self) -> None:
        health_bar = HealthBar(10, 30)
        attackers = [
            MapEnemy(100, 700, -1, attack_animation=0),
            MapEnemy(120, 700, 1, attack_animation=1),
        ]

        for enemy in attackers:
            self.assertTrue(apply_enemy_attack_damage(enemy, 700, health_bar))

        self.assertEqual(health_bar.health, 270)
        self.assertFalse(apply_enemy_attack_damage(attackers[0], 700, health_bar))
        self.assertEqual(health_bar.health, 270)

    def test_two_attacks_from_one_enemy_deal_fifteen_each(self) -> None:
        health_bar = HealthBar(10, 30)
        enemy = MapEnemy(100, 700, -1, attack_animation=0)

        self.assertTrue(apply_enemy_attack_damage(enemy, 700, health_bar))
        enemy.attack_damage_applied = False
        enemy.attack_animation = 1
        self.assertTrue(apply_enemy_attack_damage(enemy, 700, health_bar))

        self.assertEqual(health_bar.health, 270)

    def test_player_can_avoid_a_hit_by_changing_lanes(self) -> None:
        health_bar = HealthBar(10, 30)
        enemy = MapEnemy(100, 595, -1, attack_animation=0)

        self.assertFalse(apply_enemy_attack_damage(enemy, 700, health_bar))
        self.assertEqual(health_bar.health, 300)


if __name__ == "__main__":
    unittest.main()
