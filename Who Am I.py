import pygame
import sys
import time
import os

pygame.init()

# ========== CONFIG ==========
# Ukuran untuk mobile (smartphone)
WIDTH, HEIGHT = 360, 640
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("WHO AM I?")

# Font sizes untuk mobile
FONT = pygame.font.SysFont("arial", 20, True)
SMALL_FONT = pygame.font.SysFont("arial", 16, True)
BIG_FONT = pygame.font.SysFont("arial", 36, True)

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
BLUE = (30, 30, 200)
YELLOW = (230, 230, 0)
GRAY = (200, 200, 200)
RED = (255, 0, 0)
DARK_GRAY = (100, 100, 100)  # Untuk stage terkunci

# ----------- DATA GAMBAR ----------
stages = [
    # Stage 1-5
    {"img": "stage1.png", "options": ["Pelangi", "Awan", "Petir", "Bulan"], "answer": 0},
    {"img": "stage2.png", "options": ["Bunga", "Batang", "Daun", "Akar"], "answer": 2},
    {"img": "stage3.png", "options": ["Biskuit", "Donat", "Kue", "Lolipop"], "answer": 3},
    {"img": "stage4.png", "options": ["Jendela", "Pintu", "Atap", "Kursi"], "answer": 0},
    {"img": "stage5.png", "options": ["Hidung", "Mata", "Mulut", "Telinga"], "answer": 1},
    # Stage 6-10
    {
        "questions": [
            {"img": "stage6_1.png", "options": ["Bus", "Sepeda", "Kapal", "Pesawat"], "answer": 0},
            {"img": "stage6_2.png", "options": ["Apel", "Jeruk", "Pisang", "Semangka"], "answer": 3},
            {"img": "stage6_3.png", "options": ["Lampu Hias", "Ayunan", "Lampu lalu lintas", "Pohon"], "answer": 2},
        ]
    },
    {
        "questions": [
            {"img": "stage7_1.png", "options": ["Meja", "Lemari", "Kursi", "Cermin"], "answer": 1},
            {"img": "stage7_2.png", "options": ["Kamera", "Kipas", "Wajan", "Kulkas"], "answer": 0},
            {"img": "stage7_3.png", "options": ["Tomat", "Wortel", "Terong", "Timun"], "answer": 0},
        ]
    },
    {
        "questions": [
            {"img": "stage8_1.png", "options": ["Sepatu", "Topi", "Kaos", "Celana"], "answer": 1},
            {"img": "stage8_2.png", "options": ["Bintang", "Bulan", "Matahari", "Bumi"], "answer": 0},
            {"img": "stage8_3.png", "options": ["Nasi", "Telur", "Wortel", "Permen"], "answer": 3},
        ]
    },
    {
        "questions": [
            {"img": "stage9_1.png", "options": ["Buku", "Bola", "Balon", "Boneka"], "answer": 2},
            {"img": "stage9_2.png", "options": ["Sendok", "Piring", "Garpu", "Sumpit"], "answer": 1},
            {"img": "stage9_3.png", "options": ["Teleskop", "Kacamata", "Lampu", "Cermin"], "answer": 0},
        ]
    },
    {
        "questions": [
            {"img": "stage10_1.png", "options": ["Roket", "Mobil", "Kapal", "Kereta"], "answer": 0},
            {"img": "stage10_2.png", "options": ["Busur", "Pedang", "Perisai", "Tombak"], "answer": 1},
            {"img": "stage10_3.png", "options": ["Pohon", "Gedung", "Menara", "Jembatan"], "answer": 0},
        ]
    },
]

# ============= GAME MODE =============
def select_mode():
    print("Pilih mode permainan:")
    print("1. Mode 1 - Hanya stage 1 yang terbuka")
    print("2. Mode 6 - Stage 1-6 terbuka")
    print("3. Mode All - Semua stage terbuka")
    
    while True:
        choice = input("Masukkan pilihan (1/2/3): ").strip()
        if choice == "1":
            return "mode1"
        elif choice == "2":
            return "mode6"
        elif choice == "3":
            return "modeall"
        else:
            print("Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")

