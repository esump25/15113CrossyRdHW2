import pygame
import random
import math

# --- Configuration ---
WIDTH, HEIGHT = 600, 800
LANE_SIZE = 50
FPS = 60

# Colors
GRASS, ROAD, WATER = (110, 200, 110), (45, 45, 50), (70, 170, 255)
WHITE, BLACK, YELLOW = (255, 255, 255), (0, 0, 0), (255, 235, 100)
OUTLINE = (15, 15, 15) 

# --- Utility Functions ---
def draw_rect_outline(surf, color, rect, width=3):
    pygame.draw.rect(surf, OUTLINE, (rect[0]-width, rect[1]-width, rect[2]+width*2, rect[3]+width*2), border_radius=5)
    pygame.draw.rect(surf, color, rect, border_radius=3)

# --- Character Sprites ---
def draw_chicken(surf, x, y):
    draw_rect_outline(surf, WHITE, (x+5, y+5, 20, 20))
    pygame.draw.rect(surf, (255, 160, 0), (x+22, y+12, 7, 5))
    pygame.draw.rect(surf, (220, 40, 40), (x+10, y-1, 10, 6), border_radius=2)
    pygame.draw.circle(surf, BLACK, (x+18, y+10), 2)

def draw_frog(surf, x, y):
    pygame.draw.ellipse(surf, OUTLINE, (x+1, y+4, 28, 22))
    pygame.draw.ellipse(surf, (60, 220, 60), (x+3, y+6, 24, 18))
    pygame.draw.circle(surf, WHITE, (x+8, y+7), 5)
    pygame.draw.circle(surf, WHITE, (x+22, y+7), 5)
    pygame.draw.circle(surf, BLACK, (x+8, y+7), 2)
    pygame.draw.circle(surf, BLACK, (x+22, y+7), 2)

def draw_cat(surf, x, y):
    c = (140, 140, 145)
    pygame.draw.polygon(surf, OUTLINE, [(x+4, y+8), (x+10, y-1), (x+16, y+8)])
    pygame.draw.polygon(surf, OUTLINE, [(x+14, y+8), (x+20, y-1), (x+26, y+8)])
    pygame.draw.polygon(surf, c, [(x+6, y+8), (x+10, y+1), (x+14, y+8)])
    pygame.draw.polygon(surf, c, [(x+16, y+8), (x+20, y+1), (x+24, y+8)])
    draw_rect_outline(surf, c, (x+5, y+8, 20, 18))
    pygame.draw.circle(surf, (255, 255, 150), (x+10, y+14), 3) 
    pygame.draw.circle(surf, (255, 255, 150), (x+20, y+14), 3)
    pygame.draw.circle(surf, BLACK, (x+10, y+14), 1)
    pygame.draw.circle(surf, BLACK, (x+20, y+14), 1)

def draw_pig(surf, x, y):
    pink = (255, 170, 200)
    pygame.draw.polygon(surf, OUTLINE, [(x+5, y+8), (x+3, y-1), (x+12, y+8)])
    pygame.draw.polygon(surf, OUTLINE, [(x+25, y+8), (x+27, y-1), (x+18, y+8)])
    pygame.draw.polygon(surf, pink, [(x+6, y+8), (x+4, y+1), (x+11, y+8)])
    pygame.draw.polygon(surf, pink, [(x+24, y+8), (x+26, y+1), (x+19, y+8)])
    draw_rect_outline(surf, pink, (x+5, y+5, 20, 20))
    pygame.draw.rect(surf, (255, 140, 180), (x+10, y+14, 10, 6), border_radius=2)
    pygame.draw.circle(surf, BLACK, (x+10, y+10), 2)
    pygame.draw.circle(surf, BLACK, (x+20, y+10), 2)

