import pygame
import math

pygame.init()

WIDTH = 1000
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("OMNITRIX SIMULATOR")

clock = pygame.time.Clock()

BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# ================= IMAGES =================

OMNITRIX = pygame.image.load("images/OMNITRIX.jpg").convert_alpha()
OMNITRIX = pygame.transform.scale(OMNITRIX, (350, 350))

ACTIVE_OMNITRIX = pygame.image.load("images/ACTIVE_OMNITRIX.png").convert_alpha()
ACTIVE_OMNITRIX = pygame.transform.scale(ACTIVE_OMNITRIX, (350, 350))

DISCHARGE_OMNITRIX = pygame.image.load("images/DISCHARGE_OMNITRIX.PNG").convert_alpha()
DISCHARGE_OMNITRIX = pygame.transform.scale(DISCHARGE_OMNITRIX, (350, 350))

DIAMONDHEAD = pygame.image.load("images/DIAMONDHEAD_1.png").convert_alpha()
DIAMONDHEAD = pygame.transform.scale(DIAMONDHEAD, (220, 220))

HEATBLAST = pygame.image.load("images/HEATBLAST_1.png").convert_alpha()
HEATBLAST = pygame.transform.scale(HEATBLAST, (220, 220))

FOURARMS = pygame.image.load("images/FOURARMS_1.png").convert_alpha()
FOURARMS = pygame.transform.scale(FOURARMS, (220, 220))

CANONBOLT = pygame.image.load("images/CANONBOLT_1.png").convert_alpha()
CANONBOLT = pygame.transform.scale(CANONBOLT, (220, 220))

XLR8 = pygame.image.load("images/XLR8_1.png").convert_alpha()
XLR8 = pygame.transform.scale(XLR8, (220, 220))

# ================= ALIENS =================

aliens = [
    DIAMONDHEAD,
    HEATBLAST,
    FOURARMS,
    CANONBOLT,
    XLR8
]

selected = 0

# ================= STATES =================

select_mode = False
active_mode = False
discharge_mode = False

flash = False
flash_alpha = 0

active_start_time = 0
discharge_start_time = 0

running = True

while running:

    clock.tick(60)

    current_time = pygame.time.get_ticks()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE:

                # Show hologram
                if not select_mode and not active_mode and not discharge_mode:

                    select_mode = True

                # Transform
                elif select_mode:

                    select_mode = False

                    flash = True
                    flash_alpha = 255

                    active_mode = True
                    active_start_time = current_time

            if select_mode:

                if event.key == pygame.K_RIGHT:
                    selected = (selected + 1) % len(aliens)

                if event.key == pygame.K_LEFT:
                    selected = (selected - 1) % len(aliens)

    # ================= TIMERS =================

    if active_mode:

        if current_time - active_start_time >= 5000:

            active_mode = False

            discharge_mode = True
            discharge_start_time = current_time

    if discharge_mode:

        if current_time - discharge_start_time >= 5000:

            discharge_mode = False

    # ================= DRAW =================

    screen.fill(BLACK)

    center_x = WIDTH // 2
    center_y = HEIGHT // 2

    alien_image = aliens[selected]

    float_y = math.sin(
        pygame.time.get_ticks() * 0.005
    ) * 10

    # ================= NORMAL =================

    if not select_mode and not active_mode and not discharge_mode:

        screen.blit(
            OMNITRIX,
            (center_x - 175, center_y - 175)
        )

    # ================= HOLOGRAM MODE =================

    if select_mode:

        screen.blit(
            OMNITRIX,
            (center_x - 175, center_y - 175)
        )

        glow_surface = pygame.Surface(
            (180, 180),
            pygame.SRCALPHA
        )

        pygame.draw.circle(
            glow_surface,
            (0, 255, 0, 60),
            (90, 90),
            80
        )

        screen.blit(
            glow_surface,
            (center_x - 90, center_y - 170)
        )

        pygame.draw.circle(
            screen,
            GREEN,
            (center_x, center_y - 80),
            75,
            4
        )

        hologram = alien_image.copy()
        hologram.set_alpha(150)

        screen.blit(
            hologram,
            (
                center_x - hologram.get_width() // 2,
                center_y - 320 + float_y
            )
        )

    # ================= ACTIVE =================

    if active_mode:

        screen.blit(
            ACTIVE_OMNITRIX,
            (center_x - 175, center_y - 175)
        )

    # ================= DISCHARGE =================

    if discharge_mode:

        screen.blit(
            DISCHARGE_OMNITRIX,
            (center_x - 175, center_y - 175)
        )

        if (current_time // 250) % 2 == 0:

            red_overlay = pygame.Surface(
                (WIDTH, HEIGHT)
            )

            red_overlay.fill(RED)
            red_overlay.set_alpha(70)

            screen.blit(
                red_overlay,
                (0, 0)
            )

    # ================= GREEN FLASH =================

    if flash:

        overlay = pygame.Surface(
            (WIDTH, HEIGHT)
        )

        overlay.fill(GREEN)
        overlay.set_alpha(flash_alpha)

        screen.blit(
            overlay,
            (0, 0)
        )

        flash_alpha -= 15

        if flash_alpha <= 0:
            flash = False

    pygame.display.flip()

pygame.quit()