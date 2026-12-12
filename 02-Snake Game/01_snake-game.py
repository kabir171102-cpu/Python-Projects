import random
import sys
from pathlib import Path

import pygame


WINDOW_WIDTH = 900
WINDOW_HEIGHT = 980
BOARD_WIDTH = 30
BOARD_HEIGHT = 30
TITLE_BAR_HEIGHT = 50
BOARD_MIN_TOP = TITLE_BAR_HEIGHT + 115
MAX_CELL_SIZE = 32
FPS = 60

BACKGROUND = (13, 17, 24)
PANEL = (22, 28, 38)
BOARD_BACKGROUND = (17, 23, 31)
GRID_COLOR = (29, 37, 48)
BOARD_BORDER = (60, 74, 92)
SNAKE_HEAD = (124, 255, 113)
SNAKE_BODY = (66, 199, 92)
SNAKE_OUTLINE = (45, 130, 67)
FOOD = (255, 76, 91)
FOOD_SHADOW = (112, 35, 47)
TEXT = (242, 245, 250)
MUTED_TEXT = (150, 158, 170)
ACCENT = (91, 174, 255)
SCORE_ACCENT = (255, 110, 117)
GAME_OVER = (255, 107, 107)

HIGH_SCORE_FILE = Path(__file__).with_name("snake_high_score.txt")


