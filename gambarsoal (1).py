import cairo
import math

# Utility: membuat canvas
def make_canvas(name, w=500, h=500):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(surface)

    # Background putih
    ctx.set_source_rgb(1, 1, 1)
    ctx.rectangle(0, 0, w, h)
    ctx.fill()

    return surface, ctx

# ============================================================
# Pelangi
# ============================================================
def draw_pelangi():
    surface, ctx = make_canvas("stage1.png")

    colors = [
        (1, 0, 0),     # Merah
        (1, 0.5, 0),   # Oranye
        (1, 1, 0),     # Kuning
        (0, 1, 0),     # Hijau
        (0, 0, 1),     # Biru
        (0.29, 0, 0.51) # Ungu
    ]
    
    radius = 200
    for i, color in enumerate(colors):
        ctx.set_source_rgb(*color)
        ctx.arc(250, 300, radius - i*20, math.pi, 2*math.pi)
        ctx.set_line_width(20)
        ctx.stroke()

    surface.write_to_png("stage1.png")


# ============================================================
# Daun
# ============================================================
def draw_daun():
    surface, ctx = make_canvas("stage2.png")

    ctx.set_source_rgb(0, 0.6, 0)
    ctx.move_to(250, 100)
    ctx.curve_to(400, 200, 400, 350, 250, 400)
    ctx.curve_to(100, 350, 100, 200, 250, 100)
    ctx.fill()

    # Tulang daun
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(5)
    ctx.move_to(250, 100)
    ctx.line_to(250, 400)
    ctx.stroke()

    surface.write_to_png("stage2.png")


# ============================================================
# Bus
# ============================================================
def draw_bus():
    surface, ctx = make_canvas("stage6_1.png")

    # Body bus
    ctx.set_source_rgb(1, 0, 0)
    ctx.rectangle(80, 150, 340, 180)
    ctx.fill()

    # Jendela
    ctx.set_source_rgb(0.8, 0.95, 1)
    for x in [120, 200, 280, 360]:
        ctx.rectangle(x, 170, 60, 50)
        ctx.fill()

    # Roda
    ctx.set_source_rgb(0, 0, 0)
    ctx.arc(150, 330, 40, 0, 2*math.pi)
    ctx.fill()
    ctx.arc(350, 330, 40, 0, 2*math.pi)
    ctx.fill()

    surface.write_to_png("stage6_1.png")


# ============================================================
# Semangka
# ============================================================
def draw_semangka():
    surface, ctx = make_canvas("stage6_2.png")

    # Kulit semangka (hijau)
    ctx.set_source_rgb(0, 0.6, 0)
    ctx.arc(250, 300, 180, math.pi, 2*math.pi)
    ctx.fill()

    # Daging merah
    ctx.set_source_rgb(1, 0, 0)
    ctx.arc(250, 300, 160, math.pi, 2*math.pi)
    ctx.fill()

    # Biji hitam
    ctx.set_source_rgb(0, 0, 0)
    for x in [200, 250, 300]:
        ctx.arc(x, 240, 10, 0, 2*math.pi)
        ctx.fill()

    surface.write_to_png("stage6_2.png")



# ============================================================
# Lampu Rambu Lalu Lintas
# ============================================================
def draw_lampu_rambu():
    surface, ctx = make_canvas("stage6_3.png")

    # Kotak rambu
    ctx.set_source_rgb(0.2, 0.2, 0.2)
    ctx.rectangle(180, 80, 140, 300)
    ctx.fill()

    # Lampu merah
    ctx.set_source_rgb(1, 0, 0)
    ctx.arc(250, 150, 40, 0, 2*math.pi)
    ctx.fill()

    # Lampu kuning
    ctx.set_source_rgb(1, 1, 0)
    ctx.arc(250, 240, 40, 0, 2*math.pi)
    ctx.fill()

    # Lampu hijau
    ctx.set_source_rgb(0, 1, 0)
    ctx.arc(250, 330, 40, 0, 2*math.pi)
    ctx.fill()

    surface.write_to_png("stage6_3.png")



# ============================================================
# Panggil semua fungsi
# ============================================================
draw_pelangi()
draw_daun()
draw_bus()
draw_semangka()
draw_lampu_rambu()



# gambar lemari dengan handle di tengah
import cairo
import math

WIDTH, HEIGHT = 600, 800
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# --- background ---
ctx.set_source_rgb(0.95, 0.95, 0.95)
ctx.rectangle(0, 0, WIDTH, HEIGHT)
ctx.fill()

# --- lemari parameters ---
cx, cy = 100, 100
w, h = 400, 600
corner_radius = 12

def rounded_rect(ctx, x, y, w, h, r):
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi/2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi/2)
    ctx.arc(x + r, y + h - r, r, math.pi/2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3*math.pi/2)
    ctx.close_path()

# --- main body ---
grad = cairo.LinearGradient(cx, cy, cx + w, cy + h)
grad.add_color_stop_rgb(0, 0.86, 0.70, 0.45)
grad.add_color_stop_rgb(1, 0.74, 0.55, 0.30)

rounded_rect(ctx, cx, cy, w, h, corner_radius)
ctx.set_source(grad)
ctx.fill_preserve()

ctx.set_line_width(4)
ctx.set_source_rgb(0.45, 0.30, 0.12)
ctx.stroke()

# --- top cornice ---
ctx.set_source_rgb(0.72, 0.54, 0.31)
ctx.rectangle(cx - 6, cy - 18, w + 12, 18)
ctx.fill()

# --- doors ---
door_x = cx
door_y = cy + 20
door_w = w / 2
door_h = h - 140