def draw_dog(surf, x, y):
    cream = (240, 220, 180)
    brown = (100, 60, 30)
    pygame.draw.polygon(surf, OUTLINE, [(x+4, y+8), (x+10, y-1), (x+16, y+8)])
    pygame.draw.polygon(surf, OUTLINE, [(x+14, y+8), (x+20, y-1), (x+26, y+8)])
    pygame.draw.polygon(surf, brown, [(x+6, y+8), (x+10, y+1), (x+14, y+8)])
    pygame.draw.polygon(surf, brown, [(x+16, y+8), (x+20, y+1), (x+24, y+8)])
    draw_rect_outline(surf, cream, (x+5, y+8, 20, 18))
    pygame.draw.circle(surf, (130, 90, 60), (x+15, y+18), 3) 
    pygame.draw.circle(surf, BLACK, (x+10, y+14), 2)
    pygame.draw.circle(surf, BLACK, (x+20, y+14), 2)

def draw_fox(surf, x, y):
    orange = (230, 100, 30)
    pygame.draw.polygon(surf, OUTLINE, [(x+5, y+8), (x+5, y-2), (x+12, y+8)])
    pygame.draw.polygon(surf, OUTLINE, [(x+25, y+8), (x+25, y-2), (x+18, y+8)])
    draw_rect_outline(surf, orange, (x+5, y+5, 20, 20))
    pygame.draw.rect(surf, WHITE, (x+5, y+18, 20, 7), border_radius=2)
    pygame.draw.circle(surf, BLACK, (x+15, y+17), 2)
    pygame.draw.circle(surf, BLACK, (x+10, y+10), 2)
    pygame.draw.circle(surf, BLACK, (x+20, y+10), 2)

def draw_panda(surf, x, y):
    pygame.draw.circle(surf, OUTLINE, (x+7, y+7), 6)
    pygame.draw.circle(surf, OUTLINE, (x+23, y+7), 6)
    draw_rect_outline(surf, WHITE, (x+5, y+5, 20, 20))
    pygame.draw.circle(surf, BLACK, (x+10, y+12), 4)
    pygame.draw.circle(surf, BLACK, (x+20, y+12), 4)
    pygame.draw.circle(surf, WHITE, (x+10, y+11), 1)
    pygame.draw.circle(surf, WHITE, (x+20, y+11), 1)
    pygame.draw.rect(surf, BLACK, (x+13, y+18, 4, 2), border_radius=1)

def draw_duck(surf, x, y):
    draw_rect_outline(surf, YELLOW, (x+5, y+5, 20, 20))
    pygame.draw.rect(surf, (255, 160, 0), (x+18, y+14, 10, 6), border_radius=2)
    pygame.draw.circle(surf, BLACK, (x+15, y+10), 2)

CHARACTERS = [
    {"name": "CHICKEN", "draw": draw_chicken},
    {"name": "FROG", "draw": draw_frog},
    {"name": "CAT", "draw": draw_cat},
    {"name": "PIG", "draw": draw_pig},
    {"name": "DOG", "draw": draw_dog},
    {"name": "FOX", "draw": draw_fox},
    {"name": "PANDA", "draw": draw_panda},
    {"name": "DUCK", "draw": draw_duck}
]

