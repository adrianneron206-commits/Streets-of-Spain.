from dataclasses import dataclass
from typing import Mapping

import pygame

from src.enemies.enemy_manager import EnemyManager
from src.enemies.spawn_manager import Encounter, SpawnManager, SpawnPoint


@dataclass(frozen=True)
class StageDefinition:
    name: str
    background: pygame.Surface
    background_top: int
    spawn_points: tuple[SpawnPoint, ...]
    encounters: tuple[Encounter, ...]
    reference_width: int

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("Cada etapa debe tener un nombre.")
        if self.background.get_width() <= 0 or self.background.get_height() <= 0:
            raise ValueError("El fondo de la etapa debe tener dimensiones válidas.")
        if self.reference_width <= 0:
            raise ValueError("El ancho de referencia debe ser positivo.")
        if not self.encounters:
            raise ValueError("Cada etapa debe tener encuentros configurados.")


class LevelManager:
    def __init__(self, stages: tuple[StageDefinition, ...]) -> None:
        if not stages:
            raise ValueError("La secuencia debe contener al menos una etapa.")
        self.stages = stages
        offsets = []
        world_offset = 0
        for stage in stages:
            offsets.append(world_offset)
            world_offset += stage.background.get_width()
        self._stage_offsets = tuple(offsets)
        self.world_width = world_offset

    @property
    def stage_count(self) -> int:
        return len(self.stages)

    def stage_start(self, stage_index: int) -> int:
        return self._stage_offsets[stage_index]

    def stage_end(self, stage_index: int) -> int:
        return (
            self._stage_offsets[stage_index]
            + self.stages[stage_index].background.get_width()
        )

    def stage_index_at(self, world_x: float) -> int:
        for stage_index in range(self.stage_count - 1):
            if world_x < self.stage_end(stage_index):
                return stage_index
        return self.stage_count - 1

    def can_exit_stage(
        self,
        stage_index: int,
        spawn_manager: SpawnManager,
        enemy_manager: EnemyManager,
    ) -> bool:
        return (
            0 <= stage_index < self.stage_count - 1
            and spawn_manager.is_complete
            and not enemy_manager.enemies
        )

    def create_spawn_manager(
        self,
        stage_index: int,
        *,
        enemy_width: int,
        player_width: int,
        lane_positions: Mapping[int, int],
    ) -> SpawnManager:
        stage = self.stages[stage_index]
        return SpawnManager(
            stage.encounters,
            stage.spawn_points,
            stage_width=stage.background.get_width(),
            enemy_width=enemy_width,
            player_width=player_width,
            lane_positions=lane_positions,
            reference_width=stage.reference_width,
            world_offset=self._stage_offsets[stage_index],
            stage_index=stage_index,
        )

    def draw(self, screen: pygame.Surface, camera_x: float) -> None:
        for stage_index, stage in enumerate(self.stages):
            screen_x = round(self._stage_offsets[stage_index] - camera_x)
            if (
                screen_x + stage.background.get_width() > 0
                and screen_x < screen.get_width()
            ):
                screen.blit(
                    stage.background,
                    (screen_x, stage.background_top),
                )
