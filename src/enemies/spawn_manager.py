from dataclasses import dataclass
from typing import Mapping

from src.enemies.enemy import Enemy
from src.enemies.enemy_manager import EnemyManager


SPAWN_POINT_REFERENCE_WIDTH = 1737
SUPPORTED_ENEMY_TYPES = frozenset({"enemy_01"})
DEFAULT_ENEMY_SPAWN_INTERVAL = 0.8
DEFAULT_ENCOUNTER_START_DELAY = 1.0
DEFAULT_ENCOUNTER_BREAK = 2.0
DEFAULT_MINIMUM_SPAWN_CLEARANCE = 80
SPAWN_RETRY_INTERVAL = 0.25


@dataclass(frozen=True)
class SpawnPoint:
    name: str
    reference_x: int
    lane: int


@dataclass(frozen=True)
class Encounter:
    enemy_types: tuple[str, ...]
    spawn_point_names: tuple[str, ...]
    spawn_interval: float = DEFAULT_ENEMY_SPAWN_INTERVAL

    def __post_init__(self) -> None:
        if not self.enemy_types:
            raise ValueError("Un encuentro debe incluir al menos un enemigo.")
        unsupported_types = set(self.enemy_types) - SUPPORTED_ENEMY_TYPES
        if unsupported_types:
            raise ValueError(
                "No hay recursos de juego para estos enemigos: "
                + ", ".join(sorted(unsupported_types))
            )
        if len(self.spawn_point_names) < len(self.enemy_types):
            raise ValueError(
                "El encuentro necesita tantos puntos candidatos como enemigos."
            )
        if self.spawn_interval <= 0:
            raise ValueError("El intervalo de aparición debe ser positivo.")


class SpawnManager:
    def __init__(
        self,
        encounters: tuple[Encounter, ...],
        spawn_points: tuple[SpawnPoint, ...],
        *,
        stage_width: int,
        enemy_width: int,
        player_width: int,
        lane_positions: Mapping[int, int],
        reference_width: int = SPAWN_POINT_REFERENCE_WIDTH,
        world_offset: int = 0,
        stage_index: int = 0,
        start_delay: float = DEFAULT_ENCOUNTER_START_DELAY,
        encounter_break: float = DEFAULT_ENCOUNTER_BREAK,
        minimum_clearance: int = DEFAULT_MINIMUM_SPAWN_CLEARANCE,
    ) -> None:
        if not encounters:
            raise ValueError("El nivel debe tener al menos un encuentro.")
        if stage_width <= 0 or enemy_width <= 0 or player_width <= 0:
            raise ValueError(
                "El escenario y los actores deben tener tamaño válido."
            )
        if reference_width <= 0:
            raise ValueError("El ancho de referencia debe ser positivo.")
        if (
            world_offset < 0
            or stage_index < 0
            or start_delay < 0
            or encounter_break < 0
            or minimum_clearance < 0
        ):
            raise ValueError("Los tiempos y distancias no pueden ser negativos.")

        self._encounters = encounters
        self._spawn_points = {point.name: point for point in spawn_points}
        if len(self._spawn_points) != len(spawn_points):
            raise ValueError(
                "Los nombres de los puntos de aparición deben ser únicos."
            )
        self._stage_width = stage_width
        self._enemy_width = enemy_width
        self._player_width = player_width
        self._lane_positions = lane_positions
        self._reference_width = reference_width
        self._world_offset = world_offset
        self._stage_index = stage_index
        self._start_delay = start_delay
        self._encounter_break = encounter_break
        self._minimum_clearance = minimum_clearance

        for encounter in encounters:
            for point_name in encounter.spawn_point_names:
                if point_name not in self._spawn_points:
                    raise ValueError(
                        f"El punto de aparición no existe: {point_name}"
                    )
                point = self._spawn_points[point_name]
                if point.lane not in lane_positions:
                    raise ValueError(
                        f"Carril desconocido en el punto {point_name}: {point.lane}"
                    )

        self.reset()

    @property
    def is_complete(self) -> bool:
        return self._phase == "complete"

    @property
    def current_encounter_index(self) -> int | None:
        if self.is_complete:
            return None
        return self._encounter_index

    def update(
        self,
        delta_time: float,
        enemy_manager: EnemyManager,
        player_center_x: float,
    ) -> None:
        if delta_time < 0:
            raise ValueError("El tiempo de actualización no puede ser negativo.")
        if self.is_complete:
            return

        if self._phase == "clearing":
            if enemy_manager.has_encounter_enemies(
                self._stage_index,
                self._encounter_index,
            ):
                return
            self._phase = "intermission"
            self._timer = self._encounter_break
            return

        if self._phase == "intermission":
            self._timer -= delta_time
            if self._timer > 0:
                return
            self._encounter_index += 1
            if self._encounter_index >= len(self._encounters):
                self._phase = "complete"
                return
            self._phase = "spawning"
            self._spawn_index = 0
            self._used_spawn_points.clear()
            self._timer = self._start_delay
            return

        if self._phase == "spawning":
            self._timer -= delta_time
            if self._timer > 0:
                return
            encounter = self._encounters[self._encounter_index]
            point = self._choose_safe_point(encounter, player_center_x)
            if point is None:
                self._timer = SPAWN_RETRY_INTERVAL
                return

            center_x = round(
                self._stage_width
                * point.reference_x
                / self._reference_width
            )
            left = center_x - self._enemy_width // 2
            world_center_x = self._world_offset + center_x
            direction = 1 if player_center_x > world_center_x else -1
            enemy_manager.spawn(
                Enemy(
                    float(self._world_offset + left),
                    float(self._lane_positions[point.lane]),
                    direction,
                    encounter_id=self._encounter_index,
                    stage_index=self._stage_index,
                    enemy_type=encounter.enemy_types[self._spawn_index],
                )
            )
            self._used_spawn_points.add(point.name)
            self._spawn_index += 1
            if self._spawn_index == len(encounter.enemy_types):
                self._phase = "clearing"
            else:
                self._timer = encounter.spawn_interval

    def reset(self) -> None:
        self._encounter_index = 0
        self._spawn_index = 0
        self._phase = "spawning"
        self._timer = self._start_delay
        self._used_spawn_points: set[str] = set()

    def _choose_safe_point(
        self,
        encounter: Encounter,
        player_center_x: float,
    ) -> SpawnPoint | None:
        minimum_distance = (
            (self._player_width + self._enemy_width) / 2
            + self._minimum_clearance
        )
        for point_name in encounter.spawn_point_names:
            if point_name in self._used_spawn_points:
                continue
            point = self._spawn_points[point_name]
            center_x = round(
                self._stage_width
                * point.reference_x
                / self._reference_width
            )
            left = center_x - self._enemy_width // 2
            if left < 0 or left + self._enemy_width > self._stage_width:
                continue
            if (
                abs(self._world_offset + center_x - player_center_x)
                < minimum_distance
            ):
                continue
            return point
        return None
