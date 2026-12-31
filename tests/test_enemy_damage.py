import unittest

import pygame

from main import (
    ENEMY_01_HEALTH,
    MapEnemy,
    apply_enemy_attack_damage,
    apply_player_punch_damage,
    enemy_death_animation_finished,
)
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

    def test_enemy_01_dies_after_four_player_punches(self) -> None:
        enemy = MapEnemy(100, 700, -1)

        self.assertEqual(enemy.health, ENEMY_01_HEALTH)
        for remaining_health in (3, 2, 1):
            apply_player_punch_damage(enemy)
            self.assertEqual(enemy.health, remaining_health)
            self.assertIsNone(enemy.death_animation_time)
            self.assertEqual(enemy.hit_animation_time, 0.0)

        apply_player_punch_damage(enemy)
        self.assertEqual(enemy.health, 0)
        self.assertEqual(enemy.death_animation_time, 0.0)
        self.assertIsNone(enemy.hit_animation_time)

        enemy.death_animation_time = 1.99
        self.assertFalse(enemy_death_animation_finished(enemy))
        enemy.death_animation_time = 2.0
        self.assertTrue(enemy_death_animation_finished(enemy))

        apply_player_punch_damage(enemy)
        self.assertEqual(enemy.health, 0)
        self.assertEqual(enemy.death_animation_time, 2.0)


if __name__ == "__main__":
    unittest.main()