# left door
rounded_rect(ctx, door_x, door_y, door_w, door_h, 6)
ctx.set_source_rgb(0.86, 0.70, 0.45)
ctx.fill_preserve()
ctx.set_source_rgb(0.5, 0.33, 0.15)
ctx.set_line_width(2)
ctx.stroke()

# right door
rounded_rect(ctx, door_x + door_w, door_y, door_w, door_h, 6)
ctx.set_source_rgb(0.84, 0.68, 0.42)
ctx.fill_preserve()
ctx.set_source_rgb(0.48, 0.31, 0.13)
ctx.set_line_width(2)
ctx.stroke()

# --- wood grain ---
ctx.set_line_width(1)
ctx.set_source_rgba(0.6, 0.38, 0.18, 0.25)

for i in range(8):
    y = door_y + 20 + i * (door_h / 8)
    ctx.move_to(door_x + 8, y + math.sin(i*0.8)*6)
    ctx.curve_to(door_x + door_w*0.3, y + math.sin(i*0.6)*8,
                 door_x + door_w*0.7, y - math.sin(i*0.4)*6,
                 door_x + door_w - 8, y)
    ctx.stroke()

for i in range(8):
    y = door_y + 20 + i * (door_h / 8)
    ctx.move_to(door_x + door_w + 8, y - math.sin(i*0.8)*6)
    ctx.curve_to(door_x + door_w + door_w*0.3, y - math.sin(i*0.6)*8,
                 door_x + door_w + door_w*0.7, y + math.sin(i*0.4)*6,
                 door_x + w - 8, y)
    ctx.stroke()

# --- HANDLE (centered) ---
def draw_center_handle(x_center, y, length=110):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(7)

    # Silver gradient
    grad_h = cairo.LinearGradient(x_center, y, x_center, y+length)
    grad_h.add_color_stop_rgb(0, 0.9, 0.9, 0.9)
    grad_h.add_color_stop_rgb(1, 0.6, 0.6, 0.6)

    ctx.set_source(grad_h)
    ctx.move_to(x_center, y)
    ctx.line_to(x_center, y + length)
    ctx.stroke()

# LEFT door handle
left_center = door_x + (door_w / 2)
draw_center_handle(left_center, door_y + 70)

# RIGHT door handle
right_center = door_x + door_w + (door_w / 2)
draw_center_handle(right_center, door_y + 70)

# --- drawers ---
drawer_h = 60
gap = 12
for i in range(2):
    dx = cx + 12
    dy = cy + h - (2 - i) * (drawer_h + gap) + 20
    dw = w - 24

    rounded_rect(ctx, dx, dy, dw, drawer_h, 8)
    ctx.set_source_rgb(0.80, 0.63, 0.38)
    ctx.fill_preserve()

    ctx.set_source_rgb(0.48, 0.32, 0.14)
    ctx.set_line_width(2)
    ctx.stroke()

    # mini handle (centered)
    ctx.set_line_width(6)
    ctx.set_source_rgb(0.35, 0.23, 0.10)
    ctx.move_to(dx + dw*0.45, dy + drawer_h/2)
    ctx.line_to(dx + dw*0.55, dy + drawer_h/2)
    ctx.stroke()

# SAVE
surface.write_to_png("stage7_1.png")
print("stage7_1.png dibuat.")

# Gambar kamera
import cairo
import math

WIDTH, HEIGHT = 600, 400
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# ---------- Background ----------
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# ---------- Helpers ----------
def rounded_rect_path(ctx, x, y, w, h, r):
    # create a rounded rectangle path
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi/2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi/2)
    ctx.arc(x + r, y + h - r, r, math.pi/2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3*math.pi/2)
    ctx.close_path()

# ---------- Speaker cabinet ----------
cab_x, cab_y = 70, 40
cab_w, cab_h = 460, 320
corner = 20

# cabinet gradient (wood / dark)
grad = cairo.LinearGradient(cab_x, cab_y, cab_x + cab_w, cab_y + cab_h)
grad.add_color_stop_rgb(0.0, 0.15, 0.15, 0.18)
grad.add_color_stop_rgb(1.0, 0.08, 0.08, 0.10)
rounded_rect_path(ctx, cab_x, cab_y, cab_w, cab_h, corner)
ctx.set_source(grad)
ctx.fill_preserve()
ctx.set_source_rgb(0.03, 0.03, 0.03)
ctx.set_line_width(4)
ctx.stroke()

# slight inner inset (faceplate)
inset = 18
rounded_rect_path(ctx, cab_x + inset, cab_y + inset, cab_w - 2*inset, cab_h - 2*inset, corner - 6)
ctx.set_source_rgb(0.06, 0.06, 0.07)
ctx.fill_preserve()
ctx.set_source_rgba(1,1,1,0.03)
ctx.set_line_width(2)
ctx.stroke()

# ---------- Woofer (big speaker) ----------
woofer_cx = cab_x + cab_w*0.5
woofer_cy = cab_y + cab_h*0.58
woofer_r = 90

# outer rim
ctx.set_source_rgb(0.06, 0.06, 0.06)
ctx.arc(woofer_cx, woofer_cy, woofer_r + 18, 0, 2*math.pi)
ctx.fill()

# inner rim (metal)
ctx.set_source_rgb(0.12, 0.12, 0.12)
ctx.arc(woofer_cx, woofer_cy, woofer_r + 6, 0, 2*math.pi)
ctx.fill()

# cone (gradient)
cone_grad = cairo.RadialGradient(woofer_cx - 20, woofer_cy - 10, 20, woofer_cx, woofer_cy, woofer_r)
cone_grad.add_color_stop_rgb(0.0, 0.35, 0.35, 0.35)
cone_grad.add_color_stop_rgb(1.0, 0.08, 0.08, 0.08)
ctx.set_source(cone_grad)
ctx.arc(woofer_cx, woofer_cy, woofer_r, 0, 2*math.pi)
ctx.fill()