# Pilih mode di awal
game_mode = select_mode()

# Tentukan stage yang terbuka berdasarkan mode
if game_mode == "mode1":
    unlocked_stages = [0]  # Hanya stage 1 terbuka
elif game_mode == "mode6":
    unlocked_stages = [0, 1, 2, 3, 4, 5]  # Stage 1-6 terbuka
else:  # modeall
    unlocked_stages = list(range(10))  # Semua stage terbuka

# ============= BUTTON CLASS =============
class Button:
    def __init__(self, x, y, w, h, text, color=GREEN, enabled=True):
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color
        self.enabled = enabled

    def draw(self):
        if self.enabled:
            pygame.draw.rect(screen, self.color, self.rect)
            pygame.draw.rect(screen, BLACK, self.rect, 2)
        else:
            pygame.draw.rect(screen, DARK_GRAY, self.rect)
            pygame.draw.rect(screen, BLACK, self.rect, 2)
        
        # Render teks dengan penyesuaian ukuran jika terlalu panjang
        max_width = self.rect.width - 10  # Margin 5px di setiap sisi
        
        # Coba dengan font normal dulu
        txt = FONT.render(self.text, True, BLACK)
        
        # Jika teks terlalu panjang, gunakan font lebih kecil
        if txt.get_width() > max_width:
            txt = SMALL_FONT.render(self.text, True, BLACK)
            # Jika masih terlalu panjang, potong teks
            if txt.get_width() > max_width:
                # Cari panjang maksimal yang bisa ditampung
                for i in range(len(self.text), 0, -1):
                    shortened = self.text[:i] + "..."
                    test_txt = SMALL_FONT.render(shortened, True, BLACK)
                    if test_txt.get_width() <= max_width:
                        txt = test_txt
                        break
        
        text_rect = txt.get_rect(center=self.rect.center)
        screen.blit(txt, text_rect)

    def is_clicked(self, pos):
        return self.enabled and self.rect.collidepoint(pos)


# ============= GAME STATE =============
state = "menu"
current_stage = 0
current_question = 0
result_type = None
flash_duration = 2.0
flash_start = None
game_completed = False

# Timer
timer_duration = 60
timer_start = None
timer_remaining = timer_duration

# Load images
def load_image_safe(filename, default_color, size=(100, 100)):
    """Load image dengan fallback ke surface warna"""
    try:
        if os.path.exists(filename):
            img = pygame.image.load(filename)
            return pygame.transform.scale(img, size)
    except:
        pass
    # Fallback ke surface warna
    surface = pygame.Surface(size)
    surface.fill(default_color)
    return surface

# Load images dengan ukuran mobile-friendly
correct_img = load_image_safe("images/correct.png", GREEN, (80, 80))
wrong_img = load_image_safe("images/wrong.png", RED, (80, 80))
timeout_img = load_image_safe("images/timeout.png", (255, 165, 0), (80, 80))

# ============= DRAW FUNCTIONS =============
def draw_menu():
    screen.fill(WHITE)
    # Title dengan posisi yang lebih baik untuk mobile
    title = BIG_FONT.render("WHO AM I?", True, BLACK)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 80))

    # Button dengan ukuran mobile-friendly
    btn_play.draw()
    btn_stage.draw()
    btn_exit.draw()

