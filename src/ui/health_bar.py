import pygame


class HealthBar:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y
        self.max_health = 3
        self.health = self.max_health
        self.width = 90
        self.height = 16
        self.gap = 3
        self.colors = (
            (37, 211, 102),
            (245, 211, 40),
            (242, 140, 40),
        )
        self.label_font = pygame.font.SysFont("arial", 18, bold=True)
        self.health_font = pygame.font.SysFont("arial", 16, bold=True)

    def take_damage(self) -> None:
        if self.health > 0:
            self.health -= 1

    def heal(self) -> None:
        if self.health < self.max_health:
            self.health += 1

    def draw(self, screen: pygame.Surface) -> None:
        if self.health <= 0:
            return

        player_label = self.label_font.render("PLAYER 1", True, (255, 255, 255))
        screen.blit(player_label, (self.x, self.y - 25))

        health_color = self.colors[self.max_health - self.health]
        health_label = self.health_font.render(
            f"x{self.health} VIDA",
            True,
            health_color,
        )
        screen.blit(
            health_label,
            health_label.get_rect(
                topright=(screen.get_width() - self.x, self.y - 24)
            ),
        )

        for index in range(self.max_health):
            bar_rect = pygame.Rect(
                self.x + index * (self.width + self.gap),
                self.y,
                self.width,
                self.height,
            )
            pygame.draw.rect(screen, (40, 40, 40), bar_rect)
            if index < self.health:
                pygame.draw.rect(screen, self.colors[index], bar_rect)
            pygame.draw.rect(screen, (255, 255, 255), bar_rect, 2)
