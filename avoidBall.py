import pygame
import random

# 初期設定
pygame.init()
WIDTH, HEIGHT = 300, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("ボール避け")
clock = pygame.time.Clock()

# 色定義
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

# プレイヤーコンポーネント
player_width = 40
player_height = 10
player_x = WIDTH // 2 - player_width // 2
player_y = HEIGHT - player_height - 10
velocity = 10

# ボールコンポーネント
ball_radius = 8
balls = []
ball_speed = [3, 5]
new_ball_time = 0

running = True
score = 0

def create_new_ball():
    ball_x = random.randint(0, WIDTH - ball_radius * 2)
    ball_y = 0
    direction = [random.choice([-1, 1]), random.choice([-1, 1])]
    balls.append([ball_x, ball_y, direction])

while running:
    screen.fill(BLACK)

    # プレイヤー移動処理
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= velocity
    if keys[pygame.K_RIGHT] and (player_x + player_width) < WIDTH:
        player_x += velocity

    # ボール生成処理
    new_ball_time += 1
    if new_ball_time >= 60:  # 秒単位で60フレーム経過（1秒間隔）
        create_new_ball()
        new_ball_time = 0

    # ボール移動＆描画
    for i, ball in enumerate(balls):
        ball[1] += ball[2][1]
        pygame.draw.circle(screen, WHITE, (ball[0], ball[1]),
ball_radius)

        # 壁衝突処理（縦方向）
        if ball[1] + ball_radius * 2 > HEIGHT:
            balls.pop(i)
            score += 5

        # プレイヤー衝突判定
        if (player_x < ball[0] + ball_radius and
            player_x + player_width > ball[0] - ball_radius and
            player_y < ball[1] + ball_radius and
            player_y + player_height > ball[1] - ball_radius):
            running = False

    # スコア表示
    font = pygame.font.Font(None, 36)
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, (10, 10))

    # プレイヤー描画
    pygame.draw.rect(screen, WHITE, (player_x, player_y,
player_width, player_height))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