# dust cap
ctx.set_source_rgb(0.02, 0.02, 0.02)
ctx.arc(woofer_cx, woofer_cy, 26, 0, 2*math.pi)
ctx.fill()

# woofer grooves (subtle)
ctx.set_line_width(1.5)
ctx.set_source_rgba(0,0,0,0.15)
for r in range(woofer_r - 10, 10, -10):
    ctx.arc(woofer_cx, woofer_cy, r, 0, 2*math.pi)
    ctx.stroke()

# ---------- Tweeter (small speaker) ----------
twee_cx = cab_x + cab_w*0.25
twee_cy = cab_y + cab_h*0.28
twee_r = 30

ctx.set_source_rgb(0.07, 0.07, 0.07)
ctx.arc(twee_cx, twee_cy, twee_r + 8, 0, 2*math.pi)
ctx.fill()

ctx.set_source_rgb(0.18, 0.18, 0.18)
ctx.arc(twee_cx, twee_cy, twee_r + 2, 0, 2*math.pi)
ctx.fill()

ctx.set_source_rgb(0.02, 0.02, 0.02)
ctx.arc(twee_cx, twee_cy, 12, 0, 2*math.pi)
ctx.fill()

# ---------- Port (bass reflex) ----------
port_x = cab_x + cab_w*0.78
port_y = cab_y + cab_h*0.32
port_r = 14
ctx.set_source_rgb(0,0,0)
ctx.arc(port_x, port_y, port_r+4, 0, 2*math.pi)
ctx.fill()
ctx.set_source_rgb(0.12,0.12,0.12)
ctx.arc(port_x, port_y, port_r, 0, 2*math.pi)
ctx.fill()

# ---------- Grille (subtle dotted pattern overlay) ----------
# use semi-transparent dots over speaker face
ctx.set_source_rgba(1,1,1,0.03)
dot_spacing = 18
x0 = cab_x + inset + 10
y0 = cab_y + inset + 10
x1 = cab_x + cab_w - inset - 10
y1 = cab_y + cab_h - inset - 10
for xx in range(int(x0), int(x1), dot_spacing):
    for yy in range(int(y0), int(y1), dot_spacing):
        # skip dots inside woofer big rim to let woofer appear clearly
        dx = xx - woofer_cx
        dy = yy - woofer_cy
        if dx*dx + dy*dy < (woofer_r + 30)**2:
            continue
        ctx.arc(xx, yy, 2.2, 0, 2*math.pi)
        ctx.fill()

# ---------- Labels / knobs ----------
# small volume knob
knob_cx = cab_x + cab_w*0.12
knob_cy = cab_y + cab_h*0.78
ctx.set_source_rgb(0.1,0.1,0.1)
ctx.arc(knob_cx, knob_cy, 14, 0, 2*math.pi)
ctx.fill()
ctx.set_source_rgb(0.8,0.8,0.8)
ctx.set_line_width(3)
ctx.move_to(knob_cx, knob_cy - 10)
ctx.line_to(knob_cx, knob_cy - 4)
ctx.stroke()

# small LED indicator
led_x = cab_x + cab_w - 40
led_y = cab_y + 28
ctx.set_source_rgb(0.9, 0.15, 0.15)
ctx.arc(led_x, led_y, 6, 0, 2*math.pi)
ctx.fill()

# ---------- Shadow under cabinet ----------
ctx.set_source_rgba(0, 0, 0, 0.18)
ctx.arc(cab_x + cab_w/2, cab_y + cab_h + 6, cab_w*0.45, 0, 2*math.pi)
ctx.fill()

# ---------- Save ----------
surface.write_to_png("stage7_2.png")
print("stage7_1.png dibuat")

# gambar tomat
import cairo
import math

W, H = 500, 500
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surface)

# background putih
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# --- FUNGSI MENGGAMBAR TOMAT ---
def draw_tomato(x, y, scale=1.0):

    # ============================
    # 1. BADAN TOMAT (BULAT)
    # ============================
    ctx.arc(x, y, 110*scale, 0, 2*math.pi)
    ctx.set_source_rgb(0.95, 0.15, 0.10)   # merah tomat
    ctx.fill()

    # highlight (pantulan cahaya)
    ctx.arc(x - 40*scale, y - 40*scale, 35*scale, 0, 2*math.pi)
    ctx.set_source_rgba(1, 1, 1, 0.33)
    ctx.fill()

    # shading bagian bawah
    ctx.arc(x + 30*scale, y + 45*scale, 60*scale, 0, 2*math.pi)
    ctx.set_source_rgba(0, 0, 0, 0.12)
    ctx.fill()


    # ============================
    # 2. DAUN HIJAU
    # ============================
    ctx.set_source_rgb(0.1, 0.55, 0.15)
    ctx.set_line_width(22 * scale)
    
    leaves = [
        (x, y - 110*scale, x - 40*scale, y - 180*scale),
        (x, y - 110*scale, x + 40*scale, y - 180*scale),
        (x, y - 110*scale, x - 80*scale, y - 150*scale),
        (x, y - 110*scale, x + 80*scale, y - 150*scale),
    ]

    for (sx, sy, ex, ey) in leaves:
        ctx.move_to(sx, sy)
        ctx.curve_to(sx, sy - 20*scale, ex, ey + 20*scale, ex, ey)
        ctx.stroke()

    # pusat daun (bintang kecil)
    ctx.set_source_rgb(0.05, 0.4, 0.1)
    ctx.arc(x, y - 110*scale, 16*scale, 0, 2*math.pi)
    ctx.fill()


# Gambar tomat di tengah
draw_tomato(W/2, H/2 + 60, scale=1.1)

