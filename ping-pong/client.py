from pygame import *
import random

# --- ПУГАМЕ НАЛАШТУВАННЯ ---
WIDTH, HEIGHT = 800, 600
init()
mixer.init()

screen = display.set_mode((WIDTH, HEIGHT))
clock = time.Clock()
display.set_caption("Пінг-Понг LOCAL")

# --- ШРИФТИ ---
font_main = font.Font(None, 36)

# --- ЗВУКИ ---
hit_sound = mixer.Sound("sounds_ping_pong_8bit/ping_pong_8bit_beeep.wav")
wall_sound = mixer.Sound("sounds_ping_pong_8bit/ping_pong_8bit_plop.wav")

# --- ЗОБРАЖЕННЯ ---
bg = image.load("sounds_ping_pong_8bit/background.jpg")
ball_img = image.load("sounds_ping_pong_8bit/futbolniy_myach-removebg-preview.png")
platform_p1 = image.load("sounds_ping_pong_8bit/image.png")
platform_p2 = image.load("sounds_ping_pong_8bit/images.png")
platform_p1 = transform.scale(platform_p1,(100,100,))
platform_p2 = transform.scale(platform_p2,(100,100,))
ball_img = transform.scale(ball_img, (25, 25))
bg = transform.scale(bg, (WIDTH, HEIGHT))


p1 = Rect(-30, HEIGHT//2 - 50, 60, 100)
p2 = Rect(WIDTH - 70, HEIGHT//2 - -50, 10, 100)

ball = Rect(WIDTH//2, HEIGHT//2, 50, 50)

ball_speed_x = random.choice([-5, 5])
ball_speed_y = random.choice([-5, 5])

speed = 6

score1 = 0
score2 = 0


while True:
    for e in event.get():
        if e.type == QUIT:
            exit()


    keys = key.get_pressed()

   
    if keys[K_w] and p1.top > 0:
        p1.y -= speed
    if keys[K_s] and p1.bottom < HEIGHT:
        p1.y += speed

    
    if keys[K_UP] and p2.top > 0:
        p2.y -= speed
    if keys[K_DOWN] and p2.bottom < HEIGHT:
        p2.y += speed

    
    ball.x += ball_speed_x
    ball.y += ball_speed_y


    if ball.top <= 0 or ball.bottom >= HEIGHT:
        ball_speed_y *= -1
        wall_sound.play()

   
    if ball.colliderect(p1) or ball.colliderect(p2):
        ball_speed_x *= -1
        hit_sound.play()

  
    if ball.left <= 0:
        score2 += 1
        ball.center = (WIDTH//2, HEIGHT//2)

    if ball.right >= WIDTH:
        score1 += 1
        ball.center = (WIDTH//2, HEIGHT//2)

    
    screen.blit(bg,(0,0))

    screen.blit(platform_p1, (p1.x, p1.y))
    screen.blit(platform_p2, (p2.x, p2.y))

    screen.blit(ball_img, ball)

    score_text = font_main.render(f"{score1} : {score2}", True, (255, 255, 255))
    screen.blit(score_text, (WIDTH // 2 - 25, 20))

    display.update()
    clock.tick(60)