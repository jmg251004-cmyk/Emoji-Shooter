import pygame
import random

# Initialize Pygame
pygame.init()

# Game settings
WIDTH, HEIGHT = 800, 600
FPS = 60
TIME_LIMIT = 60  # 60 seconds timer
EMOJI_SIZE = 100  # Reduced size so they fit nicely on screen
COMBO_TIME_LIMIT = 1500  # Changed to milliseconds to match pygame.time.get_ticks()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Fonts
font = pygame.font.SysFont("Arial", 24)

# Emoji images (Ensure these files exist in your folder!)
EMOJI_LIST = ['😂', '😊', '😎', '😡', '😱']
EMOJI_IMAGES = {
    '😂': pygame.image.load('😂.png'),
    '😊': pygame.image.load('😊.png'),
    '😎': pygame.image.load('😎.png'),
    '😡': pygame.image.load('😡.png'),
    '😱': pygame.image.load('😱.png'),
}

# Correctly resize emoji images
for key in EMOJI_IMAGES:
    EMOJI_IMAGES[key] = pygame.transform.scale(EMOJI_IMAGES[key], (EMOJI_SIZE, EMOJI_SIZE))

# Screen setup
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Emoji Shooter")

# Game variables
score = 0
emojis = []
running = True
escaped_emojis = 0
last_burst_time = 0
combo_count = 0

# Difficulty variables
emoji_speed = 2
spawn_interval = 2000  # milliseconds
last_spawn_time = 0
last_difficulty_increase = 0

def spawn_emoji():
    emoji = random.choice(EMOJI_LIST)
    x = random.randint(0, WIDTH - EMOJI_SIZE)
    y = random.randint(0, HEIGHT - EMOJI_SIZE)
    speed_x = random.choice([-emoji_speed, emoji_speed])
    speed_y = random.choice([-emoji_speed, emoji_speed])
    emojis.append([emoji, x, y, speed_x, speed_y])

# Instantiate clock BEFORE the loop
clock = pygame.time.Clock()
start_ticks = pygame.time.get_ticks()

# Main game loop
while running:
    screen.fill(WHITE)
    current_ticks = pygame.time.get_ticks()
    elapsed_time = (current_ticks - start_ticks) // 1000
    time_left = max(0, TIME_LIMIT - elapsed_time)

    # Increase difficulty every 10 seconds safely
    if elapsed_time > 0 and elapsed_time % 10 == 0 and elapsed_time != last_difficulty_increase:
        emoji_speed += 1
        spawn_interval = max(500, spawn_interval - 200)
        last_difficulty_increase = elapsed_time

    # Spawn emojis based on milliseconds
    if current_ticks - last_spawn_time >= spawn_interval:
        spawn_emoji()
        last_spawn_time = current_ticks

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            for emoji in emojis[:]:
                ex, ey = emoji[1], emoji[2]
                if ex <= mouse_x <= ex + EMOJI_SIZE and ey <= mouse_y <= ey + EMOJI_SIZE:
                    emojis.remove(emoji)
                    
                    # Combo Logic
                    if current_ticks - last_burst_time <= COMBO_TIME_LIMIT:
                        combo_count += 1
                        score += 1 + combo_count  # Extra points for maintaining a combo
                    else:
                        combo_count = 0
                        score += 1
                        
                    last_burst_time = current_ticks
                    break

    # Move emojis
    for emoji in emojis[:]:
        emoji[1] += emoji[3]
        emoji[2] += emoji[4]

        # Bounce off boundaries
        if emoji[1] <= 0 or emoji[1] >= WIDTH - EMOJI_SIZE:
            emoji[3] = -emoji[3]
        if emoji[2] <= 0 or emoji[2] >= HEIGHT - EMOJI_SIZE:
            emoji[4] = -emoji[4]

    # Draw remaining emojis
    for emoji in emojis:
        screen.blit(EMOJI_IMAGES[emoji[0]], (emoji[1], emoji[2]))

    # Draw score and timer
    score_text = font.render(f"Score: {score} | Combo: {combo_count}", True, BLACK)
    screen.blit(score_text, (10, 10))

    timer_text = font.render(f"Time Left: {time_left}s", True, BLACK)
    screen.blit(timer_text, (WIDTH - 150, 10))

    # Game over conditions
    if time_left <= 0 or escaped_emojis > 10:
        running = False

    pygame.display.flip()
    clock.tick(FPS)  # Limit frame rate properly

pygame.quit()
print(f"Game Over! Final Score: {score}")