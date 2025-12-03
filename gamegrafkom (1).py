import pygame
import sys

pygame.init()

# ========== CONFIG ==========
WIDTH, HEIGHT = 800, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("WHO AM I?")
FONT = pygame.font.SysFont("arial", 26, True)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
BLUE = (30, 30, 200)
YELLOW = (230, 230, 0)
GRAY = (200, 200, 200)

# ----------- DATA GAMBAR ----------
# ganti dengan file asli kamu
stages = [
    {"img": "stage1.png", "options": ["Kucing", "Anjing", "Kuda", "Ayam"], "answer": 0},
    {"img": "stage2.png", "options": ["Gajah", "Burung", "Kucing", "Ikan"], "answer": 2},
    {"img": "stage3.png", "options": ["Badak", "Anjing", "Sapi", "Babi"], "answer": 1},
    # tambahkan sampai stage 10
]

# ============= BUTTON CLASS =============
class Button:
    def __init__(self, x, y, w, h, text, color=GREEN):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color

    def draw(self):
        pygame.draw.rect(screen, self.color, self.rect)
        txt = FONT.render(self.text, True, BLACK)
        screen.blit(txt, (self.rect.x + 10, self.rect.y + 10))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


# ============= GAME STATE =============
state = "menu"   # menu, play, stage_list, result
current_stage = 0
result_type = None  # "correct" / "wrong"

# Load result images
correct_img = pygame.image.load("images/correct.png")
wrong_img = pygame.image.load("images/wrong.png")


# ============= DRAW FUNCTIONS =============
def draw_menu():
    screen.fill(WHITE)
    title = FONT.render("WHO AM I?", True, BLACK)
    screen.blit(title, (WIDTH//2 - 80, 80))

    btn_play.draw()
    btn_stage.draw()
    btn_exit.draw()


def draw_stage_list():
    screen.fill(WHITE)
    title = FONT.render("STAGE LIST", True, BLACK)
    screen.blit(title, (WIDTH//2 - 80, 40))

    for btn in stage_buttons:
        btn.draw()


def draw_play():
    screen.fill(WHITE)

    # BACK & NEXT
    btn_back.draw()
    btn_next.draw()

    # Title
    text = FONT.render(f"STAGE {current_stage+1}", True, BLACK)
    screen.blit(text, (WIDTH//2 - 80, 40))

    # Load image
    img_file = "images/" + stages[current_stage]["img"]
    img = pygame.image.load(img_file)
    img = pygame.transform.scale(img, (150, 150))
    screen.blit(img, (WIDTH//2 - 75, 100))

    # Draw options
    for btn in option_buttons:
        btn.draw()


def draw_result():
    screen.fill(WHITE)

    btn_back.draw()
    btn_next.draw()

    text = FONT.render(f"STAGE {current_stage+1}", True, BLACK)
    screen.blit(text, (WIDTH//2 - 80, 40))

    # show correct or wrong icon
    if result_type == "correct":
        screen.blit(correct_img, (WIDTH//2 - 50, 150))
    else:
        screen.blit(wrong_img, (WIDTH//2 - 50, 150))


# ============= SET BUTTONS =============
btn_play = Button(350, 150, 120, 40, "PLAY")
btn_stage = Button(350, 210, 120, 40, "STAGE")
btn_exit = Button(350, 270, 120, 40, "EXIT", color=(255, 80, 80))

btn_back = Button(20, 20, 80, 35, "BACK", color=GRAY)
btn_next = Button(700, 20, 80, 35, "NEXT", color=GRAY)

# Stage list buttons
stage_buttons = []
y = 120
index = 1
for row in range(2):
    x = 200
    for col in range(5):
        stage_buttons.append(Button(x, y, 60, 40, str(index), YELLOW))
        x += 80
        index += 1
    y += 80

# Option buttons (4 pilihan)
option_buttons = [
    Button(200, 300, 140, 40, ""),
    Button(460, 300, 140, 40, ""),
    Button(200, 360, 140, 40, ""),
    Button(460, 360, 140, 40, "")
]


def update_option_buttons():
    opts = stages[current_stage]["options"]
    for i in range(4):
        option_buttons[i].text = opts[i]


# ============= MAIN LOOP =============
while True:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()

            # ========== MENU ==========
            if state == "menu":
                if btn_play.is_clicked(pos):
                    update_option_buttons()
                    state = "play"

                if btn_stage.is_clicked(pos):
                    state = "stage_list"
