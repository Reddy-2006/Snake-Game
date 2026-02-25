import random
import pygame
import sys

# Initialize pygame
pygame.init()

# Screen setup
width, height = 600, 600
game_screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Grishma Snake Game")

# Colors
GRAY = (150, 150, 150)
BLUE = (0, 0, 128)
YELLOW = (255, 255, 102)
BLACK = (0, 0, 0)

# Clock and font
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 24)
big_font = pygame.font.SysFont('Arial', 48)

# Function to draw the score
def draw_score(score):
    score_text = font.render(f"Score: {score}", True, BLACK)
    game_screen.blit(score_text, (10, 10))

# Function to display the game over screen
def game_over_screen(score):
    game_screen.fill(GRAY)
    over_text = big_font.render("GAME OVER", True, BLUE)
    score_text = font.render(f"Your Score: {score}", True, BLACK)
    restart_text = font.render("Press R to Restart or Q to Quit", True, BLACK)

    game_screen.blit(over_text, (width//2 - over_text.get_width()//2, height//3))
    game_screen.blit(score_text, (width//2 - score_text.get_width()//2, height//2))
    game_screen.blit(restart_text, (width//2 - restart_text.get_width()//2, height//1.5))

    pygame.display.update()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    main()
                elif event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

# Function to generate random food position
def generate_food():
    return random.randrange(0, width, 10), random.randrange(0, height, 10)

# MAIN FUNCTION
def main():
    # Snake and food setup
    snake_x, snake_y = width // 2, height // 2
    change_x, change_y = 10, 0
    snake_body = [(snake_x, snake_y)]

    food_x, food_y = generate_food()
    score = 0

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and change_x == 0:
                    change_x = -10
                    change_y = 0
                elif event.key == pygame.K_RIGHT and change_x == 0:
                    change_x = 10
                    change_y = 0
                elif event.key == pygame.K_UP and change_y == 0:
                    change_x = 0
                    change_y = -10
                elif event.key == pygame.K_DOWN and change_y == 0:
                    change_x = 0
                    change_y = 10

        # Update snake position
        snake_x = (snake_x + change_x) % width
        snake_y = (snake_y + change_y) % height

        # Check self-collision
        if (snake_x, snake_y) in snake_body[1:]:
            game_over_screen(score)

        snake_body.append((snake_x, snake_y))

        # Check food collision
        if snake_x == food_x and snake_y == food_y:
            score += 1
            food_x, food_y = generate_food()
        else:
            del snake_body[0]

        # Draw everything
        game_screen.fill(GRAY)
        pygame.draw.circle(game_screen, BLUE, (food_x, food_y), 6)
        for (x, y) in snake_body:
            pygame.draw.circle(game_screen, YELLOW, (x, y), 6)
        draw_score(score)
        pygame.display.update()
        clock.tick(15)

# Run the game
if __name__ == "__main__":
    main()
