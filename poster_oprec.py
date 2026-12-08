import os
import math
import cairo

width, height = 600, 1100
surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
ctx = cairo.Context(surface)

# Area papan banner kotak lurus (x, y, lebar, tinggi)
bx, by, bw, bh = 130, 100, 340, 880

# 1. Latar belakang luar
ctx.set_source_rgb(0.88, 0.89, 0.90)
ctx.paint()

def tiang_x(x, y, w, h):
    ctx.set_source_rgb(0.22, 0.23, 0.25)
    ctx.set_line_width(8)

    # Kaki penyangga di bagian bawah
    ctx.set_line_cap(cairo.LINE_CAP_SQUARE)
    ctx.move_to(x + w / 2, y + h / 2)
    ctx.line_to(x + w + 55, y + h + 65)
    ctx.stroke()

    # Garis diagonal X kiri-atas ke kanan-bawah
    ctx.move_to(x - 25, y - 35)
    ctx.line_to(x + w + 25, y + h + 35)

    # Garis diagonal X kanan-atas ke kiri-bawah
    ctx.move_to(x + w + 25, y - 35)
    ctx.line_to(x - 25, y + h + 35)
    ctx.stroke()


def papan_banner(x, y, w, h):
    # Kotak utama banner dengan gradasi kuning ke oranye
    grad = cairo.LinearGradient(x, y, x, y + h)
    grad.add_color_stop_rgb(0.0, 1.0, 0.86, 0.42)
    grad.add_color_stop_rgb(1.0, 0.95, 0.56, 0.14)

    ctx.set_source(grad)
    ctx.rectangle(x, y, w, h)
    ctx.fill_preserve()

    # Garis tepi kotak
    ctx.set_source_rgb(0.85, 0.48, 0.1)
    ctx.set_line_width(3)
    ctx.stroke()


def pasang_foto_pas(nama_file, x, y, w, h):
    folder_lokal = os.path.dirname(os.path.abspath(__file__))
    path_foto = os.path.join(folder_lokal, nama_file)

    img = cairo.ImageSurface.create_from_png(path_foto)
    lebar_asli = img.get_width()
    tinggi_asli = img.get_height()

    # Skala seragam agar menutupi lebar & tinggi banner tanpa melar
    skala = max(w / lebar_asli, h / tinggi_asli)
    lebar_baru = lebar_asli * skala
    tinggi_baru = tinggi_asli * skala

    # Pusatkan posisi foto di dalam banner
    geser_x = x + (w - lebar_baru) / 2
    geser_y = y + (h - tinggi_baru) / 2

    ctx.save()
    ctx.rectangle(x, y, w, h)
    ctx.clip()

    ctx.translate(geser_x, geser_y)
    ctx.scale(skala, skala)
    ctx.set_source_surface(img, 0, 0)
    ctx.paint()
    ctx.restore()


def lubang_sudut(x, y, w, h):
    jarak = 14
    titik = [
        (x + jarak, y + jarak),
        (x + w - jarak, y + jarak),
        (x + jarak, y + h - jarak),
        (x + w - jarak, y + h - jarak),
    ]
    for sx, sy in titik:
        ctx.set_source_rgb(0.45, 0.45, 0.45)
        ctx.arc(sx, sy, 7, 0, 2 * math.pi)
        ctx.fill()


# Urutan gambar dari belakang ke depan
tiang_x(bx, by, bw, bh)
papan_banner(bx, by, bw, bh)

# Foto ngepas ke ukuran papan banner (bx, by, bw, bh)
pasang_foto_pas("poster oprec.png", bx, by, bw, bh)

lubang_sudut(bx, by, bw, bh)

surface.write_to_png("poster_oprec_hasil.png")