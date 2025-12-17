import pygame
import random
from typing import Tuple, List

# Константы экрана
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE
BOARD_BACKGROUND_COLOR = (0, 0, 0)

# Направления движения
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)


class GameObject:
    """Базовый класс для игровых объектов."""

    def __init__(self, position: Tuple[int, int], body_color: Tuple[int, int, int]):
        self.position = position
        self.body_color = body_color

    def draw(self, surface):
        """Метод отрисовки объекта на экране. Переопределяется в дочерних классах."""
        pass


class Apple(GameObject):
    """Класс яблока."""

    def __init__(self):
        super().__init__(position=(0, 0), body_color=(255, 0, 0))
        self.randomize_position()

    def randomize_position(self):
        """Устанавливает случайную позицию яблока на игровом поле."""
        x = random.randint(0, GRID_WIDTH - 1) * GRID_SIZE
        y = random.randint(0, GRID_HEIGHT - 1) * GRID_SIZE
        self.position = (x, y)

    def draw(self, surface):
        pygame.draw.rect(surface, self.body_color,
                         pygame.Rect(self.position[0], self.position[1], GRID_SIZE, GRID_SIZE))


class Snake(GameObject):
    """Класс змейки."""

    def __init__(self):
        center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        super().__init__(position=center, body_color=(0, 255, 0))
        self.length = 1
        self.positions: List[Tuple[int, int]] = [center]
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.last = None

    def get_head_position(self):
        """Возвращает позицию головы змейки."""
        return self.positions[0]

    def update_direction(self):
        """Обновляет направление движения змейки, избегая разворота на 180°."""
        opposite = (-self.direction[0], -self.direction[1])
        if self.next_direction != opposite:
            self.direction = self.next_direction

    def move(self):
        """Перемещает змейку на одну клетку."""
        head_x, head_y = self.get_head_position()
        dx, dy = self.direction
        new_head = ((head_x + dx * GRID_SIZE) % SCREEN_WIDTH,
                    (head_y + dy * GRID_SIZE) % SCREEN_HEIGHT)

        # Проверка столкновения с собой
        if new_head in self.positions[2:]:
            self.reset()
        else:
            self.positions.insert(0, new_head)
            if len(self.positions) > self.length:
                self.last = self.positions.pop()
            else:
                self.last = None

    def reset(self):
        """Сбрасывает змейку в начальное состояние."""
        center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.length = 1
        self.positions = [center]
        self.direction = random.choice([UP, DOWN, LEFT, RIGHT])
        self.next_direction = self.direction
        self.last = None

    def draw(self, surface):
        """Отрисовывает змейку на экране, затирая предыдущий хвост."""
        if self.last:
            pygame.draw.rect(surface, BOARD_BACKGROUND_COLOR,
                             pygame.Rect(self.last[0], self.last[1], GRID_SIZE, GRID_SIZE))
        for pos in self.positions:
            pygame.draw.rect(surface, self.body_color,
                             pygame.Rect(pos[0], pos[1], GRID_SIZE, GRID_SIZE))


def handle_keys(snake: Snake):
    """Обрабатывает нажатия клавиш и задаёт новое направление."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                snake.next_direction = UP
            elif event.key == pygame.K_DOWN:
                snake.next_direction = DOWN
            elif event.key == pygame.K_LEFT:
                snake.next_direction = LEFT
            elif event.key == pygame.K_RIGHT:
                snake.next_direction = RIGHT


def main():
    """Основной игровой цикл."""
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Изгиб Питона")
    clock = pygame.time.Clock()

    snake = Snake()
    apple = Apple()

    while True:
        handle_keys(snake)
        snake.update_direction()
        snake.move()

        # Проверка поедания яблока
        if snake.get_head_position() == apple.position:
            snake.length += 1
            apple.randomize_position()

        # Отрисовка
        screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw(screen)
        snake.draw(screen)
        pygame.display.update()
        clock.tick(20)  # ограничиваем скорость до 20 кадров в секунду


if __name__ == "__main__":
    main()
