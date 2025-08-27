import pygame
import sys

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 800, 600
FPS = 60
GRAVITY = 0.5
JUMP_STRENGTH = -10
PLAYER_SPEED = 5
MAX_JUMPS = 2

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("I Sort of Know What I'm Doing")
clock = pygame.time.Clock()

# Player setup
player = pygame.Rect(100, 500, 50, 50)
player_vel_y = 0
jumps_left = MAX_JUMPS
jumped_pressed_last_frame = False

# Ground/platforms
ground = pygame.Rect(0, HEIGHT - 50, WIDTH, 50)
platforms = [
    ground,
    pygame.Rect(300, 400, 200, 20),
    pygame.Rect(100, 300, 150, 20),
    pygame.Rect(550, 250, 200, 20),
]

# Game loop
running = True
while running:
    clock.tick(FPS)

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Movement input
    keys = pygame.key.get_pressed()
    dx = 0
    if keys[pygame.K_LEFT]:
        dx = -PLAYER_SPEED
    if keys[pygame.K_RIGHT]:
        dx = PLAYER_SPEED

    jump_pressed = keys[pygame.K_SPACE]
    if jump_pressed and not jumped_pressed_last_frame:
        if jumps_left > 0:
            player_vel_y = JUMP_STRENGTH
            jumps_left -= 1
    jumped_pressed_last_frame = jump_pressed

    # Apply horizontal movement
    player.x += dx

    # Horizontal collisions
    for plat in platforms:
        if player.colliderect(plat):
            if dx > 0:  # moving right
                player.right = plat.left
            elif dx < 0:  # moving left
                player.left = plat.right

    # Apply gravity
    player_vel_y += GRAVITY
    player.y += player_vel_y

    # Vertical collisions
    on_ground = False
    for plat in platforms:
        if player.colliderect(plat):
            if player_vel_y > 0:  # falling
                player.bottom = plat.top
                player_vel_y = 0
                on_ground = True
                jumps_left = MAX_JUMPS
            elif player_vel_y < 0:  # jumping upward
                player.top = plat.bottom
                player_vel_y = 0

    # Drawing
    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, player)
    for plat in platforms:
        pygame.draw.rect(screen, GREEN, plat)
    pygame.display.flip()

# Quit
pygame.quit()
sys.exit()
