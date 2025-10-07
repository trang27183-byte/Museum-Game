import pygame
import time

pygame.init()

# ===== Cấu hình cơ bản =====
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Hành trình làm gốm")
clock = pygame.time.Clock()

# ===== Hàm load ảnh có scale =====
def load_scaled(path, width=None, height=None):
    img = pygame.image.load(path).convert_alpha()
    if width and height:
        img = pygame.transform.scale(img, (width, height))
    return img

# ===== Load ảnh =====
bg = load_scaled("lever1/mapbinhgom.png", WIDTH, HEIGHT)
datset_img = load_scaled("lever1/datset.png", 90, 90)
binhg1_img = load_scaled("lever1/binhgom1.png", 90, 90)
binhg2_img = load_scaled("lever1/binhgom2.png", 90, 90)
banxoay_img = load_scaled("lever1/banxoay.png", 110, 110)
lonung_img = load_scaled("lever1/lonung.png", 110, 110)
tramkhac_img = load_scaled("lever1/tramkhac.png", 110, 110)

# ===== Tọa độ vật thể =====
player_rect = pygame.Rect(100, 400, 50, 50)  # nhân vật
datset_rect = datset_img.get_rect(center=(180, 420))
banxoay_rect = pygame.Rect(360, 360, 110, 110)
lonung_rect = pygame.Rect(520, 360, 110, 110)
tramkhac_rect = pygame.Rect(670, 360, 110, 110)

# ===== Trạng thái =====
item_stage = None   # None → datset → binhgom1 → binhgom2 → win
item_visible = False
win = False
win_time = 0

# ===== Màu =====
BLUE = (30, 144, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# ===== Font chữ =====
font = pygame.font.SysFont("consolas", 64, bold=True)

def lever1():
    global item_stage, item_visible, win, win_time
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"

        keys = pygame.key.get_pressed()
        if not win:  # không cho di chuyển sau khi thắng
            if keys[pygame.K_LEFT]:
                player_rect.x -= 4
            if keys[pygame.K_RIGHT]:
                player_rect.x += 4
            if keys[pygame.K_UP]:
                player_rect.y -= 4
            if keys[pygame.K_DOWN]:
                player_rect.y += 4

        # Giữ nhân vật trong màn hình
        player_rect.clamp_ip(screen.get_rect())

        # ===== Logic chuyển đổi =====
        if not win:
            # 1. Nhặt đất sét
            if player_rect.colliderect(datset_rect):
                item_visible = True
                item_stage = "datset"

            # 2. Qua bàn xoay
            if player_rect.colliderect(banxoay_rect) and item_stage == "datset":
                item_stage = "binhgom1"

            # 3. Qua lò nung
            if player_rect.colliderect(lonung_rect) and item_stage == "binhgom1":
                item_stage = "binhgom2"

            # 4. Qua trạm khắc
            if player_rect.colliderect(tramkhac_rect) and item_stage == "binhgom2":
                win = True
                win_time = time.time()

        # ===== Vẽ màn hình =====
        screen.blit(bg, (0, 0))

        # Hiện vật thể khi lại gần
        if player_rect.colliderect(banxoay_rect.inflate(200, 200)):
            screen.blit(banxoay_img, banxoay_rect.topleft)
        if player_rect.colliderect(lonung_rect.inflate(200, 200)):
            screen.blit(lonung_img, lonung_rect.topleft)
        if player_rect.colliderect(tramkhac_rect.inflate(200, 200)):
            screen.blit(tramkhac_img, tramkhac_rect.topleft)
        screen.blit(datset_img, datset_rect.topleft)

        # Vẽ nhân vật
        pygame.draw.rect(screen, BLUE, player_rect, border_radius=8)

        # Vẽ vật phẩm đi cùng
        if item_visible:
            if item_stage == "datset":
                img = datset_img
            elif item_stage == "binhgom1":
                img = binhg1_img
            else:
                img = binhg2_img
            item_pos = (player_rect.centerx + 40, player_rect.centery - 35)
            screen.blit(img, item_pos)

        # ===== Khi thắng =====
        if win:
            win_text = font.render("YOU WIN!", True, WHITE)
            shadow = font.render("YOU WIN!", True, BLACK)
            screen.blit(shadow, (WIDTH // 2 - win_text.get_width() // 2 + 4,
                                 HEIGHT // 2 - win_text.get_height() // 2 + 4))
            screen.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2,
                                   HEIGHT // 2 - win_text.get_height() // 2))

            if time.time() - win_time > 3:
                return "win"

        pygame.display.flip()
        clock.tick(60)
