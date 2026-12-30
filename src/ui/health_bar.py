import pygame


class HealthBar:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.max_health = 300
        self.health = self.max_health
        self.displayed_health = float(self.max_health)
        self.animation_speed = 60.0
        self.width = 276
        self.height = 16
        self.colors = (
            (37, 211, 102),
            (245, 211, 40),
            (242, 140, 40),
        )
        self.label_font = pygame.font.SysFont("arial", 18, bold=True)
        self.health_font = pygame.font.SysFont("arial", 16, bold=True)

    def take_damage(self, amount: int) -> None:
        if amount < 0:
            raise ValueError("El daño no puede ser negativo.")
        self.health = max(0, self.health - amount)

    def heal(self, amount: int = 1) -> None:
        if amount < 0:
            raise ValueError("La curación no puede ser negativa.")
        self.health = min(self.max_health, self.health + amount)

    def reset(self) -> None:
        self.health = self.max_health
        self.displayed_health = float(self.max_health)

    def update(self, delta_time: float) -> None:
        if delta_time < 0:
            raise ValueError("El tiempo de actualización no puede ser negativo.")
        step = self.animation_speed * delta_time
        if self.displayed_health > self.health:
            self.displayed_health = max(self.health, self.displayed_health - step)
        elif self.displayed_health < self.health:
            self.displayed_health = min(self.health, self.displayed_health + step)

    def _health_color(self) -> tuple[int, int, int]:
        if self.displayed_health > self.max_health * 2 / 3:
            return self.colors[0]
        if self.displayed_health > self.max_health / 3:
            return self.colors[1]
        return self.colors[2]

    def draw(self, screen: pygame.Surface) -> None:
        if self.displayed_health <= 0:
            return

        player_label = self.label_font.render("PLAYER 1", True, (255, 255, 255))
        screen.blit(player_label, (self.x, self.y - 25))

        health_label = self.health_font.render(
            f"{self.health}/{self.max_health} VIDA",
            True,
            self._health_color(),
        )
        screen.blit(
            health_label,
            health_label.get_rect(
                topright=(screen.get_width() - self.x, self.y - 24)
            ),
        )

        bar_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, (40, 40, 40), bar_rect)
        fill_width = round(self.width * self.displayed_health / self.max_health)
        if fill_width > 0:
            fill_rect = pygame.Rect(
                self.x,
                self.y,
                fill_width,
                self.height,
            )
            pygame.draw.rect(screen, self._health_color(), fill_rect)
        pygame.draw.rect(screen, (255, 255, 255), bar_rect, 2)
