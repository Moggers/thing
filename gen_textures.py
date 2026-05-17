#!/usr/bin/env python3
"""One-shot generator for water.png and disp.png. Re-run if you want to
reset the starter textures back to the procedural defaults."""
import math, struct, zlib, os

TEX = 16
OUT_DIR = os.path.dirname(os.path.abspath(__file__))

def write_png(path, w, h, rgba):
    def chunk(typ, data):
        crc = zlib.crc32(typ + data) & 0xffffffff
        return struct.pack(">I", len(data)) + typ + data + struct.pack(">I", crc)
    sig = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0)
    raw = b"".join(b"\x00" + bytes(rgba[y*w*4:(y+1)*w*4]) for y in range(h))
    idat = zlib.compress(raw, 9)
    with open(path, "wb") as f:
        f.write(sig + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b""))

def clamp_u8(v):
    return max(0, min(255, int(v)))

def water():
    px = []
    for y in range(TEX):
        for x in range(TEX):
            t = y / (TEX - 1)
            r = 30 + (1 - t) * 40
            g = 90 + (1 - t) * 80
            b = 170 + (1 - t) * 60
            if (x, y) in ((3, 4), (11, 9), (7, 12)):
                r, g, b = 220, 240, 255
            if x == 8:
                r += 25; g += 25; b += 15
            px += [clamp_u8(r), clamp_u8(g), clamp_u8(b), 255]
    return px

def disp():
    px = []
    for y in range(TEX):
        for x in range(TEX):
            u = (x / TEX) * 2 * math.pi
            v = (y / TEX) * 2 * math.pi
            dx = 0.5 + 0.5 * math.sin(u + 0.7 * math.cos(v * 2))
            dy = 0.5 + 0.5 * math.sin(v * 2 + 0.9 * math.cos(u))
            # Red = X displacement, Green = Y displacement, Blue unused.
            px += [round(dx * 255), round(dy * 255), 0, 255]
    return px

write_png(os.path.join(OUT_DIR, "water.png"), TEX, TEX, water())
write_png(os.path.join(OUT_DIR, "disp.png"),  TEX, TEX, disp())
print("wrote water.png and disp.png")
