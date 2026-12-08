import cairo
import math

# ---------- 1. KANVAS ----------
# ARGB32 = punya kanal alpha, jadi latarnya transparan (cocok untuk aset game)
LEBAR, TINGGI, SKALA = 120, 140, 4
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, LEBAR * SKALA, TINGGI * SKALA)
ctx = cairo.Context(surface)
ctx.scale(SKALA, SKALA)  # gambar 120x140 diperbesar jadi 480x560 piksel

# ---------- 2. WARNA (RGB, rentang 0 - 1) ----------
GARIS = (0.09, 0.09, 0.11)    # warna outline
PUTIH = (1.0, 1.0, 1.0)
KULIT = (0.82, 0.62, 0.45)
RAMBUT = (0.12, 0.11, 0.14)
BAJU = (0.23, 0.46, 0.46)     # kemeja ijo
CELANA = (0.20, 0.21, 0.27)
MERAH = (0.86, 0.14, 0.20)
SEPATU = (1.0, 1.0, 1.0)


# ---------- 3. FUNGSI BANTU ----------
def isi(warna, alpha=1.0):
    """Warnai bentuk saja (alpha < 1 = transparan)."""
    ctx.set_source_rgba(*warna, alpha)
    ctx.fill()


def warnai(warna, tebal=2.4):
    """Warnai bentuk lalu beri garis tepi (outline)."""
    ctx.set_source_rgb(*warna)
    ctx.fill_preserve()
    ctx.set_source_rgb(*GARIS)
    ctx.set_line_width(tebal)
    ctx.stroke()


def elips(cx, cy, rx, ry):
    """Elips = lingkaran yang di-scale (translate + scale + arc)."""
    ctx.new_path()
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()


def poligon(titik):
    """Bentuk bersudut dari daftar titik (move_to + line_to)."""
    ctx.new_path()
    ctx.move_to(*titik[0])
    for p in titik[1:]:
        ctx.line_to(*p)
    ctx.close_path()


# ---------- 4. BADAN ----------
# kaki + sepatu
for x in (48, 62):
    ctx.rectangle(x, 104, 10, 40)
    warnai(CELANA)
for cx in (53, 67):
    elips(cx, 136, 8.5, 4.5)
    warnai(SEPATU)

# badan (kemeja)
ctx.rectangle(44, 78, 32, 28)
warnai(BAJU)
ctx.set_source_rgb(1, 1, 1)    
ctx.set_line_width(2)          
ctx.move_to(60, 78)           
ctx.line_to(60, 106)          
ctx.stroke()     

# lengan: persegi yang DIPUTAR dari bahu, ujungnya tangan
for x, sudut in ((44, 0.3), (76, -0.3)):
    ctx.save()
    ctx.translate(x, 86)   # pindah titik acuan ke bahu
    ctx.rotate(sudut)      # putar lengan sedikit ke samping
    ctx.rectangle(-4.5, -3, 9, 19)
    warnai(BAJU)
    elips(0, 18, 4.8, 4.8)
    warnai(KULIT)
    ctx.restore()


# telinga + wajah
for cx in (24, 96):
    elips(cx, 58, 5, 6.5)
    warnai(KULIT, 2)
elips(60, 50, 35, 30)
warnai(KULIT)

# poni: bentuk bergerigi yang di-CLIP supaya hanya tampil di dalam wajah
ctx.save()
elips(60, 50, 35, 30)
ctx.clip()
poligon([(10, 5), (110, 5), (110, 64), (88, 64), (84, 47), (78, 41),
         (72, 47), (66, 40), (60, 47), (54, 40), (48, 47), (42, 41),
         (36, 47), (32, 64), (10, 64)])
isi(RAMBUT)
ctx.restore()

# ---------- 5. WAJAH ----------
for cx in (47, 73):
    elips(cx, 60, 8.5, 9)          # mata putih
    warnai(PUTIH, 2)
    elips(cx, 60.8, 4.8, 5.4)      # pupil
    isi(GARIS)
    elips(cx - 1.7, 58.2, 1.8, 1.8)  # kilau mata
    isi(PUTIH)

ctx.new_path()                     # mulut = busur lingkaran
ctx.arc(60, 71, 3, 0.15 * math.pi, 0.85 * math.pi)
ctx.set_source_rgb(*GARIS)
ctx.set_line_width(1.5)
ctx.set_line_cap(cairo.LINE_CAP_ROUND)
ctx.stroke()

# ---------- 6. SIMPAN ----------
surface.write_to_png("hema_ijo.png")
print("Selesai: hema_ijo.png")