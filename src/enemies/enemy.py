from dataclasses import dataclass


ENEMY_01_HEALTH = 4
ENEMY_01_DISPLAY_NAME = "Amigo Sigarro"
ENEMY_DEATH_ANIMATION_DURATION = 2.0


@dataclass
class Enemy:
    x: float
    lane_bottom: float
    direction: int
    animation_time: float = 0.0
    behavior: str = "approach"
    behavior_timer: float = 0.0
    target_lane_bottom: int | None = None
    retreating: bool = False
    is_moving: bool = False
    attack_animation: int | None = None
    attack_direction: int | None = None
    attack_time: float = 0.0
    attack_cooldown: float = 0.0
    attack_damage_applied: bool = False
    queued_attacks: tuple[int, ...] = ()
    hit_animation_time: float | None = None
    hit_facing_left: bool = True
    death_animation_time: float | None = None
    health: int = ENEMY_01_HEALTH
    encounter_id: int = 0
    stage_index: int = 0
    enemy_type: str = "enemy_01"

    @property
    def is_alive(self) -> bool:
        return self.health > 0

    def take_punch(self) -> None:
        if not self.is_alive:
            return
        self.health -= 1
        self.attack_animation = None
        self.attack_direction = None
        self.attack_time = 0.0
        self.attack_damage_applied = False
        self.queued_attacks = ()
        if self.health == 0:
            self.death_animation_time = 0.0
            self.hit_animation_time = None
        else:
            self.hit_animation_time = 0.0

    def update_death_animation(self, delta_time: float) -> None:
        if self.death_animation_time is not None:
            self.death_animation_time += delta_time

    @property
    def death_animation_finished(self) -> bool:
        return (
            self.death_animation_time is not None
            and self.death_animation_time >= ENEMY_DEATH_ANIMATION_DURATION
        )