import pygame, sys, random

WIDTH, HEIGHT = 400, 300
BLOCK = 10
SPEED = 8

pygame.init()
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game 🐍")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

def draw_text(text, color, y):
    msg = font.render(text, True, color)
    win.blit(msg, (WIDTH//2 - msg.get_width()//2, y))

def game_loop():
    snake = [[100, 50]]
    direction = "RIGHT"
    food = [random.randrange(0, WIDTH, BLOCK), random.randrange(0, HEIGHT, BLOCK)]
    score = 0
    running = True
    game_over = False

    while running:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if not game_over:  # управление во время игры
                    if e.key==pygame.K_UP and direction!="DOWN": direction="UP"
                    if e.key==pygame.K_DOWN and direction!="UP": direction="DOWN"
                    if e.key==pygame.K_LEFT and direction!="RIGHT": direction="LEFT"
                    if e.key==pygame.K_RIGHT and direction!="LEFT": direction="RIGHT"
                else:  # управление после проигрыша
                    if e.key == pygame.K_q:  # выход
                        pygame.quit()
                        sys.exit()
                    if e.key == pygame.K_r:  # рестарт
                        game_loop()

        if not game_over:
            head = snake[0][:]
            if direction=="UP": head[1]-=BLOCK
            if direction=="DOWN": head[1]+=BLOCK
            if direction=="LEFT": head[0]-=BLOCK
            if direction=="RIGHT": head[0]+=BLOCK
            snake.insert(0, head)

            if head == food:
                score += 1
                while True:
                    food = [random.randrange(0, WIDTH, BLOCK), random.randrange(0, HEIGHT, BLOCK)]
                    if food not in snake: break
            else:
                snake.pop()

            if head in snake[1:] or head[0]<0 or head[0]>=WIDTH or head[1]<0 or head[1]>=HEIGHT:
                game_over = True

        # Рисуем всё
        win.fill((0,0,0))
        for block in snake:
            pygame.draw.rect(win,(0,255,0),(block[0],block[1],BLOCK,BLOCK))
        pygame.draw.rect(win,(255,0,0),(food[0],food[1],BLOCK,BLOCK))

        # Счёт
        draw_text(f"Score: {score}", (255,255,255), 10)

        if game_over:
            draw_text("GAME OVER", (255,0,0), HEIGHT//2 - 20)
            draw_text("Press R to Restart or Q to Quit", (255,255,255), HEIGHT//2 + 20)

        pygame.display.update()
        clock.tick(SPEED)

game_loop()
