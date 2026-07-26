import random

import pygame

WINDOW_SIZE = 600
NUM_BLOCKS = 20
BLOCK_SIZE = WINDOW_SIZE // NUM_BLOCKS


class Game:
    def __init__(self):
        self.init()

    def init(self):
        self.snake = [(0, 0)]
        self.direction = "right"
        self.respawn_food()

    def respawn_food(self):
        self.food_x = random.randrange(0, WINDOW_SIZE, BLOCK_SIZE)
        self.food_y = random.randrange(0, WINDOW_SIZE, BLOCK_SIZE)


pygame.init()
screen = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
clock = pygame.time.Clock()
running = True

game = Game()

while running:
    for event in pygame.event.get():
        match event.type:
            case pygame.QUIT:
                running = False
            case pygame.KEYDOWN:
                match event.key:
                    case pygame.K_RIGHT:
                        if len(game.snake) == 1 or game.direction != "left":
                            game.direction = "right"
                    case pygame.K_LEFT:
                        if len(game.snake) == 1 or game.direction != "right":
                            game.direction = "left"
                    case pygame.K_DOWN:
                        if len(game.snake) == 1 or game.direction != "up":
                            game.direction = "down"
                    case pygame.K_UP:
                        if len(game.snake) == 1 or game.direction != "down":
                            game.direction = "up"

    # Render
    screen.fill("black")
    pygame.draw.rect(screen, "red", (game.food_x, game.food_y, BLOCK_SIZE, BLOCK_SIZE))
    for left, top in game.snake:
        pygame.draw.rect(screen, "green", (left, top, BLOCK_SIZE, BLOCK_SIZE))
    pygame.display.flip()

    # Update logic
    head_left, head_top = game.snake[-1]
    new_head = None
    if game.direction == "right":
        new_head = (head_left + BLOCK_SIZE, head_top)
    elif game.direction == "left":
        new_head = (head_left - BLOCK_SIZE, head_top)
    elif game.direction == "down":
        new_head = (head_left, head_top + BLOCK_SIZE)
    elif game.direction == "up":
        new_head = (head_left, head_top - BLOCK_SIZE)

    assert new_head is not None

    new_head_left, new_head_top = new_head

    is_touching_self = False
    for left, top in game.snake[:-1]:
        if new_head_left == left and new_head_top == top:
            is_touching_self = True
            break

    if is_touching_self or (
        new_head_left < 0
        or new_head_left == WINDOW_SIZE
        or new_head_top < 0
        or new_head_top == WINDOW_SIZE
    ):
        game.init()
    else:
        if new_head_left == game.food_x and new_head_top == game.food_y:
            game.snake.append(new_head)
            game.respawn_food()
        else:
            game.snake.append(new_head)
            game.snake.pop(0)

    clock.tick(5)

pygame.quit()
