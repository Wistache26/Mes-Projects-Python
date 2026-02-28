import pygame
import random
import math
import os

pygame.init()

# ====== CONFIG ======
WIDTH, HEIGHT = 1280 , 720
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Circle Dodge PRO")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 40)
small_font = pygame.font.SysFont("arial", 28)

# ====== COULEURS ======
BG = (10, 10, 25)
PLAYER = (255, 255, 0)
ENEMY = (255, 80, 80)
TEXT = (240, 240, 240)
YELLOW = (255, 220, 70)

# ====== JOUEUR ======
player_radius = 38
player_pos = [WIDTH // 2, HEIGHT // 2]
player_speed = 10

# ====== ENNEMIS ======
enemies = []
score = 0
best_score = 0

# ====== ETATS ======
MENU = 0
PLAYING = 1
GAME_OVER = 2
state = MENU

# ====== HIGH SCORE (fichier) ======
SAVE_FILE = "highscore.txt"

def load_best_score():
    global best_score
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r") as f:
                best_score = int(f.read())
        except:
            best_score = 0

def save_best_score():
    with open(SAVE_FILE, "w") as f:
        f.write(str(best_score))

load_best_score()

# ====== SPAWN ENNEMI ======
def spawn_enemy():
    return {
        "x": random.randint(60, WIDTH - 60),
        "y": -60,
        "r": random.randint(22, 38),
        "speed": random.uniform(4.5, 7.5)
    }

def reset_game():
    global enemies, score
    enemies = []
    score = 0
    player_pos[0] = WIDTH // 2
    player_pos[1] = HEIGHT - 250

# ====== AFFICHAGE TEXTE CENTRE ======
def draw_center_text(text, y, color=TEXT, f=font):
    render = f.render(text, True, color)
    rect = render.get_rect(center=(WIDTH // 2, y))
    screen.blit(render, rect)

# ====== BOUCLE PRINCIPALE ======
running = True
while running:
    clock.tick(60)
    screen.fill(BG)

    # ====== EVENTS ======
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # MENU -> PLAY
        if state == MENU:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                reset_game()
                state = PLAYING

        # GAME OVER -> REPLAY
        if state == GAME_OVER:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                reset_game()
                state = PLAYING
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                state = MENU

    # ====== MENU ======
    if state == MENU:
        draw_center_text("CIRCLE DODGE PRO", HEIGHT // 2 - 80, YELLOW)
        draw_center_text("Appuie sur ESPACE pour jouer", HEIGHT // 2, TEXT, small_font)
        draw_center_text(f"Meilleur score : {best_score}", HEIGHT // 2 + 60, TEXT, small_font)

        pygame.display.flip()
        continue

    # ====== GAME OVER ======
    if state == GAME_OVER:
        draw_center_text("GAME OVER ?", HEIGHT // 2 - 80, ENEMY)
        draw_center_text(f"Score : {score}", HEIGHT // 2 - 10, TEXT, small_font)
        draw_center_text(f"Meilleur : {best_score}", HEIGHT // 2 + 40, TEXT, small_font)
        draw_center_text("R = Rejouer | ESC = Menu", HEIGHT // 2 + 120, TEXT, small_font)

        pygame.display.flip()
        continue

    # ====== PLAYING ======
    keys = pygame.key.get_pressed()

    # Mouvement clavier (ZQSD + fléches)
    if keys[pygame.K_LEFT] or keys[pygame.K_q]:
        player_pos[0] -= player_speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        player_pos[0] += player_speed
    if keys[pygame.K_UP] or keys[pygame.K_z]:
        player_pos[1] -= player_speed
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        player_pos[1] += player_speed

    # Empècher le joueur de sortir de l'écran
    player_pos[0] = max(player_radius, min(WIDTH - player_radius, player_pos[0]))
    player_pos[1] = max(player_radius, min(HEIGHT - player_radius, player_pos[1]))

    # Spawn ennemi (plus tu as de score, plus ça spawn)
    spawn_rate = max(10, 30 - int(score / 8))  # plus score monte, plus spawn est rapide
    if random.randint(1, spawn_rate) == 1:
        enemies.append(spawn_enemy())

    # Mise à jour ennemis
    for e in enemies[:]:
        # vitesse augmente doucement avec le score
        e["y"] += e["speed"] + score * 0.01

        pygame.draw.circle(screen, ENEMY, (e["x"], int(e["y"])), e["r"])

        # collision
        dist = math.hypot(player_pos[0] - e["x"], player_pos[1] - e["y"])
        if dist < player_radius + e["r"]:
            state = GAME_OVER

            # high score
            if score > best_score:
                best_score = score
                save_best_score()

        # sort de l'écran
        if e["y"] > HEIGHT + 100:
            enemies.remove(e)
            score += 1

    # Dessiner joueur
    pygame.draw.circle(screen, PLAYER, player_pos, player_radius)

    # Score
    text = font.render(f"Score : {score}", True, TEXT)
    screen.blit(text, (20, 20))

    # High score
    hs = small_font.render(f"Best : {best_score}", True, YELLOW)
    screen.blit(hs, (20, 70))

    pygame.display.flip()

pygame.quit()