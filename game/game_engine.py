import pygame
from .paddle import Paddle
from .ball import Ball
import sys

pygame.mixer.init()  # Initialize mixer for sounds

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        # Load sounds
        self.paddle_sound = pygame.mixer.Sound("C:/Users/jeeva/ping-pong/game/361300__mabdurrahman__racquet.wav")
        self.wall_sound = pygame.mixer.Sound("C:/Users/jeeva/ping-pong/game/bogenseeberg__score1.wav")
        self.score_sound = pygame.mixer.Sound("C:/Users/jeeva/ping-pong/game/taxmanforever__ping-pong-ball-bounce-paddle.wav")

        # Create paddles and ball
        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height,
                         paddle_sound=self.paddle_sound, wall_sound=self.wall_sound)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        # default win condition
        self.target_score = 5

    # ----------------------------------------------------------
    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    # ----------------------------------------------------------
    def update(self, screen=None):
        self.ball.move()
        self.ball.check_collision(self.player, self.ai)

        # scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            if self.score_sound:
                self.score_sound.play()
            self.ball.reset()
        elif self.ball.x + self.ball.width >= self.width:
            self.player_score += 1
            if self.score_sound:
                self.score_sound.play()
            self.ball.reset()

        # AI movement
        self.ai.auto_track(self.ball, self.height)

        # check for game over
        if screen is not None:
            self.check_game_over(screen)

    # ----------------------------------------------------------
    def render(self, screen):
        screen.fill(BLACK)
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

    # ----------------------------------------------------------
    def reset_game(self):
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.player.y = self.height // 2 - self.paddle_height // 2
        self.ai.y = self.height // 2 - self.paddle_height // 2

    # ----------------------------------------------------------
    def show_replay_menu(self, screen):
        font = pygame.font.SysFont("Arial", 40)
        options = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit"
        ]
        while True:
            pygame.event.pump()
            screen.fill(BLACK)
            for i, text in enumerate(options):
                surf = font.render(text, True, WHITE)
                screen.blit(surf, (self.width // 2 - surf.get_width() // 2, 200 + i * 60))
            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_3:
                        return 2
                    elif event.key == pygame.K_5:
                        return 3
                    elif event.key == pygame.K_7:
                        return 4
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

    # ----------------------------------------------------------
    def check_game_over(self, screen):
        winner_text = None
        if self.player_score >= self.target_score:
            winner_text = "Player Wins!"
        elif self.ai_score >= self.target_score:
            winner_text = "AI Wins!"

        if winner_text:
            # Display winner
            screen.fill(BLACK)
            big_font = pygame.font.SysFont("Arial", 64)
            text_surface = big_font.render(winner_text, True, WHITE)
            screen.blit(text_surface, (self.width // 2 - text_surface.get_width() // 2,
                                       self.height // 2 - text_surface.get_height() // 2))
            pygame.display.flip()
            pygame.time.delay(2000)

            # Replay menu
            new_target = self.show_replay_menu(screen)
            if new_target:
                self.target_score = new_target
                self.reset_game()
