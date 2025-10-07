import pygame
import time
import lever1
import lever2
import lever3

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Museum Adventure")
clock = pygame.time.Clock()

khoidau_bg = pygame.transform.scale(pygame.image.load("hinhanhbaotang/khoidau.png"), (WIDTH, HEIGHT))
donat_bg = pygame.transform.scale(pygame.image.load("hinhanhbaotang/donat.png"), (WIDTH, HEIGHT))
hoanthanh_bg = pygame.transform.scale(pygame.image.load("hinhanhbaotang/hoanthanh.jpg"), (WIDTH, HEIGHT))

player = pygame.Rect(100, 420, 40, 40)
BLUE = (0, 191, 255)

binh_rect = pygame.Rect(400, 370, 70, 100)
trong_rect = pygame.Rect(540, 370, 70, 100)
ghe_rect = pygame.Rect(670, 380, 70, 100)

bg_state = "khoidau"
transition_progress = 0
transition_speed = 4
started_moving = False

level_done = {"lever1": False, "lever2": False, "lever3": False}
all_done = False
fade_to_complete = 0
font = pygame.font.SysFont("consolas", 60, bold=True)

def blend_background(base, overlay, alpha):
    blended = base.copy()
    overlay_copy = overlay.copy()
    overlay_copy.set_alpha(alpha)
    blended.blit(overlay_copy, (0,0))
    return blended

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    speed = 4
    moved = False
    if keys[pygame.K_LEFT]:
        player.x -= speed; moved = True
    if keys[pygame.K_RIGHT]:
        player.x += speed; moved = True
    if keys[pygame.K_UP]:
        player.y -= speed; moved = True
    if keys[pygame.K_DOWN]:
        player.y += speed; moved = True
    player.clamp_ip(screen.get_rect())

    # khi bắt đầu di chuyển thì fade khoidau -> donat dần dần
    if bg_state == "khoidau" and moved:
        started_moving = True
        transition_progress = min(255, transition_progress + transition_speed)
        if transition_progress >= 255:
            bg_state = "donat"

    # vẽ nền
    if bg_state == "khoidau" and started_moving:
        screen.blit(blend_background(khoidau_bg, donat_bg, transition_progress), (0,0))
    elif bg_state == "khoidau":
        screen.blit(khoidau_bg, (0,0))
    elif bg_state == "donat":
        screen.blit(donat_bg, (0,0))
    elif bg_state == "hoanthanh":
        fade_to_complete = min(255, fade_to_complete + 2)
        screen.blit(blend_background(donat_bg, hoanthanh_bg, fade_to_complete), (0,0))

    # vẽ player
    pygame.draw.rect(screen, BLUE, player, border_radius=6)

    # va chạm khi ở donat
    if bg_state == "donat" and not all_done:
        if player.colliderect(binh_rect) and not level_done["lever1"]:
            result = lever1.lever1()
            # luôn về donat (đảm bảo hiển thị)
            bg_state = "donat"
            transition_progress = 255
            # xử lý kết quả
            if result == "win":
                level_done["lever1"] = True
                player.x -= 80   # lùi ra tránh kích hoạt liên tục
            elif result == "quit":
                running = False
                break
            else:
                # lose: lùi nhẹ để tránh vào lại ngay
                player.x -= 60

        elif player.colliderect(trong_rect) and not level_done["lever2"]:
            result = lever2.lever2()
            bg_state = "donat"
            transition_progress = 255
            if result == "win":
                level_done["lever2"] = True
                player.x -= 80
            elif result == "quit":
                running = False
                break
            else:
                player.x -= 60

        elif player.colliderect(ghe_rect) and not level_done["lever3"]:
            result = lever3.lever3()
            bg_state = "donat"
            transition_progress = 255
            if result == "win":
                level_done["lever3"] = True
                player.x -= 80
            elif result == "quit":
                running = False
                break
            else:
                player.x -= 60

    # nếu hoàn thành cả 3 thì fade từ donat -> hoanthanh chậm
    if all(level_done.values()) and not all_done:
        all_done = True
        bg_state = "hoanthanh"
        fade_to_complete = 0
        win_time = time.time()

    if bg_state == "hoanthanh" and fade_to_complete >= 255:
        win_text = font.render("YOU WIN!", True, (255,255,255))
        screen.blit(win_text, (WIDTH//2 - win_text.get_width()//2, HEIGHT//2 - 40))
        if time.time() - win_time > 4:
            running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