surface.write_to_png("stage7_3.png")
print("stage7_3.png")


# Gambar Lolipop
import cairo
import math

WIDTH, HEIGHT = 500, 500
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# Background putih
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# ------------------------
#  Batang lolipop
# ------------------------
ctx.set_line_width(18)
ctx.set_source_rgb(0.85, 0.75, 0.6)  # warna kayu
ctx.move_to(250, 380)
ctx.line_to(250, 500)
ctx.stroke()

# ------------------------
#  Kepala lolipop (spiral)
# ------------------------
cx, cy = 250, 250       # center lolipop
radius = 120
ctx.set_line_width(14)

# Warna spiral
colors = [
    (1, 0.2, 0.4),   # merah muda
    (1, 0.6, 0.1),   # oranye
    (1, 1, 0),       # kuning
    (0, 0.8, 0.3),   # hijau
    (0.3, 0.5, 1),   # biru
    (0.7, 0.3, 1)    # ungu
]

angle = 0
turns = 5            # jumlah putaran spiral
steps = 600          # detail

for i in range(steps):
    t = i / steps
    r = radius * (1 - t)
    angle = t * turns * 2 * math.pi

    # pilih warna sesuai progres spiral
    cidx = int(t * (len(colors)-1))
    ctx.set_source_rgb(*colors[cidx])

    x = cx + r * math.cos(angle)
    y = cy + r * math.sin(angle)

    if i == 0:
        ctx.move_to(x, y)
    else:
        ctx.line_to(x, y)

ctx.stroke()

# Lingkaran luar
ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(5)
ctx.arc(cx, cy, radius + 8, 0, 2*math.pi)
ctx.stroke()

# Simpan file
surface.write_to_png("stage3.png")
print("stage3.png dibuat")



# Gambar topi pesta
import cairo
import math

WIDTH, HEIGHT = 500, 500
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# background
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# -----------------------
#  Topi kerucut
# -----------------------
# posisi
cx, cy = 250, 320
top_x, top_y = 250, 120
radius = 130

# segitiga topi
ctx.set_source_rgb(0.2, 0.5, 0.9)  # biru cerah
ctx.move_to(top_x, top_y)
ctx.line_to(cx - radius, cy)
ctx.line_to(cx + radius, cy)
ctx.close_path()
ctx.fill_preserve()

ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(4)
ctx.stroke()

# -----------------------
#  Pola garis di topi
# -----------------------
ctx.set_line_width(6)
ctx.set_source_rgb(1, 0.8, 0)  # kuning

for i in range(5):
    y = top_y + (cy - top_y) * (i + 1) / 6
    ctx.move_to(cx - (radius * (i + 1) / 6), y)
    ctx.line_to(cx + (radius * (i + 1) / 6), y)
    ctx.stroke()

# -----------------------
#  Pom-pom di atas topi
# -----------------------
ctx.set_source_rgb(1, 0.2, 0.4)  # merah muda
ctx.arc(top_x, top_y - 12, 20, 0, 2 * math.pi)
ctx.fill()

# garis kecil dekorasi pom-pom
ctx.set_line_width(4)
ctx.set_source_rgb(1, 0.2, 0.4)
for a in range(12):
    ang = a * (2 * math.pi / 12)
    x1 = top_x + 20 * math.cos(ang)
    y1 = top_y - 12 + 20 * math.sin(ang)
    x2 = top_x + 32 * math.cos(ang)
    y2 = top_y - 12 + 32 * math.sin(ang)
    ctx.move_to(x1, y1)
    ctx.line_to(x2, y2)
    ctx.stroke()

surface.write_to_png("stage8_1.png")
print("stage8_1.png dibuat!")

# Gambar balon
import cairo
import math

WIDTH, HEIGHT = 500, 600
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# Background putih
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# -----------------------
#  Balon
# -----------------------
cx, cy = 250, 250
rx, ry = 110, 150   # ukuran oval

# warna balon
ctx.set_source_rgb(0.9, 0.1, 0.2)  # merah
ctx.save()
ctx.translate(cx, cy)
ctx.scale(rx, ry)
ctx.arc(0, 0, 1, 0, 2 * math.pi)
ctx.restore()
ctx.fill_preserve()

# outline
ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(4)
ctx.stroke()

# -----------------------
#  Highlight (pantulan cahaya)
# -----------------------
ctx.set_source_rgba(1, 1, 1, 0.5)
ctx.save()
ctx.translate(cx - 35, cy - 40)
ctx.scale(30, 50)
ctx.arc(0, 0, 1, 0, 2 * math.pi)
ctx.restore()
ctx.fill()

# -----------------------
#  Pengikat balon
# -----------------------
ctx.set_source_rgb(0, 0, 0)
ctx.move_to(cx - 20, cy + ry - 10)
ctx.line_to(cx + 10, cy + ry + 20)
ctx.stroke()

# -----------------------
#  Tali balon
# -----------------------
ctx.set_line_width(3)
ctx.move_to(cx + 10, cy + ry + 20)
for i in range(5):
    ctx.rel_curve_to(20, 30, -20, 30, 0, 60)
ctx.stroke()

# Simpan
surface.write_to_png("stage9_1.png")
print("stage9_1.png dibuat!")

# Gambar Pohon
import cairo
import math

# ukuran kanvas
W, H = 500, 600
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surface)

# background
ctx.set_source_rgb(0.95, 0.95, 0.95)
ctx.paint()