class SnakeGame:
    def __init__(self) -> None:
        pygame.init()
        pygame.display.set_caption("Snake")
        self.screen = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT), pygame.RESIZABLE
        )
        self.clock = pygame.time.Clock()
        self.title_font = pygame.font.SysFont("arial", 24, bold=True)
        self.large_font = pygame.font.SysFont("arial", 38, bold=True)
        self.medium_font = pygame.font.SysFont("arial", 28, bold=True)
        self.small_font = pygame.font.SysFont("arial", 18)
        self.label_font = pygame.font.SysFont("arial", 14, bold=True)

        self.state = "menu"
        self.high_score = self.load_high_score()
        self.reset()

    def load_high_score(self) -> int:
        try:
            return max(0, int(HIGH_SCORE_FILE.read_text(encoding="utf-8").strip()))
        except (OSError, ValueError):
            return 0

    def save_high_score(self) -> None:
        try:
            HIGH_SCORE_FILE.write_text(str(self.high_score), encoding="utf-8")
        except OSError:
            pass

    def reset(self) -> None:
        center_x = BOARD_WIDTH // 2
        center_y = BOARD_HEIGHT // 2
        self.snake = [
            (center_x, center_y),
            (center_x - 1, center_y),
            (center_x - 2, center_y),
        ]
        self.direction = (1, 0)
        self.pending_direction = (1, 0)
        self.direction_locked = False
        self.score = 0
        self.move_delay = 115
        self.move_timer = 0
        self.food = self.create_food()

    def create_food(self) -> tuple[int, int] | None:
        occupied = set(self.snake)
        available = [
            (x, y)
            for y in range(BOARD_HEIGHT)
            for x in range(BOARD_WIDTH)
            if (x, y) not in occupied
        ]
        return random.choice(available) if available else None

    def start_game(self) -> None:
        self.reset()
        self.state = "playing"

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit_game()

            if event.type in (pygame.VIDEORESIZE, pygame.WINDOWSIZECHANGED):
                self.screen = pygame.display.get_surface()

            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_q):
                    self.quit_game()

                if self.state == "menu":
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        self.start_game()

                elif self.state == "playing":
                    if event.key == pygame.K_p:
                        self.state = "paused"
                    elif event.key in (pygame.K_UP, pygame.K_w):
                        self.queue_direction((0, -1))
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        self.queue_direction((0, 1))
                    elif event.key in (pygame.K_LEFT, pygame.K_a):
                        self.queue_direction((-1, 0))
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.queue_direction((1, 0))

                elif self.state == "paused":
                    if event.key in (pygame.K_p, pygame.K_RETURN, pygame.K_SPACE):
                        self.state = "playing"

                elif self.state == "game_over":
                    if event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_r):
                        self.start_game()

    @staticmethod
    def quit_game() -> None:
        pygame.quit()
        sys.exit()

    def queue_direction(self, new_direction: tuple[int, int]) -> None:
        if self.direction_locked or new_direction == self.direction:
            return
        if (new_direction[0] + self.direction[0],
                new_direction[1] + self.direction[1]) == (0, 0):
            return
        self.pending_direction = new_direction
        self.direction_locked = True

    def update(self, elapsed_ms: int) -> None:
        if self.state != "playing":
            return

        self.move_timer += elapsed_ms
        if self.move_timer < self.move_delay:
            return

        self.move_timer %= self.move_delay
        self.direction = self.pending_direction
        self.direction_locked = False
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = ((head_x + dx) % BOARD_WIDTH, (head_y + dy) % BOARD_HEIGHT)

        moves_into_tail = new_head == self.snake[-1] and new_head != self.food
        collision = new_head in (self.snake[:-1] if moves_into_tail else self.snake)
        if collision:
            self.end_game()
            return

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 10
            if self.score > self.high_score:
                self.high_score = self.score
                self.save_high_score()
            self.move_delay = max(65, 115 - (self.score // 50) * 5)
            self.food = self.create_food()
            if self.food is None:
                self.end_game()
        else:
            self.snake.pop()

    def end_game(self) -> None:
        self.state = "game_over"
        if self.score > self.high_score:
            self.high_score = self.score
        self.save_high_score()

    def draw_text(
        self,
        text: str,
        font: pygame.font.Font,
        color: tuple[int, int, int],
        center_x: int,
        center_y: int,
    ) -> pygame.Rect:
        surface = font.render(text, True, color)
        rect = surface.get_rect(center=(center_x, center_y))
        self.screen.blit(surface, rect)
        return rect

    def draw_board(self) -> None:
        cell_size, board_size, board_left, board_top = self.board_layout()
        frame_rect = pygame.Rect(
            board_left - 6, board_top - 6, board_size + 12, board_size + 12
        )
        pygame.draw.rect(self.screen, BOARD_BORDER, frame_rect, border_radius=10)
        board_rect = pygame.Rect(board_left, board_top, board_size, board_size)
        pygame.draw.rect(self.screen, BOARD_BACKGROUND, board_rect)

        for x in range(BOARD_WIDTH + 1):
            px = board_left + x * cell_size
            pygame.draw.line(
                self.screen, GRID_COLOR, (px, board_top),
                (px, board_top + board_size), 1,
            )
        for y in range(BOARD_HEIGHT + 1):
            py = board_top + y * cell_size
            pygame.draw.line(
                self.screen, GRID_COLOR, (board_left, py),
                (board_left + board_size, py), 1,
            )

    def board_layout(self) -> tuple[int, int, int, int]:
        width, height = self.screen.get_size()
        cell_size = min(
            MAX_CELL_SIZE,
            max(1, (width - 24) // BOARD_WIDTH),
            max(1, (height - BOARD_MIN_TOP - 12) // BOARD_HEIGHT),
        )
        board_size = cell_size * BOARD_WIDTH
        board_left = (width - board_size) // 2
        board_top = BOARD_MIN_TOP + max(
            0, (height - BOARD_MIN_TOP - board_size) // 2
        )
        return cell_size, board_size, board_left, board_top

    def board_to_pixel(self, grid_x: int, grid_y: int) -> tuple[int, int]:
        cell_size, _, board_left, board_top = self.board_layout()
        return board_left + grid_x * cell_size, board_top + grid_y * cell_size

    def draw_snake(self) -> None:
        cell_size, _, _, _ = self.board_layout()
        inset = max(1, cell_size // 12)
        eye_offset = max(2, cell_size // 3)
        eye_radius = max(1, cell_size // 12)
        for index, (grid_x, grid_y) in enumerate(self.snake):
            px, py = self.board_to_pixel(grid_x, grid_y)
            rect = pygame.Rect(
                px + inset, py + inset, cell_size - 2 * inset, cell_size - 2 * inset
            )
            color = SNAKE_HEAD if index == 0 else SNAKE_BODY
            pygame.draw.rect(
                self.screen, color, rect, border_radius=max(2, cell_size // 3)
            )
            pygame.draw.rect(
                self.screen, SNAKE_OUTLINE, rect, max(1, cell_size // 12),
                border_radius=max(2, cell_size // 3),
            )

        if self.snake:
            head_x, head_y = self.snake[0]
            px, py = self.board_to_pixel(head_x, head_y)
            dx, dy = self.direction
            eye_positions = ((px + eye_offset, py + eye_offset),
                             (px + cell_size - eye_offset, py + eye_offset))
            if dx == 1:
                eye_positions = (
                    (px + cell_size - eye_offset, py + eye_offset),
                    (px + cell_size - eye_offset, py + cell_size - eye_offset),
                )
            elif dx == -1:
                eye_positions = (
                    (px + eye_offset, py + eye_offset),
                    (px + eye_offset, py + cell_size - eye_offset),
                )
            elif dy == -1:
                eye_positions = (
                    (px + eye_offset, py + eye_offset),
                    (px + cell_size - eye_offset, py + eye_offset),
                )
            elif dy == 1:
                eye_positions = (
                    (px + eye_offset, py + cell_size - eye_offset),
                    (px + cell_size - eye_offset, py + cell_size - eye_offset),
                )

            for eye_x, eye_y in eye_positions:
                pygame.draw.circle(
                    self.screen, (20, 25, 30), (eye_x, eye_y), eye_radius
                )

    def draw_food(self) -> None:
        if self.food is None:
            return
        grid_x, grid_y = self.food
        px, py = self.board_to_pixel(grid_x, grid_y)
        cell_size, _, _, _ = self.board_layout()
        center = (px + cell_size // 2, py + cell_size // 2)
        radius = max(3, cell_size * 3 // 8)
        pygame.draw.circle(
            self.screen, FOOD_SHADOW, (center[0], center[1] + 2), radius + 1
        )
        pygame.draw.circle(self.screen, FOOD, center, radius)
        pygame.draw.circle(
            self.screen, (255, 190, 190),
            (center[0] - max(1, radius // 3), center[1] - max(1, radius // 3)),
            max(1, radius // 3),
        )
        pygame.draw.ellipse(
            self.screen, SNAKE_HEAD,
            pygame.Rect(
                px + cell_size // 2, py + cell_size // 8,
                max(3, cell_size // 3), max(2, cell_size // 5),
            ),
        )

    def draw_hud(self) -> None:
        width = self.screen.get_width()
        pygame.draw.rect(self.screen, PANEL, (0, 0, width, TITLE_BAR_HEIGHT))
        pygame.draw.line(
            self.screen, BOARD_BORDER, (0, TITLE_BAR_HEIGHT - 1),
            (width, TITLE_BAR_HEIGHT - 1), 1,
        )
        pygame.draw.circle(self.screen, SNAKE_HEAD, (31, 25), 7)
        self.screen.blit(self.title_font.render("SNAKE", True, TEXT), (47, 11))

        score_panel = pygame.Rect(28, 65, 190, 76)
        best_panel = pygame.Rect(230, 65, 205, 76)
        for panel in (score_panel, best_panel):
            pygame.draw.rect(self.screen, PANEL, panel, border_radius=11)
            pygame.draw.rect(
                self.screen, BOARD_BORDER, panel, 1, border_radius=11
            )

        self.screen.blit(
            self.label_font.render("SCORE", True, MUTED_TEXT), (score_panel.x + 14, 72)
        )
        self.screen.blit(
            self.medium_font.render(str(self.score), True, SCORE_ACCENT),
            (score_panel.x + 14, 91),
        )
        self.screen.blit(
            self.label_font.render("BEST SCORE", True, MUTED_TEXT),
            (best_panel.x + 14, 72),
        )
        self.screen.blit(
            self.medium_font.render(str(self.high_score), True, ACCENT),
            (best_panel.x + 14, 91),
        )

        if self.state == "playing":
            hint = "ARROWS / WASD  MOVE     P  PAUSE"
        elif self.state == "paused":
            hint = "PAUSED     P  RESUME"
        elif self.state == "game_over":
            hint = "R / ENTER  PLAY AGAIN"
        else:
            hint = "ENTER  START"
        hint_surface = self.label_font.render(hint, True, MUTED_TEXT)
        self.screen.blit(
            hint_surface,
            hint_surface.get_rect(
                midright=(width - 26, 103)
            ),
        )

    def draw_overlay(self, title: str, subtitle: str, title_color: tuple[int, int, int]) -> None:
        _, board_size, board_left, board_top = self.board_layout()
        overlay = pygame.Surface((board_size, board_size), pygame.SRCALPHA)
        overlay.fill((8, 10, 14, 205))
        self.screen.blit(overlay, (board_left, board_top))
        center_x = board_left + board_size // 2
        center_y = board_top + board_size // 2
        self.draw_text(title, self.large_font, title_color, center_x, center_y - 30)
        self.draw_text(subtitle, self.small_font, TEXT, center_x, center_y + 25)

    def draw(self) -> None:
        self.screen.fill(BACKGROUND)
        self.draw_hud()
        self.draw_board()
        self.draw_food()
        self.draw_snake()

        if self.state == "menu":
            self.draw_overlay("SNAKE", "Press Enter or Space to start", TEXT)
        elif self.state == "paused":
            self.draw_overlay("PAUSED", "Press P or Enter to resume", ACCENT)
        elif self.state == "game_over":
            self.draw_overlay(
                "GAME OVER",
                f"Score: {self.score}  |  Press R or Enter to restart",
                GAME_OVER,
            )

        pygame.draw.rect(self.screen, BOARD_BORDER, self.screen.get_rect(), 1)
        pygame.display.flip()

    def run(self) -> None:
        while True:
            elapsed_ms = self.clock.tick(FPS)
            self.handle_events()
            self.update(elapsed_ms)
            self.draw()


if __name__ == "__main__":
    SnakeGame().run()