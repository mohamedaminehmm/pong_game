import random
import sys

import pygame


# -------------------- Configuration --------------------

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 960
FPS = 60
WIN_SCORE = 5

BALL_SIZE = 30
PADDLE_WIDTH = 10
PADDLE_HEIGHT = 140

BALL_START_SPEED = 7.25
PLAYER_SPEED = 7
OPPONENT_SPEED = 6.25
OPPONENT_DEAD_ZONE = 10

COUNTDOWN_SECONDS = 2.1

BG_COLOR = pygame.Color("grey12")
LIGHT_GREY = (200, 200, 200)


# -------------------- Game setup --------------------

pygame.init()
clock = pygame.time.Clock()

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pong")

game_font = pygame.font.Font("freesansbold.ttf", 32)
win_font = pygame.font.Font("freesansbold.ttf", 64)

ball = pygame.Rect(
    SCREEN_WIDTH // 2 - BALL_SIZE // 2,
    SCREEN_HEIGHT // 2 - BALL_SIZE // 2,
    BALL_SIZE,
    BALL_SIZE,
)

player = pygame.Rect(
    SCREEN_WIDTH - 20,
    SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2,
    PADDLE_WIDTH,
    PADDLE_HEIGHT,
)

opponent = pygame.Rect(
    10,
    SCREEN_HEIGHT // 2 - PADDLE_HEIGHT // 2,
    PADDLE_WIDTH,
    PADDLE_HEIGHT,
)

ball_speed_x = 0
ball_speed_y = 0
player_speed = 0
player_score = 0
opponent_score = 0
game_over = False
winner_text = ""
serve_started_at = pygame.time.get_ticks()


# -------------------- Game functions --------------------

def clamp_paddle(paddle):
    if paddle.top < 0:
        paddle.top = 0
    if paddle.bottom > SCREEN_HEIGHT:
        paddle.bottom = SCREEN_HEIGHT


def start_serve():
    """Center the ball and begin a new countdown without drawing anything."""
    global ball_speed_x, ball_speed_y, serve_started_at

    ball.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
    ball_speed_x = 0
    ball_speed_y = 0
    serve_started_at = pygame.time.get_ticks()


def update_serve():
    """Start the ball once the countdown has finished."""
    global ball_speed_x, ball_speed_y, serve_started_at

    if serve_started_at is None or game_over:
        return

    elapsed = (pygame.time.get_ticks() - serve_started_at) / 1000

    if elapsed >= COUNTDOWN_SECONDS:
        ball_speed_x = BALL_START_SPEED * random.choice((-1, 1))
        ball_speed_y = BALL_START_SPEED * random.choice((-1, 1))
        serve_started_at = None


def draw_countdown():
    """Render the countdown only; this function does not change game state."""
    if serve_started_at is None or game_over:
        return

    elapsed = (pygame.time.get_ticks() - serve_started_at) / 1000

    if elapsed < 0.7:
        number = "3"
    elif elapsed < 1.4:
        number = "2"
    elif elapsed < COUNTDOWN_SECONDS:
        number = "1"
    else:
        return

    image = game_font.render(number, True, LIGHT_GREY)
    screen.blit(
        image,
        (
            SCREEN_WIDTH // 2 - image.get_width() // 2,
            SCREEN_HEIGHT // 2 + 20,
        ),
    )


def player_animation():
    player.y += player_speed
    clamp_paddle(player)


def opponent_animation():
    """Move the opponent toward the ball center, stopping inside a dead zone."""
    difference = ball.centery - opponent.centery

    if abs(difference) <= OPPONENT_DEAD_ZONE:
        return

    if difference > 0:
        opponent.centery += min(OPPONENT_SPEED, difference)
    else:
        opponent.centery -= min(OPPONENT_SPEED, -difference)

    clamp_paddle(opponent)


def ball_animation():
    global ball_speed_x, ball_speed_y
    global player_score, opponent_score, game_over, winner_text

    ball.x += ball_speed_x
    ball.y += ball_speed_y

    if ball.top <= 0:
        ball.top = 0
        ball_speed_y = abs(ball_speed_y)
    elif ball.bottom >= SCREEN_HEIGHT:
        ball.bottom = SCREEN_HEIGHT
        ball_speed_y = -abs(ball_speed_y)

    if ball.colliderect(player) and ball_speed_x > 0:
        ball.right = player.left
        ball_speed_x = -abs(ball_speed_x)

    elif ball.colliderect(opponent) and ball_speed_x < 0:
        ball.left = opponent.right
        ball_speed_x = abs(ball_speed_x)

    if ball.left <= 0:
        player_score += 1
        if player_score >= WIN_SCORE:
            game_over = True
            winner_text = "PLAYER WINS!"
        else:
            start_serve()

    elif ball.right >= SCREEN_WIDTH:
        opponent_score += 1
        if opponent_score >= WIN_SCORE:
            game_over = True
            winner_text = "OPPONENT WINS!"
        else:
            start_serve()


def reset_game():
    global player_score, opponent_score, game_over, winner_text, player_speed

    player_score = 0
    opponent_score = 0
    game_over = False
    winner_text = ""
    player_speed = 0

    player.centery = SCREEN_HEIGHT // 2
    opponent.centery = SCREEN_HEIGHT // 2

    start_serve()


def draw_game():
    screen.fill(BG_COLOR)

    pygame.draw.rect(screen, LIGHT_GREY, player)
    pygame.draw.rect(screen, LIGHT_GREY, opponent)
    pygame.draw.ellipse(screen, LIGHT_GREY, ball)
    pygame.draw.aaline(
        screen,
        LIGHT_GREY,
        (SCREEN_WIDTH // 2, 0),
        (SCREEN_WIDTH // 2, SCREEN_HEIGHT),
    )

    player_text = game_font.render(str(player_score), True, LIGHT_GREY)
    opponent_text = game_font.render(str(opponent_score), True, LIGHT_GREY)

    screen.blit(player_text, (660, 470))
    screen.blit(opponent_text, (600, 470))

    draw_countdown()

    if game_over:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 170))
        screen.blit(overlay, (0, 0))

        win_image = win_font.render(winner_text, True, LIGHT_GREY)
        screen.blit(
            win_image,
            (
                SCREEN_WIDTH // 2 - win_image.get_width() // 2,
                SCREEN_HEIGHT // 2 - 90,
            ),
        )

        hint = game_font.render("Press R to restart", True, (150, 150, 150))
        screen.blit(
            hint,
            (
                SCREEN_WIDTH // 2 - hint.get_width() // 2,
                SCREEN_HEIGHT // 2 + 20,
            ),
        )

    pygame.display.flip()


# -------------------- Main loop --------------------

def main():
    global player_speed

    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_DOWN:
                    player_speed = PLAYER_SPEED
                elif event.key == pygame.K_UP:
                    player_speed = -PLAYER_SPEED
                elif event.key == pygame.K_r and game_over:
                    reset_game()

            elif event.type == pygame.KEYUP:
                if event.key == pygame.K_DOWN and player_speed > 0:
                    player_speed = 0
                elif event.key == pygame.K_UP and player_speed < 0:
                    player_speed = 0

        if not game_over:
            if serve_started_at is not None:
                update_serve()
            else:
                player_animation()
                opponent_animation()
                ball_animation()

        draw_game()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()