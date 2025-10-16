import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height,
                 paddle_sound=None, wall_sound=None):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])
        
        # Sounds
        self.paddle_sound = paddle_sound
        self.wall_sound = wall_sound

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Wall collision (top / bottom)
        if self.y <= 0:
            self.y = 0
            self.velocity_y *= -1
            if self.wall_sound:
                self.wall_sound.play()
        elif self.y + self.height >= self.screen_height:
            self.y = self.screen_height - self.height
            self.velocity_y *= -1
            if self.wall_sound:
                self.wall_sound.play()

    def check_collision(self, player, ai):
        prev_x = self.x - self.velocity_x
        prev_y = self.y - self.velocity_y

        steps = max(abs(self.velocity_x), abs(self.velocity_y), 1)
        steps = int(steps)

        for s in range(1, steps + 1):
            t = s / steps
            check_x = prev_x + self.velocity_x * t
            check_y = prev_y + self.velocity_y * t
            temp_rect = pygame.Rect(int(round(check_x)), int(round(check_y)), self.width, self.height)

            if temp_rect.colliderect(player.rect()):
                self.velocity_x = abs(self.velocity_x)
                self.x = player.rect().right
                rel_y = (temp_rect.centery - player.rect().centery) / (player.rect().height / 2)
                self.velocity_y += rel_y * 4
                if self.paddle_sound:
                    self.paddle_sound.play()
                break

            if temp_rect.colliderect(ai.rect()):
                self.velocity_x = -abs(self.velocity_x)
                self.x = ai.rect().left - self.width
                rel_y = (temp_rect.centery - ai.rect().centery) / (ai.rect().height / 2)
                self.velocity_y += rel_y * 4
                if self.paddle_sound:
                    self.paddle_sound.play()
                break

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