class Obstacle:
    def __init__(self, x, y, width, speed, color, type):
        self.rect = pygame.Rect(x, y + 5, width, 40)
        self.speed = speed
        self.color = color
        self.type = type

    def update(self):
        self.rect.x += self.speed
        if self.speed > 0 and self.rect.left > WIDTH: self.rect.right = 0
        elif self.speed < 0 and self.rect.right < 0: self.rect.left = WIDTH

    def draw(self, surf, offset_y):
        dr = self.rect.copy()
        dr.y += offset_y
        
        if self.type == "road":
            # Body & Outline
            pygame.draw.rect(surf, OUTLINE, (dr.x-2, dr.y-2, dr.w+4, dr.h+4), border_radius=6)
            pygame.draw.rect(surf, self.color, dr, border_radius=4)
            # Windows
            window_color = (180, 220, 255)
            roof_rect = pygame.Rect(dr.x + dr.w*0.2, dr.y + 5, dr.w*0.5, 30)
            pygame.draw.rect(surf, OUTLINE, (roof_rect.x-2, roof_rect.y-2, roof_rect.w+4, roof_rect.h+4), border_radius=3)
            pygame.draw.rect(surf, window_color, roof_rect, border_radius=2)
            # Wheels
            pygame.draw.rect(surf, BLACK, (dr.x+10, dr.y-2, 15, 5))
            pygame.draw.rect(surf, BLACK, (dr.x+dr.w-25, dr.y-2, 15, 5))
            pygame.draw.rect(surf, BLACK, (dr.x+10, dr.y+dr.h-3, 15, 5))
            pygame.draw.rect(surf, BLACK, (dr.x+dr.w-25, dr.y+dr.h-3, 15, 5))
            # Headlights
            light_x = dr.x + dr.w - 5 if self.speed > 0 else dr.x
            pygame.draw.circle(surf, YELLOW, (light_x, dr.y+10), 4)
            pygame.draw.circle(surf, YELLOW, (light_x, dr.y+dr.h-10), 4)
        else:
            # Log Body
            pygame.draw.rect(surf, OUTLINE, (dr.x-2, dr.y-2, dr.w+4, dr.h+4), border_radius=8)
            pygame.draw.rect(surf, self.color, dr, border_radius=6)
            # Wood Stripes (Grain)
            pygame.draw.line(surf, (100, 60, 20), (dr.x+20, dr.y+15), (dr.x+dr.w-20, dr.y+15), 3)
            pygame.draw.line(surf, (100, 60, 20), (dr.x+30, dr.y+25), (dr.x+dr.w-30, dr.y+25), 3)
            pygame.draw.line(surf, (100, 60, 20), (dr.x+50, dr.y+10), (dr.x+dr.w-50, dr.y+10), 2)

