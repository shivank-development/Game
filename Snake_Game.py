import pygame
import random
import os

# ---------- INIT ----------
pygame.init()
pygame.mixer.init()

# ---------- SCREEN ----------
WIDTH, HEIGHT = 600, 400
BLOCK = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - No Border Wall")

# ---------- COLORS ----------
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GRAY = (120, 120, 120)

# ---------- CLOCK ----------
clock = pygame.time.Clock()

# ---------- LOAD IMAGES ----------
snake_frames = [
    pygame.transform.scale(pygame.image.load("snake1.png"), (BLOCK, BLOCK)),
    pygame.transform.scale(pygame.image.load("snake2.png"), (BLOCK, BLOCK))
]
food_img = pygame.transform.scale(
    pygame.image.load("food.jpg"), (BLOCK, BLOCK)
)

# ---------- SOUNDS ----------
eat_sound = pygame.mixer.Sound("eat.wav")
gameover_sound = pygame.mixer.Sound("gameover.wav")
pygame.mixer.music.load("bg_music.mp3")
pygame.mixer.music.play(-1)

# ---------- FONT ----------
font = pygame.font.SysFont(None, 28)
big_font = pygame.font.SysFont(None, 48)

# ---------- HIGHSCORE ----------
def get_highscore():
    if not os.path.exists("highscore.txt"):
        return 0
    with open("highscore.txt", "r") as f:
        return int(f.read())

def save_highscore(score):
    if score > get_highscore():
        with open("highscore.txt", "w") as f:
            f.write(str(score))

# ---------- DRAW ----------
def draw_snake(snake, frame):
    for pos in snake:
        screen.blit(snake_frames[frame], pos)

def draw_obstacles(obstacles):
    for o in obstacles:
        pygame.draw.rect(screen, GRAY, (*o, BLOCK, BLOCK))

# ---------- GAME LOOP ----------
def gameLoop():
    speed = 3
    level = 1
    frame = 0

    x, y = WIDTH // 2, HEIGHT // 2
    dx, dy = 0, 0

    snake = []
    snake_len = 1

    foodx = random.randrange(0, WIDTH, BLOCK)
    foody = random.randrange(0, HEIGHT, BLOCK)

    obstacles = [
        (200, 200), (220, 200), (240, 200),
        (300, 100), (300, 120), (300, 140)
    ]

    game_over = False
    game_close = False

    while not game_over:

        # ----- GAME OVER -----
        while game_close:
            screen.fill(BLACK)
            screen.blit(big_font.render("GAME OVER", True, RED), (200, 120))
            screen.blit(font.render("C-Play Again | Q-Quit", True, WHITE), (190, 180))
            screen.blit(font.render(f"Score: {snake_len-1}", True, WHITE), (250, 220))
            pygame.display.update()

            for e in pygame.event.get():
                if e.type == pygame.KEYDOWN:
                    if e.key == pygame.K_q:
                        save_highscore(snake_len-1)
                        game_over = True
                        game_close = False
                    if e.key == pygame.K_c:
                        gameLoop()

        # ----- EVENTS -----
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                save_highscore(snake_len-1)
                game_over = True

            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_LEFT:
                    dx, dy = -BLOCK, 0
                elif e.key == pygame.K_RIGHT:
                    dx, dy = BLOCK, 0
                elif e.key == pygame.K_UP:
                    dx, dy = 0, -BLOCK
                elif e.key == pygame.K_DOWN:
                    dx, dy = 0, BLOCK

        # ----- MOVE -----
        x += dx
        y += dy

        # ----- SCREEN EDGE COLLISION -----
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            gameover_sound.play()
            game_close = True

        screen.fill(BLACK)

        # ----- FOOD -----
        screen.blit(food_img, (foodx, foody))

        head = (x, y)
        snake.append(head)
        if len(snake) > snake_len:
            snake.pop(0)

        # ----- SELF COLLISION -----
        if head in snake[:-1]:
            gameover_sound.play()
            game_close = True

        # ----- OBSTACLE COLLISION -----
        if head in obstacles:
            gameover_sound.play()
            game_close = True

        draw_obstacles(obstacles)

        # ----- EAT FOOD -----
        if head == (foodx, foody):
            eat_sound.play()
            foodx = random.randrange(0, WIDTH, BLOCK)
            foody = random.randrange(0, HEIGHT, BLOCK)
            snake_len += 1

            if snake_len % 5 == 0:
                level += 1
                speed += 2

        # ----- ANIMATION -----
        frame = (frame + 1) % len(snake_frames)
        draw_snake(snake, frame)

        # ----- HUD -----
        screen.blit(font.render(f"Score: {snake_len-1}", True, WHITE), (10, 5))
        screen.blit(font.render(f"Level: {level}", True, WHITE), (110, 5))
        screen.blit(font.render(f"High: {get_highscore()}", True, WHITE), (210, 5))

        pygame.display.update()
        clock.tick(speed)

    pygame.quit()
    quit()

# ---------- START ----------
gameLoop()