# --- fungsi menggambar pohon ---
def draw_tree(x, y, scale=1.0):
    # Batang
    ctx.set_source_rgb(0.40, 0.25, 0.10)
    ctx.move_to(x - 20*scale, y)
    ctx.line_to(x + 20*scale, y)
    ctx.line_to(x + 10*scale, y - 120*scale)
    ctx.line_to(x - 10*scale, y - 120*scale)
    ctx.close_path()
    ctx.fill()

    # Daun  (gabungan beberapa lingkaran → tampak rimbun)
    ctx.set_source_rgb(0.15, 0.55, 0.20)
    leaf_centers = [
        (x,        y - 150),
        (x - 40,   y - 130),
        (x + 40,   y - 130),
        (x - 25,   y - 170),
        (x + 25,   y - 170),
    ]
    for (lx, ly) in leaf_centers:
        ctx.arc(lx, ly, 45*scale, 0, 2*math.pi)
        ctx.fill()

    # Tambahan highlight daun (agar tidak flat)
    ctx.set_source_rgba(0.2, 0.8, 0.3, 0.25)
    for (lx, ly) in leaf_centers:
        ctx.arc(lx + 10*scale, ly - 10*scale, 30*scale, 0, 2*math.pi)
        ctx.fill()

# Panggil fungsi
draw_tree(250, 500, scale=1.1)

# Simpan
surface.write_to_png("stage10_3.png")
print("Saved stage10_3.png")

# Gambar Mata
import cairo
import math

WIDTH, HEIGHT = 600, 400
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# Background putih
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# -----------------------
#  Bentuk mata (outline)
# -----------------------
cx, cy = 300, 200
rx, ry = 180, 80

ctx.set_line_width(6)
ctx.set_source_rgb(0, 0, 0)

# kelopak mata atas
ctx.move_to(cx - rx, cy)
ctx.curve_to(cx - rx/2, cy - ry, cx + rx/2, cy - ry, cx + rx, cy)
# kelopak mata bawah
ctx.curve_to(cx + rx/2, cy + ry, cx - rx/2, cy + ry, cx - rx, cy)
ctx.stroke()

# -----------------------
#  Iris mata
# -----------------------
iris_r = 55
ctx.set_source_rgb(0.2, 0.5, 1)  # biru
ctx.arc(cx, cy, iris_r, 0, 2*math.pi)
ctx.fill_preserve()
ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(3)
ctx.stroke()

# -----------------------
#  Pupil
# -----------------------
ctx.set_source_rgb(0, 0, 0)
ctx.arc(cx, cy, 25, 0, 2*math.pi)
ctx.fill()

# -----------------------
#  Highlight (kilau mata)
# -----------------------
ctx.set_source_rgb(1, 1, 1)
ctx.arc(cx - 20, cy - 20, 12, 0, 2*math.pi)
ctx.fill()

ctx.set_source_rgba(1, 1, 1, 0.7)
ctx.arc(cx + 10, cy + 5, 6, 0, 2*math.pi)
ctx.fill()

# -----------------------
#  Bulu mata
# -----------------------
ctx.set_line_width(5)
for i in range(-4, 5):
    angle = (i / 6) * 1.3  # sudut per bulu mata
    x1 = cx + math.cos(angle) * rx * 0.9
    y1 = cy + math.sin(angle) * (-ry) * 0.9
    x2 = cx + math.cos(angle) * (rx + 25)
    y2 = cy + math.sin(angle) * (-ry - 25)
    ctx.move_to(x1, y1)
    ctx.line_to(x2, y2)
ctx.stroke()

# Simpan gambar
surface.write_to_png("stage5.png")
print("stage5.png dibuat!")

# Gambar Roket
import cairo
import math

WIDTH, HEIGHT = 600, 800
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# Background
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# -------------------------
#  BADAN ROKET
# -------------------------
cx, cy = 300, 350

# Badan utama
ctx.set_source_rgb(0.9, 0.9, 0.9)   # abu-abu terang
ctx.move_to(cx - 70, cy + 150)
ctx.curve_to(cx - 70, cy - 100, cx - 30, cy - 200, cx, cy - 260)
ctx.curve_to(cx + 30, cy - 200, cx + 70, cy - 100, cx + 70, cy + 150)
ctx.close_path()
ctx.fill_preserve()

ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(6)
ctx.stroke()

# -------------------------
#  HIDUNG ROKET
# -------------------------
ctx.set_source_rgb(0.8, 0.1, 0.1)   # merah
ctx.move_to(cx - 30, cy - 260)
ctx.line_to(cx, cy - 330)
ctx.line_to(cx + 30, cy - 260)
ctx.close_path()
ctx.fill()

# -------------------------
#  JENDELA ROKET
# -------------------------
ctx.set_source_rgb(0.2, 0.4, 1)  # biru
ctx.arc(cx, cy - 150, 40, 0, 2*math.pi)
ctx.fill_preserve()

ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(5)
ctx.stroke()

# Highlight jendela
ctx.set_source_rgba(1, 1, 1, 0.5)
ctx.arc(cx - 15, cy - 165, 15, 0, 2*math.pi)
ctx.fill()

# -------------------------
#  SIRIP ROKET
# -------------------------
ctx.set_source_rgb(0.9, 0.2, 0.2)

# sirip kiri
ctx.move_to(cx - 70, cy + 40)
ctx.line_to(cx - 130, cy + 150)
ctx.line_to(cx - 70, cy + 150)
ctx.close_path()
ctx.fill()

# sirip kanan
ctx.move_to(cx + 70, cy + 40)
ctx.line_to(cx + 130, cy + 150)
ctx.line_to(cx + 70, cy + 150)
ctx.close_path()
ctx.fill()

# -------------------------
#  API DARI MESIN
# -------------------------
ctx.set_line_width(3)

# api besar (oranye)
ctx.set_source_rgb(1, 0.5, 0)
ctx.move_to(cx - 40, cy + 150)
ctx.curve_to(cx - 20, cy + 260, cx + 20, cy + 260, cx + 40, cy + 150)
ctx.fill()