def draw_stage_list():
    screen.fill(WHITE)
    title = FONT.render("STAGE LIST", True, BLACK)
    screen.blit(title, (WIDTH//2 - title.get_width()//2, 40))

    btn_back.draw()
    
    # Gambar semua stage buttons dengan layout 2 kolom (5 baris)
    for btn in stage_buttons:
        btn.draw()
        # Tampilkan teks LOCKED untuk stage yang terkunci
        if not btn.enabled:
            locked_text = SMALL_FONT.render("LOCKED", True, WHITE)
            text_rect = locked_text.get_rect(center=btn.rect.center)
            screen.blit(locked_text, text_rect)

def draw_play():
    screen.fill(WHITE)

    btn_back.draw()
    
    # Tampilkan NEXT abu-abu hanya jika stage berikutnya terbuka
    if current_stage < 5 and current_stage + 1 in unlocked_stages:
        btn_next.draw()
    
    # Title untuk stage
    if current_stage < 5:
        text = FONT.render(f"STAGE {current_stage+1}", True, BLACK)
    else:
        text = FONT.render(f"STAGE {current_stage+1} - {current_question+1}/3", True, BLACK)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, 40))

    # Timer untuk stage 6-10
    if current_stage >= 5:
        timer_text = SMALL_FONT.render(f"Time: {int(timer_remaining)}s", True, BLACK if timer_remaining > 10 else RED)
        screen.blit(timer_text, (WIDTH - timer_text.get_width() - 20, 20))

    # Load dan tampilkan gambar
    if current_stage < 5:
        img_file = "images/" + stages[current_stage]["img"]
    else:
        img_file = "images/" + stages[current_stage]["questions"][current_question]["img"]
    
    try:
        img = pygame.image.load(img_file)
        img = pygame.transform.scale(img, (160, 160))
        screen.blit(img, (WIDTH//2 - 80, 90))
    except:
        placeholder = pygame.Surface((160, 160))
        placeholder.fill(BLUE)
        screen.blit(placeholder, (WIDTH//2 - 80, 90))

    # Draw options buttons
    for btn in option_buttons:
        btn.draw()

def draw_result():
    screen.fill(WHITE)

    btn_back.draw()
    
    if result_type == "correct":
        btn_next_result.draw()
    else:
        btn_retry.draw()

    text = FONT.render(f"STAGE {current_stage+1}", True, BLACK)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, 40))

    # Gambar result
    result_x = WIDTH//2 - 40
    if result_type == "correct":
        screen.blit(correct_img, (result_x, 120))
        message = FONT.render("Jawaban Benar!", True, GREEN)
    elif result_type == "wrong":
        screen.blit(wrong_img, (result_x, 120))
        message = FONT.render("Jawaban Salah!", True, RED)
    elif result_type == "timeout":
        screen.blit(timeout_img, (result_x, 120))
        message = FONT.render("Waktu Habis!", True, RED)
    
    screen.blit(message, (WIDTH//2 - message.get_width()//2, 220))

    # Instruksi
    if result_type == "correct":
        instruction = SMALL_FONT.render("Klik NEXT untuk melanjutkan", True, BLACK)
    else:
        instruction = SMALL_FONT.render("Klik RETRY untuk mengulang", True, BLACK)
    screen.blit(instruction, (WIDTH//2 - instruction.get_width()//2, 280))

def draw_correct_flash():
    screen.fill(WHITE)
    
    if current_stage < 5:
        text = FONT.render(f"STAGE {current_stage+1}", True, BLACK)
    else:
        text = FONT.render(f"STAGE {current_stage+1} - {current_question+1}/3", True, BLACK)
    screen.blit(text, (WIDTH//2 - text.get_width()//2, 40))
    
    # Gambar correct di tengah
    screen.blit(correct_img, (WIDTH//2 - 40, 120))
    
    message = FONT.render("Jawaban Benar!", True, GREEN)
    screen.blit(message, (WIDTH//2 - message.get_width()//2, 220))
    
    instruction = SMALL_FONT.render("Lanjut ke soal berikutnya...", True, BLACK)
    screen.blit(instruction, (WIDTH//2 - instruction.get_width()//2, 280))

def draw_congratulations():
    screen.fill(WHITE)
    
    congrats_text = BIG_FONT.render("SELAMAT!", True, GREEN)
    screen.blit(congrats_text, (WIDTH//2 - congrats_text.get_width()//2, 100))
    
    message = FONT.render("Anda telah menyelesaikan", True, BLACK)
    screen.blit(message, (WIDTH//2 - message.get_width()//2, 180))
    
    message2 = FONT.render("semua stage!", True, BLACK)
    screen.blit(message2, (WIDTH//2 - message2.get_width()//2, 220))
    
    btn_back.draw()
    
    instruction = SMALL_FONT.render("Klik BACK untuk kembali ke menu", True, BLACK)
    screen.blit(instruction, (WIDTH//2 - instruction.get_width()//2, 320))

def unlock_next_stage():
    """Membuka stage berikutnya jika belum terbuka"""
    global unlocked_stages
    next_stage = current_stage + 1
    if next_stage < len(stages) and next_stage not in unlocked_stages:
        unlocked_stages.append(next_stage)
        unlocked_stages.sort()
        update_stage_buttons()

def update_stage_buttons():
    """Update stage buttons berdasarkan stage yang terbuka"""
    for i, btn in enumerate(stage_buttons):
        if i in unlocked_stages:
            btn.color = YELLOW
            btn.enabled = True
        else:
            btn.color = DARK_GRAY
            btn.enabled = False

# ============= SET BUTTONS =============
# Button sizes dioptimalkan untuk mobile
button_width = 120
button_height = 45
button_spacing = 70

# Menu buttons
btn_play = Button(WIDTH//2 - button_width//2, 180, button_width, button_height, "PLAY")
btn_stage = Button(WIDTH//2 - button_width//2, 180 + button_spacing, button_width, button_height, "STAGE")
btn_exit = Button(WIDTH//2 - button_width//2, 180 + 2*button_spacing, button_width, button_height, "EXIT", color=(255, 80, 80))

# Navigation buttons
btn_back = Button(20, 20, 80, 35, "BACK", color=GRAY)
btn_next = Button(WIDTH - 100, 20, 80, 35, "NEXT", color=GRAY)
btn_retry = Button(WIDTH//2 - 50, 420, 100, 40, "RETRY", color=YELLOW)
btn_next_result = Button(WIDTH - 100, 20, 80, 35, "NEXT", color=GREEN)

# ============= STAGE LIST LAYOUT (2 KOLOM, 5 BARIS) =============
stage_buttons = []
button_width_stage = 70  # Lebar tombol stage
button_height_stage = 50  # Tinggi tombol stage
vertical_spacing = 65    # Jarak vertikal antar baris
horizontal_spacing = 100 # Jarak horizontal antar kolom

# Hitung posisi awal agar tombol terpusat
col1_x = WIDTH//2 - horizontal_spacing//2 - button_width_stage
col2_x = WIDTH//2 + horizontal_spacing//2
start_y = 90  # Posisi Y awal

# Buat tombol stage dalam layout 2 kolom, 5 baris
for row in range(5):  # 5 baris
    y = start_y + row * vertical_spacing
    
    # Kolom 1 (stage ganjil: 1, 3, 5, 7, 9)
    stage_num = row * 2 + 1
    if stage_num <= 10:
        stage_buttons.append(Button(col1_x, y, button_width_stage, button_height_stage, str(stage_num), YELLOW))
    
    # Kolom 2 (stage genap: 2, 4, 6, 8, 10)
    stage_num = row * 2 + 2
    if stage_num <= 10:
        stage_buttons.append(Button(col2_x, y, button_width_stage, button_height_stage, str(stage_num), YELLOW))

# Inisialisasi stage buttons berdasarkan mode
update_stage_buttons()

# ============= OPTION BUTTONS LAYOUT =============
# Option buttons untuk jawaban
option_button_width = 150  # Lebar untuk teks panjang
option_button_height = 45
option_spacing = 10

# Posisi option buttons
option_start_y = 270

# Hitung starting position untuk option buttons agar terpusat
total_option_width = 2 * option_button_width + option_spacing
option_start_x = (WIDTH - total_option_width) // 2

option_buttons = [
    Button(option_start_x, option_start_y, option_button_width, option_button_height, ""),
    Button(option_start_x + option_button_width + option_spacing, option_start_y, option_button_width, option_button_height, ""),
    Button(option_start_x, option_start_y + option_button_height + option_spacing, option_button_width, option_button_height, ""),
    Button(option_start_x + option_button_width + option_spacing, option_start_y + option_button_height + option_spacing, option_button_width, option_button_height, ""),
]

def update_option_buttons():
    if current_stage < 5:
        opts = stages[current_stage]["options"]
    else:
        opts = stages[current_stage]["questions"][current_question]["options"]
    for i in range(4):
        option_buttons[i].text = opts[i]

def reset_timer():
    global timer_start, timer_remaining
    timer_start = time.time()
    timer_remaining = timer_duration

def update_timer():
    global timer_remaining, state, result_type
    if current_stage >= 5 and state == "play":
        timer_remaining = timer_duration - (time.time() - timer_start)
        if timer_remaining <= 0:
            timer_remaining = 0
            result_type = "timeout"
            state = "result"

def update_flash():
    global state, current_stage, current_question, flash_start
    if state == "correct_flash" and flash_start is not None:
        if time.time() - flash_start >= flash_duration:
            if current_stage >= 5:
                if current_question < 2:
                    current_question += 1
                    update_option_buttons()
                    state = "play"
                else:
                    unlock_next_stage()
                    result_type = "correct"
                    state = "result"
            else:
                unlock_next_stage()
                result_type = "correct"
                state = "result"
            flash_start = None

def handle_correct_answer():
    global state, result_type, flash_start
    
    if current_stage < 5:
        unlock_next_stage()
        result_type = "correct"
        state = "result"
    else:
        result_type = "correct"
        flash_start = time.time()
        state = "correct_flash"

def handle_wrong_answer():
    global state, result_type
    
    result_type = "wrong"
    state = "result"

# ============= MAIN LOOP =============
clock = pygame.time.Clock()

while True:
    update_timer()
    update_flash()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()

            if state == "menu":
                if btn_play.is_clicked(pos):
                    current_stage = unlocked_stages[0]
                    current_question = 0
                    update_option_buttons()
                    if current_stage >= 5:
                        reset_timer()
                    state = "play"
                elif btn_stage.is_clicked(pos):
                    state = "stage_list"
                elif btn_exit.is_clicked(pos):
                    pygame.quit()
                    sys.exit()

            elif state == "stage_list":
                if btn_back.is_clicked(pos):
                    state = "menu"
                else:
                    for i, btn in enumerate(stage_buttons):
                        if btn.is_clicked(pos) and i < len(stages):
                            current_stage = i
                            current_question = 0
                            update_option_buttons()
                            if current_stage >= 5:
                                reset_timer()
                            state = "play"

            elif state == "play":
                if btn_back.is_clicked(pos):
                    state = "menu"
                elif btn_next.is_clicked(pos) and current_stage < 5:
                    if current_stage + 1 in unlocked_stages and current_stage < len(stages) - 1:
                        current_stage += 1
                        update_option_buttons()
                        if current_stage >= 5:
                            reset_timer()
                        state = "play"
                    else:
                        state = "menu"
                else:
                    for i, btn in enumerate(option_buttons):
                        if btn.is_clicked(pos):
                            if current_stage < 5:
                                if i == stages[current_stage]["answer"]:
                                    handle_correct_answer()
                                else:
                                    handle_wrong_answer()
                            else:
                                if i == stages[current_stage]["questions"][current_question]["answer"]:
                                    handle_correct_answer()
                                else:
                                    handle_wrong_answer()

            elif state == "result":
                if btn_back.is_clicked(pos):
                    state = "menu"
                elif result_type == "correct" and btn_next_result.is_clicked(pos):
                    if current_stage == len(stages) - 1:
                        game_completed = True
                        state = "congratulations"
                    else:
                        if current_stage + 1 in unlocked_stages:
                            current_stage += 1
                            current_question = 0
                            update_option_buttons()
                            if current_stage >= 5:
                                reset_timer()
                            state = "play"
                        else:
                            state = "menu"
                elif (result_type == "wrong" or result_type == "timeout") and btn_retry.is_clicked(pos):
                    current_question = 0
                    update_option_buttons()
                    if result_type == "timeout":
                        reset_timer()
                    state = "play"
                    
            elif state == "congratulations":
                if btn_back.is_clicked(pos):
                    game_completed = False
                    state = "menu"

    if state == "menu":
        draw_menu()
    elif state == "stage_list":
        draw_stage_list()
    elif state == "play":
        draw_play()
    elif state == "result":
        draw_result()
    elif state == "correct_flash":
        draw_correct_flash()
    elif state == "congratulations":
        draw_congratulations()

    pygame.display.flip()
    clock.tick(60)