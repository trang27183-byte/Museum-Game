import pygame
import random
from pygame.locals import *

def lever2():
    pygame.init()
    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.get_surface()
    if screen is None:
        screen = pygame.display.set_mode((WIDTH, HEIGHT))

    clock = pygame.time.Clock()
    bg = pygame.image.load("lever2/mapdanhgiac.png")
    bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))
    player_img = pygame.transform.scale(pygame.image.load("lever2/ngua.png"), (100,100))

    obstacles_info = [
        {"img": pygame.transform.scale(pygame.image.load("lever2/dalan.png"), (100,100)), "speed": 3},
        {"img": pygame.transform.scale(pygame.image.load("lever2/lua.png"), (100,100)), "speed": 5},
        {"img": pygame.transform.scale(pygame.image.load("lever2/ten.png"), (100,100)), "speed": 8}
    ]

    player = pygame.Rect(50, HEIGHT // 2, 100, 100)
    player_speed = 7
    obstacles = []
    score = 0
    font = pygame.font.SysFont("arial", 30)
    win_font = pygame.font.SysFont("arial", 60)
    SPAWN_EVENT = pygame.USEREVENT + 1
    pygame.time.set_timer(SPAWN_EVENT, 1200)

    game_over = False
    win_game = False
    timer_start = 0
    HITBOX_SCALE = 0.7

    def shrink_rect(rect, scale):
        new_width = int(rect.width * scale)
        new_height = int(rect.height * scale)
        new_x = rect.x + (rect.width - new_width) // 2
        new_y = rect.y + (rect.height - new_height) // 2
        return pygame.Rect(new_x, new_y, new_width, new_height)

    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == QUIT:
                return "quit"
            if event.type == SPAWN_EVENT and not game_over and not win_game:
                chosen = random.choice(obstacles_info)
                obstacle_img = chosen["img"]
                obstacle_height = obstacle_img.get_height()
                y_pos = random.randint(0, HEIGHT - obstacle_height)
                rect = pygame.Rect(WIDTH, y_pos, 100, 100)
                obstacles.append({"img": obstacle_img, "rect": rect, "speed": chosen["speed"]})

        keys = pygame.key.get_pressed()
        if not game_over and not win_game:
            if keys[K_UP] and player.top > 0:
                player.y -= player_speed
            if keys[K_DOWN] and player.bottom < HEIGHT:
                player.y += player_speed

            for obs in obstacles[:]:
                obs["rect"].x -= obs["speed"]
                if obs["rect"].right < 0:
                    obstacles.remove(obs)
                    score += 1
                if shrink_rect(player, HITBOX_SCALE).colliderect(shrink_rect(obs["rect"], HITBOX_SCALE)):
                    game_over = True
                    timer_start = pygame.time.get_ticks()

            if score >= 10:
                win_game = True
                timer_start = pygame.time.get_ticks()

        # draw
        screen.blit(bg, (0,0))
        screen.blit(player_img, (player.x, player.y))
        for obs in obstacles:
            screen.blit(obs["img"], (obs["rect"].x, obs["rect"].y))
        score_text = font.render(f"Score: {score}", True, (255,255,255))
        screen.blit(score_text, (10,10))

        if game_over:
            over_text = win_font.render("GAME OVER", True, (255,0,0))
            screen.blit(over_text, (WIDTH//2 - 150, HEIGHT//2 - 30))
            # đợi 2 giây rồi trả về lose
            if pygame.time.get_ticks() - timer_start > 2000:
                return "lose"
        elif win_game:
            win_text = win_font.render("YOU WIN!", True, (0,255,0))
            screen.blit(win_text, (WIDTH//2 - 130, HEIGHT//2 - 30))
            if pygame.time.get_ticks() - timer_start > 2000:
                return "win"

        pygame.display.flip()
