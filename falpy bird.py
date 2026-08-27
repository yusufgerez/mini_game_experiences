import pygame
import random
import sys

pygame.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 150, 0)
SKY_BLUE = (135, 206, 235)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
RED = (255, 0, 0)

GRAVITY = 0.5
FLAP_STRENGTH = -9
PIPE_SPEED = 4
PIPE_GAP = 180
PIPE_FREQUENCY = 1500

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 48)
small_font = pygame.font.Font(None, 32)

class Bird:
    def __init__(self):
        self.x = 80
        self.y = SCREEN_HEIGHT // 2
        self.velocity = 0
        self.width = 40
        self.height = 30
        self.alive = True

    def flap(self):
        self.velocity = FLAP_STRENGTH

    def update(self):
        self.velocity += GRAVITY
        self.y += self.velocity
        if self.y < 0:
            self.y = 0
            self.velocity = 0
        if self.y + self.height > SCREEN_HEIGHT:
            self.y = SCREEN_HEIGHT - self.height
            self.alive = False

    def draw(self, screen):
        pygame.draw.ellipse(screen, YELLOW, (self.x, self.y, self.width, self.height))
        wing_y = self.y + self.height // 2 - 5
        pygame.draw.ellipse(screen, ORANGE, (self.x + 5, wing_y, 15, 10))
        eye_x = self.x + self.width - 12
        eye_y = self.y + 8
        pygame.draw.circle(screen, WHITE, (eye_x, eye_y), 6)
        pygame.draw.circle(screen, BLACK, (eye_x + 2, eye_y), 3)
        beak_points = [
            (self.x + self.width, self.y + self.height // 2),
            (self.x + self.width + 10, self.y + self.height // 2 + 3),
            (self.x + self.width, self.y + self.height // 2 + 6),
        ]
        pygame.draw.polygon(screen, RED, beak_points)

    def get_rect(self):
        return pygame.Rect(self.x + 5, self.y + 3, self.width - 10, self.height - 6)

class Pipe:
    def __init__(self, x):
        self.x = x
        self.width = 70
        self.gap_y = random.randint(150, SCREEN_HEIGHT - 150 - PIPE_GAP)
        self.passed = False

    def update(self):
        self.x -= PIPE_SPEED

    def draw(self, screen):
        pygame.draw.rect(screen, GREEN, (self.x, 0, self.width, self.gap_y))
        pygame.draw.rect(screen, DARK_GREEN, (self.x, 0, self.width, self.gap_y), 3)
        pygame.draw.rect(screen, GREEN, (self.x - 5, self.gap_y - 30, self.width + 10, 30))
        pygame.draw.rect(screen, DARK_GREEN, (self.x - 5, self.gap_y - 30, self.width + 10, 30), 3)
        bottom_pipe_y = self.gap_y + PIPE_GAP
        pygame.draw.rect(screen, GREEN, (self.x, bottom_pipe_y, self.width, SCREEN_HEIGHT - bottom_pipe_y))
        pygame.draw.rect(screen, DARK_GREEN, (self.x, bottom_pipe_y, self.width, SCREEN_HEIGHT - bottom_pipe_y), 3)
        pygame.draw.rect(screen, GREEN, (self.x - 5, bottom_pipe_y, self.width + 10, 30))
        pygame.draw.rect(screen, DARK_GREEN, (self.x - 5, bottom_pipe_y, self.width + 10, 30), 3)

    def get_rects(self):
        top_rect = pygame.Rect(self.x, 0, self.width, self.gap_y)
        bottom_rect = pygame.Rect(self.x, self.gap_y + PIPE_GAP, self.width, SCREEN_HEIGHT - self.gap_y - PIPE_GAP)
        return top_rect, bottom_rect

    def is_off_screen(self):
        return self.x + self.width < 0

def draw_background(screen):
    screen.fill(SKY_BLUE)
    pygame.draw.ellipse(screen, WHITE, (50, 80, 80, 40))
    pygame.draw.ellipse(screen, WHITE, (30, 90, 60, 30))
    pygame.draw.ellipse(screen, WHITE, (90, 90, 60, 30))
    pygame.draw.ellipse(screen, WHITE, (250, 150, 70, 35))
    pygame.draw.ellipse(screen, WHITE, (230, 160, 50, 25))
    pygame.draw.ellipse(screen, WHITE, (280, 160, 50, 25))

def show_start_screen(screen):
    draw_background(screen)
    title = font.render("FLAPPY BIRD", True, WHITE)
    title_shadow = font.render("FLAPPY BIRD", True, BLACK)
    screen.blit(title_shadow, (SCREEN_WIDTH // 2 - title.get_width() // 2 + 2, 152))
    screen.blit(title, (SCREEN_WIDTH // 2 - title.get_width() // 2, 150))
    instruction = small_font.render("SPACE veya TIKLA", True, WHITE)
    instruction2 = small_font.render("Başlamak için", True, WHITE)
    screen.blit(instruction, (SCREEN_WIDTH // 2 - instruction.get_width() // 2, 300))
    screen.blit(instruction2, (SCREEN_WIDTH // 2 - instruction2.get_width() // 2, 335))
    demo_bird = Bird()
    demo_bird.y = 220
    demo_bird.draw(screen)
    pygame.display.flip()

def show_game_over_screen(screen, score, high_score):
    overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
    overlay.set_alpha(128)
    overlay.fill(BLACK)
    screen.blit(overlay, (0, 0))
    game_over = font.render("GAME OVER", True, RED)
    screen.blit(game_over, (SCREEN_WIDTH // 2 - game_over.get_width() // 2, 200))
    score_text = small_font.render(f"Skor: {score}", True, WHITE)
    screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 280))
    high_score_text = small_font.render(f"En Yüksek: {high_score}", True, YELLOW)
    screen.blit(high_score_text, (SCREEN_WIDTH // 2 - high_score_text.get_width() // 2, 320))
    restart_text = small_font.render("Tekrar oynamak için", True, WHITE)
    restart_text2 = small_font.render("SPACE veya TIKLA", True, WHITE)
    screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, 400))
    screen.blit(restart_text2, (SCREEN_WIDTH // 2 - restart_text2.get_width() // 2, 435))
    pygame.display.flip()

def main():
    bird = Bird()
    pipes = []
    score = 0
    high_score = 0
    game_active = False
    game_over = False
    last_pipe_time = pygame.time.get_ticks()
    show_start_screen(screen)
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if not game_active and not game_over:
                        game_active = True
                        bird.flap()
                    elif game_active:
                        bird.flap()
                    elif game_over:
                        bird = Bird()
                        pipes = []
                        score = 0
                        game_active = True
                        game_over = False
                        last_pipe_time = pygame.time.get_ticks()
                        bird.flap()
                if event.key == pygame.K_ESCAPE:
                    running = False
            if event.type == pygame.MOUSEBUTTONDOWN:
                if not game_active and not game_over:
                    game_active = True
                    bird.flap()
                elif game_active:
                    bird.flap()
                elif game_over:
                    bird = Bird()
                    pipes = []
                    score = 0
                    game_active = True
                    game_over = False
                    last_pipe_time = pygame.time.get_ticks()
                    bird.flap()

        if game_active:
            bird.update()
            current_time = pygame.time.get_ticks()
            if current_time - last_pipe_time > PIPE_FREQUENCY:
                pipes.append(Pipe(SCREEN_WIDTH))
                last_pipe_time = current_time
            for pipe in pipes[:]:
                pipe.update()
                if not pipe.passed and pipe.x + pipe.width < bird.x:
                    pipe.passed = True
                    score += 1
                if pipe.is_off_screen():
                    pipes.remove(pipe)
                bird_rect = bird.get_rect()
                top_rect, bottom_rect = pipe.get_rects()
                if bird_rect.colliderect(top_rect) or bird_rect.colliderect(bottom_rect):
                    bird.alive = False
            if not bird.alive:
                game_active = False
                game_over = True
                if score > high_score:
                    high_score = score

            draw_background(screen)
            for pipe in pipes:
                pipe.draw(screen)
            bird.draw(screen)
            score_text = font.render(str(score), True, WHITE)
            score_shadow = font.render(str(score), True, BLACK)
            screen.blit(score_shadow, (SCREEN_WIDTH // 2 - score_text.get_width() // 2 + 2, 52))
            screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, 50))
            pygame.display.flip()

        elif game_over:
            show_game_over_screen(screen, score, high_score)

        clock.tick(60)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()