class Lane:
    def __init__(self, y, type, diff):
        self.y, self.type = y, type
        self.obstacles = []
        if type in ["road", "water"]:
            base_speed = 1.3 + (diff * 0.04)
            self.speed = (base_speed + random.uniform(-0.9, 0.9)) * random.choice([-1, 1])
            color = (random.randint(150, 220), 40, 40) if type == "road" else (130, 80, 40)
            spacing = 300
            for i in range(2 if diff < 30 else 3):
                self.obstacles.append(Obstacle(i * spacing + random.randint(0, 80), y, 100 if type=="road" else 160, self.speed, color, type))

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.font_title = pygame.font.SysFont("Impact", 75)
        self.font_name = pygame.font.SysFont("Arial", 28, bold=True)
        self.font_instr = pygame.font.SysFont("Verdana", 16)
        self.state, self.char_index, self.bg_timer, self.high_score = "MENU", 0, 0, 0
        self.reset_game()

    def reset_game(self):
        self.start_y = HEIGHT - 100 + 10
        self.player = pygame.Rect(WIDTH//2, self.start_y, 30, 30)
        self.lanes, self.score, self.max_y, self.camera_y, self.game_over = [], 0, 800, 0, False
        self.cooldown, w_streak = 0, 0
        for i in range(500):
            y = HEIGHT - (i * LANE_SIZE)
            pool = ["grass", "road", "road"]
            if i < 6: l_type = "grass"
            else:
                if w_streak < 2: pool.append("water")
                l_type = random.choice(pool)
            w_streak = w_streak + 1 if l_type == "water" else 0
            self.lanes.append(Lane(y, l_type, i))

    def draw_menu(self):
        self.bg_timer += 0.8 
        for y in range(0, HEIGHT, 8):
            r = int(30 + 15 * math.sin(self.bg_timer * 0.04))
            g = int(40 + 15 * math.cos(self.bg_timer * 0.03))
            b = int(100 + (y / HEIGHT) * 50)
            pygame.draw.rect(self.screen, (r, g, b), (0, y, WIDTH, 8))
        t_surf = self.font_title.render("CROSSY ANIMALS", True, YELLOW)
        self.screen.blit(t_surf, (WIDTH//2 - t_surf.get_width()//2, 120))
        CHARACTERS[self.char_index]['draw'](self.screen, WIDTH//2 - 15, 340)
        name_txt = self.font_name.render(f"< {CHARACTERS[self.char_index]['name']} >", True, WHITE)
        self.screen.blit(name_txt, (WIDTH//2 - name_txt.get_width()//2, 385))
        h1 = self.font_instr.render("Left/Right to swap - Space to play", True, (220, 220, 220))
        self.screen.blit(h1, (WIDTH//2 - h1.get_width()//2, 450))

    def update_play(self):
        if self.game_over: return
        keys = pygame.key.get_pressed()
        if self.cooldown > 0: self.cooldown -= 1
        elif any([keys[pygame.K_UP], keys[pygame.K_DOWN], keys[pygame.K_LEFT], keys[pygame.K_RIGHT]]):
            if keys[pygame.K_UP]: self.player.y -= LANE_SIZE
            elif keys[pygame.K_DOWN] and self.player.y < self.start_y: self.player.y += LANE_SIZE
            elif keys[pygame.K_LEFT]: self.player.x -= LANE_SIZE
            elif keys[pygame.K_RIGHT]: self.player.x += LANE_SIZE
            self.cooldown = 12
            if self.player.y < self.max_y: 
                self.score += 1; self.max_y = self.player.y
                if self.score > self.high_score: self.high_score = self.score
        on_log, in_water = False, False
        for lane in self.lanes:
            if abs(lane.y + self.camera_y) < HEIGHT + 100:
                for obs in lane.obstacles:
                    obs.update()
                    if self.player.colliderect(obs.rect):
                        if lane.type == "road": self.game_over = True
                        elif lane.type == "water": on_log = True; self.player.x += obs.speed
                if self.player.y - 10 == lane.y and lane.type == "water": in_water = True
        if (in_water and not on_log) or self.player.x < 0 or self.player.x > WIDTH - 30: self.game_over = True
        self.camera_y += ((-self.player.y + HEIGHT // 2 + 100) - self.camera_y) * 0.1

    def draw_play(self):
        self.screen.fill(BLACK)
        for lane in self.lanes:
            if abs(lane.y + self.camera_y) < HEIGHT + 100:
                pygame.draw.rect(self.screen, (GRASS if lane.type=="grass" else ROAD if lane.type=="road" else WATER), (0, lane.y + self.camera_y, WIDTH, LANE_SIZE))
                for obs in lane.obstacles: obs.draw(self.screen, self.camera_y)
        CHARACTERS[self.char_index]['draw'](self.screen, self.player.x, self.player.y + self.camera_y)
        self.screen.blit(self.font_name.render(f"SCORE: {self.score}", True, WHITE), (20, 20))
        self.screen.blit(self.font_instr.render(f"BEST: {self.high_score}", True, YELLOW), (20, 55))
        if self.game_over:
            ov = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA); ov.fill((0,0,0,180))
            self.screen.blit(ov, (0,0)); go = self.font_name.render("GAME OVER - PRESS R", True, YELLOW)
            self.screen.blit(go, (WIDTH//2 - go.get_width()//2, HEIGHT//2))

    def run(self):
        clock = pygame.time.Clock()
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: return
                if event.type == pygame.KEYDOWN:
                    if self.state == "MENU":
                        if event.key == pygame.K_LEFT: self.char_index = (self.char_index - 1) % len(CHARACTERS)
                        if event.key == pygame.K_RIGHT: self.char_index = (self.char_index + 1) % len(CHARACTERS)
                        if event.key == pygame.K_SPACE: self.state = "PLAYING"
                    elif self.game_over and event.key == pygame.K_r: self.reset_game()
            if self.state == "MENU": self.draw_menu()
            else: self.update_play(); self.draw_play()
            pygame.display.flip()
            clock.tick(FPS)

if __name__ == "__main__":
    Game().run()