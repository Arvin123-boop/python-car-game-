
import pygame
import random

# Initialize pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 800
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Car Racing Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Clock
clock = pygame.time.Clock()
FPS = 60

# Player car
player_width, player_height = 50, 100
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - player_height - 20
player_speed = 7

# Enemy cars
enemy_width, enemy_height = 50, 100
enemy_speed = 5
enemies = []

SPAWN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN_EVENT, 1500)

# Score
score = 0
font = pygame.font.SysFont(None, 36)

def draw_window():
    win.fill(WHITE)
    # Draw player
    pygame.draw.rect(win, BLUE, (player_x, player_y, player_width, player_height))
    # Draw enemies
    for ex, ey in enemies:
        pygame.draw.rect(win, RED, (ex, ey, enemy_width, enemy_height))
    # Draw score
    score_text = font.render(f"Score: {score}", True, BLACK)
    win.blit(score_text, (10, 10))
    pygame.display.update()

run = True
while run:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == SPAWN_EVENT:
            ex = random.randint(0, WIDTH - enemy_width)
            ey = -enemy_height
            enemies.append([ex, ey])

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x - player_speed > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x + player_speed + player_width < WIDTH:
        player_x += player_speed

    # Move enemies
    for enemy in enemies:
        enemy[1] += enemy_speed

    # Check collision
    for enemy in enemies:
        if (player_x < enemy[0] + enemy_width and
            player_x + player_width > enemy[0] and
            player_y < enemy[1] + enemy_height and
            player_y + player_height > enemy[1]):
            run = False

    # Remove off-screen enemies
    enemies = [e for e in enemies if e[1] < HEIGHT]

    # Increase score
    score += 1

    draw_window()

pygame.quit()