# api kecil (kuning)
ctx.set_source_rgb(1, 0.85, 0)
ctx.move_to(cx - 20, cy + 150)
ctx.curve_to(cx - 10, cy + 230, cx + 10, cy + 230, cx + 20, cy + 150)
ctx.fill()

# -------------------------
# SIMPAN
# -------------------------
surface.write_to_png("stage10_1.png")
print("stage10_1.png dibuat!")

# Gambar Jendela
import cairo

WIDTH, HEIGHT = 600, 600
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# Background putih
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# -------------------------
#  Bingkai luar jendela
# -------------------------
x, y = 150, 100
w, h = 300, 400

ctx.set_line_width(12)
ctx.set_source_rgb(0.4, 0.2, 0)  # coklat kayu
ctx.rectangle(x, y, w, h)
ctx.stroke()

# -------------------------
#  Kaca jendela
# -------------------------
ctx.set_source_rgb(0.6, 0.8, 1.0)  # biru kaca
ctx.rectangle(x + 10, y + 10, w - 20, h - 20)
ctx.fill()

# -------------------------
#  Garis pembagi (kusen)
# -------------------------
ctx.set_source_rgb(0.4, 0.2, 0)
ctx.set_line_width(10)

# garis vertikal tengah
ctx.move_to(x + w/2, y + 10)
ctx.line_to(x + w/2, y + h - 10)
ctx.stroke()

# garis horizontal tengah
ctx.move_to(x + 10, y + h/2)
ctx.line_to(x + w - 10, y + h/2)
ctx.stroke()

# -------------------------
# Highlight kaca (pantulan cahaya)
# -------------------------
ctx.set_source_rgba(1, 1, 1, 0.4)
ctx.move_to(x + 40, y + 40)
ctx.line_to(x + 120, y + 40)
ctx.line_to(x + 40, y + 150)
ctx.close_path()
ctx.fill()

# -------------------------
# Simpan
# -------------------------
surface.write_to_png("stage4.png")
print("stage4.png dibuat!")

# Gambar Pedang
import cairo
import math
import random

W, H = 800, 300
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surface)

# Background
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# Helper to draw a rounded rectangle path
def rounded_rect(x, y, w, h, r):
    ctx.new_path()
    ctx.arc(x + w - r, y + r, r, -math.pi/2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi/2)
    ctx.arc(x + r, y + h - r, r, math.pi/2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 3*math.pi/2)
    ctx.close_path()

# Parameters
x0, y0 = 60, H/2 - 24
x1, y1 = 720, H/2 + 24

# Bat body
ctx.new_path()
ctx.move_to(x0, H/2 - 6)
ctx.curve_to(220, H/2 - 12, 440, H/2 - 60, x1 - 60, H/2 - 70)
ctx.line_to(x1, H/2)
ctx.line_to(x1 - 60, H/2 + 70)
ctx.curve_to(440, H/2 + 60, 220, H/2 + 12, x0, H/2 + 6)
ctx.close_path()

# Fill wood color
ctx.set_source_rgb(0.85, 0.6, 0.35)
ctx.fill_preserve()

ctx.set_source_rgb(0.18, 0.12, 0.06)
ctx.set_line_width(3)
ctx.stroke()

# Radial shading
lg = cairo.RadialGradient((x0 + x1)/2, H/2, 10, (x0 + x1)/2 + 120, H/2, 420)
lg.add_color_stop_rgba(0.0, 0.98, 0.82, 0.6, 0.0)
lg.add_color_stop_rgba(0.4, 0.0, 0.0, 0.0, 0.08)
lg.add_color_stop_rgba(1.0, 0.0, 0.0, 0.0, 0.28)
ctx.set_source(lg)
ctx.fill()

# Highlight
ctx.set_line_width(12)
ctx.set_source_rgba(1, 1, 1, 0.25)
ctx.move_to(x0 + 120, H/2 - 30)
ctx.curve_to(x0 + 320, H/2 - 65, x1 - 180, H/2 - 50, x1 - 50, H/2 - 18)
ctx.stroke()

# Wood grain
ctx.set_line_width(1.2)
ctx.set_source_rgba(0.55, 0.34, 0.18, 0.25)
for i in range(18):
    t0 = random.uniform(0.05, 0.15)
    t1 = random.uniform(0.85, 0.98)
    yoff = random.uniform(-40, 40)
    ctrl = random.uniform(0.2, 0.8)
    x_start = x0 + (x1 - x0) * t0
    x_end = x0 + (x1 - x0) * t1
    ctx.move_to(x_start, H/2 + random.uniform(-8, 8))
    ctx.curve_to(x_start + (x_end-x_start)*ctrl, H/2 - 10 + yoff*0.2,
                 x_start + (x_end-x_start)*(1-ctrl), H/2 + 10 + yoff*0.2,
                 x_end, H/2 + random.uniform(-8, 8))
    ctx.stroke()

# Grip band
grip_x = x0 + 8
grip_w = 110
ctx.set_line_width(1)
rounded_rect(grip_x, H/2 - 22, grip_w, 44, 10)
ctx.set_source_rgb(0.15, 0.08, 0.04)
ctx.fill_preserve()
ctx.set_source_rgb(0.08, 0.04, 0.02)
ctx.set_line_width(2)
ctx.stroke()

# Grip wraps
ctx.set_line_width(3)
ctx.set_source_rgba(0.95, 0.85, 0.7, 0.12)
for i in range(6):
    y_top = H/2 - 18 + i * 6
    ctx.move_to(grip_x + 8 + i*12, y_top)
    ctx.line_to(grip_x + 8 + i*12 + 24, y_top + 8)
    ctx.stroke()

