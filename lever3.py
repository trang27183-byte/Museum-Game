import pygame
import time

def lever3():
    pygame.init()
    WIDTH, HEIGHT = 800, 600
    screen = pygame.display.get_surface()
    if screen is None:
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
    clock = pygame.time.Clock()

    background = pygame.image.load("lever3/mapdochu.png")
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
    font = pygame.font.Font(None, 36)

    question = "Anh hùng dân tôc Ngô Quyên chiên thăng quân Nam Hán năm nào?"

    user_text = ''
    input_rect = pygame.Rect(250, 350, 300, 40)
    color_active = pygame.Color('lightskyblue3')
    color_passive = pygame.Color('gray15')
    color = color_passive
    active = False

    result_text = ''
    show_result_time = None

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_rect.collidepoint(event.pos):
                    active = True
                    color = color_active
                else:
                    active = False
                    color = color_passive
            if event.type == pygame.KEYDOWN and active:
                if event.key == pygame.K_RETURN:
                    if user_text.strip() == "938":
                        result_text = "WIN!"
                    else:
                        result_text = "GAME OVER! Đáp án đúng là 938"
                    show_result_time = time.time()
                elif event.key == pygame.K_BACKSPACE:
                    user_text = user_text[:-1]
                else:
                    if len(user_text) < 10:
                        user_text += event.unicode

        screen.blit(background, (0,0))
        # wrap text
        wrapped = []
        words = question.split(' ')
        line = ''
        for w in words:
            if font.size(line + w)[0] < 700:
                line += w + ' '
            else:
                wrapped.append(line)
                line = w + ' '
        wrapped.append(line)
        for i, l in enumerate(wrapped):
            screen.blit(font.render(l, True, (255,255,255)), (50,150 + i*40))

        pygame.draw.rect(screen, color, input_rect, 2)
        screen.blit(font.render(user_text, True, (255,255,255)), (input_rect.x+10, input_rect.y+5))

        if result_text:
            screen.blit(font.render(result_text, True, (255,255,0)), (WIDTH//2 - 120, 450))
            if time.time() - show_result_time > 2.0:
                if result_text.startswith("WIN"):
                    return "win"
                else:
                    return "lose"

        pygame.display.flip()
        clock.tick(60)
