from src.enemies.enemy import Enemy
from src.ui.health_bar import HealthBar


ENEMY_ATTACK_DAMAGE = 15


class EnemyManager:
    def __init__(self) -> None:
        self.enemies: list[Enemy] = []

    def spawn(self, enemy: Enemy) -> None:
        self.enemies.append(enemy)

    def apply_attack_damage(
        self,
        enemy: Enemy,
        player_lane_bottom: int,
        health_bar: HealthBar,
    ) -> bool:
        if enemy.attack_damage_applied:
            return False
        enemy.attack_damage_applied = True
        if round(enemy.lane_bottom) != player_lane_bottom:
            return False
        health_bar.take_damage(ENEMY_ATTACK_DAMAGE)
        return True

    def update(self, delta_time: float) -> None:
        if delta_time < 0:
            raise ValueError("El tiempo de actualización no puede ser negativo.")
        for enemy in self.enemies:
            enemy.update_death_animation(delta_time)
        self.enemies[:] = [
            enemy for enemy in self.enemies if not enemy.death_animation_finished
        ]

    def has_encounter_enemies(
        self,
        stage_index: int,
        encounter_id: int,
    ) -> bool:
        return any(
            enemy.stage_index == stage_index
            and enemy.encounter_id == encounter_id
            for enemy in self.enemies
        )

    def reset(self) -> None:
        self.enemies.clear()