# Knob
ctx.set_source_rgb(0.18, 0.12, 0.06)
ctx.arc(x0 - 6, H/2, 14, 0, 2*math.pi)
ctx.fill()

ctx.set_source_rgb(0.05, 0.03, 0.02)
ctx.set_line_width(2)
ctx.stroke()

# SAVE
surface.write_to_png("stage10_2.png")
print("stage10_2.png dibuat")




# Gambar Piring
import cairo
import math

W, H = 600, 600
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surface)

# Background
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

cx, cy = W/2, H/2

# ========================
# Outer Plate (rim)
# ========================
ctx.new_path()
ctx.arc(cx, cy, 200, 0, 2*math.pi)

# Gradient for rim
rim = cairo.RadialGradient(cx, cy, 60, cx, cy, 220)
rim.add_color_stop_rgb(0.0, 0.95, 0.95, 0.95)   # bright center
rim.add_color_stop_rgb(0.7, 0.82, 0.82, 0.82)   # mid
rim.add_color_stop_rgb(1.0, 0.65, 0.65, 0.65)   # darker edge

ctx.set_source(rim)
ctx.fill()

# ========================
# Inner Plate (bowl area)
# ========================
ctx.new_path()
ctx.arc(cx, cy, 130, 0, 2*math.pi)

bowl = cairo.RadialGradient(cx, cy, 30, cx, cy, 140)
bowl.add_color_stop_rgb(0.0, 1, 1, 1)
bowl.add_color_stop_rgb(0.9, 0.80, 0.80, 0.80)
bowl.add_color_stop_rgb(1.0, 0.70, 0.70, 0.70)

ctx.set_source(bowl)
ctx.fill()

# ========================
# Inner Shadow to create depth
# ========================
ctx.new_path()
ctx.arc(cx, cy, 130, 0, 2*math.pi)
ctx.set_source_rgba(0, 0, 0, 0.12)
ctx.set_line_width(18)
ctx.stroke()

# ========================
# Highlight (gloss)
# ========================
ctx.set_line_width(16)
ctx.set_source_rgba(1, 1, 1, 0.35)
ctx.move_to(cx - 110, cy - 120)
ctx.arc(cx, cy, 160, math.radians(210), math.radians(250))
ctx.stroke()

# Optional: Center gloss streak
ctx.set_line_width(8)
ctx.set_source_rgba(1, 1, 1, 0.20)
ctx.arc(cx, cy, 60, math.radians(200), math.radians(260))
ctx.stroke()

# Save
surface.write_to_png("stage9_2.png")
print("stage9_2.png dibuat!")


# Gambar Teleskop
import cairo
import math

W, H = 600, 500
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surface)

# ===== Background =====
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# ===== Helper: draw rounded rectangle =====
def round_rect(x, y, w, h, r):
    ctx.new_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0)
    ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi)
    ctx.arc(x+r, y+r, r, math.pi, 3*math.pi/2)
    ctx.close_path()

# =====================================
#           TABUNG TELESKOP
# =====================================
ctx.set_source_rgb(0.75, 0.80, 0.90)  # body
round_rect(150, 150, 300, 60, 30)
ctx.fill()

# Outline
ctx.set_line_width(3)
ctx.set_source_rgb(0.2, 0.2, 0.25)
round_rect(150, 150, 300, 60, 30)
ctx.stroke()

# =====================================
#              Lensa depan
# =====================================
ctx.set_source_rgb(0.3, 0.4, 0.9)
ctx.arc(450, 180, 35, 0, 2*math.pi)
ctx.fill()

ctx.set_line_width(4)
ctx.set_source_rgb(0.1, 0.15, 0.25)
ctx.arc(450, 180, 35, 0, 2*math.pi)
ctx.stroke()

# Highlight lensa
ctx.set_line_width(8)
ctx.set_source_rgba(1, 1, 1, 0.35)
ctx.arc(450, 180, 30, -1.2, -0.4)
ctx.stroke()

# =====================================
#       Cincin hitam di ujung lensa
# =====================================
ctx.set_source_rgb(0.1, 0.1, 0.1)
round_rect(430, 150, 45, 60, 25)
ctx.fill()

# =====================================
#          Eyepiece (Mata Teleskop)
# =====================================
ctx.set_source_rgb(0.2, 0.2, 0.25)
round_rect(130, 165, 40, 30, 10)
ctx.fill()

# =====================================
#            TRIPOD KAKI
# =====================================
ctx.set_line_width(14)
ctx.set_line_cap(cairo.LineCap.ROUND)
ctx.set_source_rgb(0.35, 0.22, 0.1)

# kaki kiri
ctx.move_to(250, 250)
ctx.line_to(150, 420)
ctx.stroke()

# kaki kanan
ctx.move_to(250, 250)
ctx.line_to(350, 420)
ctx.stroke()

# kaki tengah
ctx.move_to(250, 250)
ctx.line_to(250, 420)
ctx.stroke()

# =====================================
#        Penyangga teleskop
# =====================================
ctx.set_line_width(12)
ctx.set_source_rgb(0.15, 0.15, 0.15)
ctx.move_to(250, 250)
ctx.line_to(200, 210)
ctx.stroke()

ctx.move_to(250, 250)
ctx.line_to(300, 210)
ctx.stroke()

# dudukan
ctx.set_line_width(25)
ctx.move_to(250, 250)
ctx.line_to(250, 230)
ctx.stroke()

# =====================================
#      Simpan Gambar
# =====================================
surface.write_to_png("stage9_3.png")
print("stage9_3.png dibuat!")

# Gambar Bintang
import cairo
import math

W, H = 500, 500
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surface)

# ===== Background =====
ctx.set_source_rgb(1, 1, 1)  # putih
ctx.paint()

