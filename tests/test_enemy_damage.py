import unittest

import pygame

from src.enemies.enemy import ENEMY_01_HEALTH, Enemy
from src.enemies.enemy_manager import ENEMY_ATTACK_DAMAGE, EnemyManager
from src.ui.health_bar import HealthBar


class EnemyDamageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        pygame.font.init()

    def test_each_enemy_deals_fifteen_damage_once_per_attack(self) -> None:
        health_bar = HealthBar(10, 30)
        attackers = [
            Enemy(100, 700, -1, attack_animation=0),
            Enemy(120, 700, 1, attack_animation=1),
        ]
        manager = EnemyManager()

        for enemy in attackers:
            self.assertTrue(
                manager.apply_attack_damage(enemy, 700, health_bar)
            )

        self.assertEqual(health_bar.health, 300 - 2 * ENEMY_ATTACK_DAMAGE)
        self.assertFalse(
            manager.apply_attack_damage(attackers[0], 700, health_bar)
        )
        self.assertEqual(health_bar.health, 300 - 2 * ENEMY_ATTACK_DAMAGE)

    def test_two_attacks_from_one_enemy_deal_fifteen_each(self) -> None:
        health_bar = HealthBar(10, 30)
        enemy = Enemy(100, 700, -1, attack_animation=0)
        manager = EnemyManager()

        self.assertTrue(manager.apply_attack_damage(enemy, 700, health_bar))
        enemy.attack_damage_applied = False
        enemy.attack_animation = 1
        self.assertTrue(manager.apply_attack_damage(enemy, 700, health_bar))

        self.assertEqual(health_bar.health, 270)

    def test_player_can_avoid_a_hit_by_changing_lanes(self) -> None:
        health_bar = HealthBar(10, 30)
        enemy = Enemy(100, 595, -1, attack_animation=0)

        self.assertFalse(
            EnemyManager().apply_attack_damage(enemy, 700, health_bar)
        )
        self.assertEqual(health_bar.health, 300)

    def test_amigo_sigarro_dies_after_four_player_punches(self) -> None:
        enemy = Enemy(100, 700, -1)

        self.assertEqual(enemy.health, ENEMY_01_HEALTH)
        for remaining_health in (3, 2, 1):
            enemy.take_punch()
            self.assertEqual(enemy.health, remaining_health)
            self.assertIsNone(enemy.death_animation_time)
            self.assertEqual(enemy.hit_animation_time, 0.0)

        enemy.take_punch()
        self.assertEqual(enemy.health, 0)
        self.assertEqual(enemy.death_animation_time, 0.0)
        self.assertIsNone(enemy.hit_animation_time)

        enemy.death_animation_time = 1.99
        self.assertFalse(enemy.death_animation_finished)
        enemy.death_animation_time = 2.0
        self.assertTrue(enemy.death_animation_finished)

        enemy.take_punch()
        self.assertEqual(enemy.health, 0)
        self.assertEqual(enemy.death_animation_time, 2.0)


if __name__ == "__main__":
    unittest.main()