cx, cy = W/2, H/2     # posisi tengah
outer_r = 150         # radius luar (ujung bintang)
inner_r = 60          # radius dalam (lekukan bintang)
points = []

# Hitung titik bintang
for i in range(10):
    angle = math.radians(i * 36 - 90)
    r = outer_r if i % 2 == 0 else inner_r
    x = cx + r * math.cos(angle)
    y = cy + r * math.sin(angle)
    points.append((x, y))

# Gambar bintang
ctx.new_path()
ctx.move_to(points[0][0], points[0][1])
for x, y in points[1:]:
    ctx.line_to(x, y)
ctx.close_path()

# Warna bintang (emas)
ctx.set_source_rgb(1.0, 0.84, 0.0)
ctx.fill_preserve()

# Outline
ctx.set_line_width(5)
ctx.set_source_rgb(0.75, 0.55, 0)
ctx.stroke()

# Highlight atas
ctx.set_source_rgba(1, 1, 1, 0.35)
ctx.set_line_width(12)
ctx.arc(cx, cy - 60, 80, math.radians(200), math.radians(330))
ctx.stroke()

surface.write_to_png("stage8_2.png")
print("stage8_2.png dibuat!")

# Gambar Permen
import cairo
import math

W, H = 600, 400
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
ctx = cairo.Context(surface)

# ===== Background =====
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

cx, cy = 300, 200   # posisi permennya
r = 70              # radius permen bulat

# ================================
#        Bagian bungkus kiri
# ================================
ctx.new_path()
ctx.move_to(cx - r, cy)
ctx.line_to(cx - r - 60, cy - 40)
ctx.line_to(cx - r - 60, cy + 40)
ctx.close_path()

ctx.set_source_rgb(1.0, 0.55, 0.65)   # pink cerah
ctx.fill_preserve()

ctx.set_line_width(4)
ctx.set_source_rgb(0.7, 0.25, 0.35)
ctx.stroke()

# ================================
#        Bagian bungkus kanan
# ================================
ctx.new_path()
ctx.move_to(cx + r, cy)
ctx.line_to(cx + r + 60, cy - 40)
ctx.line_to(cx + r + 60, cy + 40)
ctx.close_path()

ctx.set_source_rgb(1.0, 0.55, 0.65)
ctx.fill_preserve()

ctx.set_line_width(4)
ctx.set_source_rgb(0.7, 0.25, 0.35)
ctx.stroke()

# ================================
#        Permen bulat tengah
# ================================
grad = cairo.RadialGradient(cx - 20, cy - 20, 10, cx, cy, r)
grad.add_color_stop_rgb(0.0, 1.0, 0.7, 0.8)
grad.add_color_stop_rgb(1.0, 0.9, 0.4, 0.6)

ctx.set_source(grad)
ctx.arc(cx, cy, r, 0, 2 * math.pi)
ctx.fill()

# Outline permen
ctx.set_line_width(5)
ctx.set_source_rgb(0.75, 0.35, 0.45)
ctx.arc(cx, cy, r, 0, 2 * math.pi)
ctx.stroke()

# ================================
#           Highlight
# ================================
ctx.set_line_width(15)
ctx.set_source_rgba(1, 1, 1, 0.4)
ctx.arc(cx - 20, cy - 20, r - 15, math.radians(200), math.radians(280))
ctx.stroke()

surface.write_to_png("stage8_3.png")
print("stage8_3.png dibuat!")



import cairo

WIDTH, HEIGHT = 600, 300
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# Background
ctx.set_source_rgb(1, 1, 1)
ctx.paint()

# -----------------------
# Tulisan
# -----------------------
text = "WAKTU HABIS"
ctx.select_font_face("Arial", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
ctx.set_font_size(70)

# Hitung posisi supaya center
x_bearing, y_bearing, w, h, dx, dy = ctx.text_extents(text)
x = (WIDTH - w) / 2 - x_bearing
y = (HEIGHT + h) / 2 - y_bearing

# Outline hitam
ctx.set_source_rgb(0, 0, 0)
ctx.set_line_width(6)
ctx.move_to(x, y)
ctx.text_path(text)
ctx.stroke()

# Isi merah
ctx.set_source_rgb(1, 0, 0)
ctx.move_to(x, y)
ctx.show_text(text)

# Simpan
surface.write_to_png("timeout.png")
print("timeout.png dibuat!")


WIDTH, HEIGHT = 300, 300
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# background transparan
ctx.set_source_rgba(0, 0, 0, 0)
ctx.paint()

ctx.set_line_width(25)
ctx.set_line_cap(cairo.LINE_CAP_ROUND)
ctx.set_source_rgb(0, 0.7, 0)  # hijau

# centang ✔
ctx.move_to(70, 150)
ctx.line_to(130, 210)
ctx.line_to(230, 90)
ctx.stroke()

surface.write_to_png("correct.png")
print("correct.png berhasil dibuat")

# import cairo
# silang ✘

WIDTH, HEIGHT = 300, 300
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, WIDTH, HEIGHT)
ctx = cairo.Context(surface)

# background transparan
ctx.set_source_rgba(0, 0, 0, 0)
ctx.paint()

ctx.set_line_width(25)
ctx.set_line_cap(cairo.LINE_CAP_ROUND)
ctx.set_source_rgb(0.8, 0, 0)  # merah

# garis pertama
ctx.move_to(70, 70)
ctx.line_to(230, 230)
ctx.stroke()

# garis kedua
ctx.move_to(230, 70)
ctx.line_to(70, 230)
ctx.stroke()

surface.write_to_png("wrong.png")
print("wrong.png berhasil dibuat")


print("Semua gambar berhasil dibuat!")
