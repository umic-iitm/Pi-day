#!/usr/bin/env python3
"""IRRATIONAL RETURN — Pi Day Canvas  |  3.14.2026"""

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import font_manager
import os
from PIL import Image, ImageDraw, ImageFont
import io

# ═══════════════════════════════════════════════════════════════════════════════
# CONFIG
# ═══════════════════════════════════════════════════════════════════════════════
W, H      = 3200, 4500
DPI       = 300
FONT_DIR  = r"C:\Users\sivai\.claude\skills\canvas-design\canvas-fonts"
OUT       = r"H:\TryskillCreation\pi_day.png"

# First 600 digits of π (no decimal point)
PI_STR = (
    "31415926535897932384626433832795028841971693993751"
    "05820974944592307816406286208998628034825342117067"
    "98214808651328230664709384460955058223172535940812"
    "84811174502841027019385211055596446229489549303819"
    "64428810975665933446128475648233786783165271201909"
    "14564856692346034861045432664821339360726024914127"
    "37245870066063155881748815209209628292540917153643"
    "67892590360011330530548820466521384146951941511609"
    "43305727036575959195309218611738193261179310511854"
    "80744623799627495673518857527248912279381830119491"
    "29833673362440656643086021394946395224737190702179"
    "86094370277053921717629317675238467481846766940513"
)

# ── Colors ────────────────────────────────────────────────────────────────────
BG            = '#060810'
C_GRID        = '#0a1020'
C_GRID_M      = '#0e1830'
C_CIRCLE      = '#1a3858'
C_CIRCLE_DIM  = '#0e1e36'
C_GOLD_CORE   = '#f4d060'
C_GOLD_MID    = '#d4940a'
C_GOLD_DIM    = '#8a5808'
C_BLUE_1      = '#78beff'   # Bright — early digits, near π
C_BLUE_2      = '#4888d8'   # Mid digits
C_BLUE_3      = '#2448880'  # Far digits — will fallback below
C_BLUE_3      = '#244888'   # Far digits
C_BLUE_4      = '#102848'   # Very far (near circle edge)
C_TEXT_PRI    = '#c8c4ba'
C_TEXT_MED    = '#706860'
C_TEXT_DIM    = '#3c3830'
C_EULER       = '#b8b4aa'   # Warm light gray for equations

def hex2rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def lerp_color(c1, c2, t):
    return tuple(int(c1[j] + t * (c2[j] - c1[j])) for j in range(3))

# ═══════════════════════════════════════════════════════════════════════════════
# MATPLOTLIB — BACKGROUND GEOMETRY
# ═══════════════════════════════════════════════════════════════════════════════
fig, ax = plt.subplots(figsize=(W/DPI, H/DPI), dpi=DPI)
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)
ax.set_xlim(0, W); ax.set_ylim(0, H)
ax.set_aspect('equal'); ax.axis('off')
plt.subplots_adjust(left=0, right=1, top=1, bottom=0)

for f in os.listdir(FONT_DIR):
    if f.endswith('.ttf'):
        font_manager.fontManager.addfont(os.path.join(FONT_DIR, f))

cx, cy  = W * 0.50, H * 0.44
R_DEF   = H * 0.31    # "Definition circle" — faint, large, fills composition
R_INNER = R_DEF * 0.75

# ── Deep glow at center ────────────────────────────────────────────────────────
for s, a, c in [
    (250000, 0.025, '#102040'), (120000, 0.040, '#0e1c38'),
    ( 50000, 0.060, '#0c1830'), ( 16000, 0.090, '#081420'),
    (  4000, 0.130, '#06101c'),
]:
    ax.scatter([cx], [cy], s=s, c=c, alpha=a, zorder=0)

# Warm amber glow behind π symbol center
for s, a in [(60000, 0.04), (25000, 0.07), (8000, 0.12), (2000, 0.18)]:
    ax.scatter([cx], [cy], s=s, c='#3a1c08', alpha=a, zorder=0)

# ── Fine Cartesian grid ────────────────────────────────────────────────────────
for y in range(0, H + 1, 80):
    ax.axhline(y, color=C_GRID, lw=0.14, alpha=1.0, zorder=1)
for x in range(0, W + 1, 80):
    ax.axvline(x, color=C_GRID, lw=0.14, alpha=1.0, zorder=1)
for y in range(0, H + 1, 400):
    ax.axhline(y, color=C_GRID_M, lw=0.30, alpha=0.6, zorder=1)
for x in range(0, W + 1, 400):
    ax.axvline(x, color=C_GRID_M, lw=0.30, alpha=0.6, zorder=1)

# ── Radial lines from center (very faint) ────────────────────────────────────
T = max(W, H) * 1.5
for deg in range(0, 360, 15):
    a = np.radians(deg)
    ax.plot([cx, cx + T*np.cos(a)], [cy, cy + T*np.sin(a)],
            color='#0c1828', lw=0.22, alpha=0.6, zorder=1)

# ── Large definition circle (C = 2πr) ────────────────────────────────────────
# Main ring with glow
for r_off, lw, a in [(0, 2.0, 0.75), (6, 0.6, 0.20), (-6, 0.6, 0.20),
                      (15, 0.3, 0.08), (-15, 0.3, 0.08)]:
    ax.add_patch(mpatches.Circle((cx, cy), R_DEF + r_off, fill=False,
                                  ec=C_CIRCLE, lw=lw, alpha=a, zorder=2))

# Inner reference ring
ax.add_patch(mpatches.Circle((cx, cy), R_INNER, fill=False,
                               ec=C_CIRCLE_DIM, lw=0.6, alpha=0.40, zorder=2))

# Concentric rings (inside spiral zone)
for fr in [0.20, 0.40, 0.60, 0.80]:
    ax.add_patch(mpatches.Circle((cx, cy), R_DEF * fr, fill=False,
                                  ec='#0c1828', lw=0.3, alpha=0.5, zorder=1))

# Diameter line (horizontal through center)
ax.plot([cx - R_DEF * 1.05, cx + R_DEF * 1.05], [cy, cy],
        color=C_CIRCLE_DIM, lw=0.7, alpha=0.50, zorder=2)
# Quarter lines
for deg in [0, 45, 90, 135]:
    a = np.radians(deg)
    ax.plot([cx - R_DEF * np.cos(a) * 1.02, cx + R_DEF * np.cos(a) * 1.02],
            [cy - R_DEF * np.sin(a) * 1.02, cy + R_DEF * np.sin(a) * 1.02],
            color='#0c1828', lw=0.3, alpha=0.35, zorder=1)

# Degree tick marks on outer ring
for deg in range(0, 360, 1):
    angle = np.radians(deg)
    dx, dy = np.cos(angle), np.sin(angle)
    if deg % 30 == 0:
        ri, ro, lw_t, a_t = R_DEF * 0.93, R_DEF, 1.2, 0.80
    elif deg % 10 == 0:
        ri, ro, lw_t, a_t = R_DEF * 0.96, R_DEF, 0.7, 0.55
    elif deg % 5 == 0:
        ri, ro, lw_t, a_t = R_DEF * 0.97, R_DEF, 0.5, 0.40
    else:
        ri, ro, lw_t, a_t = R_DEF * 0.985, R_DEF, 0.3, 0.25
    ax.plot([cx + dx*ri, cx + dx*ro], [cy + dy*ri, cy + dy*ro],
            color=C_CIRCLE, lw=lw_t, alpha=a_t, zorder=3)

# ── Save matplotlib buffer ─────────────────────────────────────────────────────
buf = io.BytesIO()
plt.savefig(buf, format='png', dpi=DPI, facecolor=BG, bbox_inches=None)
plt.close(fig)
buf.seek(0)
img = Image.open(buf).copy()
buf.close()

iw, ih = img.size
print(f"Canvas: {iw} x {ih}")
sx = iw / W
sy = ih / H
icx, icy = cx * sx, cy * sy
iR = R_DEF * sx

# ═══════════════════════════════════════════════════════════════════════════════
# PIL — ALL TEXT AND DIGIT SPIRAL
# ═══════════════════════════════════════════════════════════════════════════════
draw = ImageDraw.Draw(img)

def load_font(name, px):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size=max(1, int(px)))

base = ih / 4500.0

# Font sizes (pixel-based for PIL, scaled to actual image height)
F_tiny     = load_font("GeistMono-Regular.ttf",    int(42  * base))
F_sm       = load_font("GeistMono-Regular.ttf",    int(56  * base))
F_md       = load_font("GeistMono-Regular.ttf",    int(72  * base))
F_digit_sm = load_font("GeistMono-Regular.ttf",    int(52  * base))
F_digit_xs = load_font("GeistMono-Regular.ttf",    int(38  * base))
F_euler    = load_font("IBMPlexSerif-Italic.ttf",  int(100 * base))
F_title    = load_font("GeistMono-Bold.ttf",       int(110 * base))
F_sub      = load_font("CrimsonPro-Italic.ttf",    int(78  * base))
F_foot     = load_font("WorkSans-Regular.ttf",     int(50  * base))

# Try large π symbol fonts in order of preference
PI_FONT_SZ = int(1180 * base)   # Significantly larger — dominant visual anchor
F_pi = None
for fname in ["YoungSerif-Regular.ttf", "Gloock-Regular.ttf",
              "CrimsonPro-Regular.ttf", "IBMPlexSerif-Regular.ttf"]:
    try:
        f = load_font(fname, PI_FONT_SZ)
        # Check if π glyph exists (width > 0)
        w = f.getbbox("π")
        if w[2] - w[0] > 10:
            F_pi = f
            PI_FONT_USED = fname
            break
    except Exception:
        pass

print(f"Pi font: {PI_FONT_USED if F_pi else 'NOT FOUND'}")

c_pri    = hex2rgb(C_TEXT_PRI)
c_med    = hex2rgb(C_TEXT_MED)
c_dim    = hex2rgb(C_TEXT_DIM)
c_euler  = hex2rgb(C_EULER)
c_gold_c = hex2rgb(C_GOLD_CORE)
c_gold_m = hex2rgb(C_GOLD_MID)
c_gold_d = hex2rgb(C_GOLD_DIM)
c_b1     = hex2rgb(C_BLUE_1)
c_b2     = hex2rgb(C_BLUE_2)
c_b3     = hex2rgb(C_BLUE_3)
c_b4     = hex2rgb(C_BLUE_4)

# ── Golden-angle phyllotaxis digit spiral ─────────────────────────────────────
# Each digit of π placed at angle i*φ² from center, radius ∝ √i
golden_angle  = np.pi * (3 - np.sqrt(5))   # ≈ 2.3999 rad ≈ 137.508°
spiral_scale  = int(50 * sx)                # pixels per √unit
min_r         = int(310 * sx)               # clear zone — larger π symbol

for i, digit in enumerate(PI_STR[:580]):
    angle  = i * golden_angle
    r      = spiral_scale * np.sqrt(i + 1)

    if r < min_r:
        continue
    if r > iR * 0.964:
        continue

    x = icx + r * np.cos(angle)
    y = icy + r * np.sin(angle)

    # Skip if off-canvas with margin
    if not (50 < x < iw - 50 and 50 < y < ih - 50):
        continue

    # Color: bright near center → dark blue at edge
    frac = (r - min_r) / (iR * 0.96 - min_r)
    frac = max(0.0, min(1.0, frac))

    if frac < 0.20:
        # Brightest near center — these first digits matter most
        col = lerp_color(c_b1, c_b2, frac / 0.20)
        fnt = F_digit_sm
    elif frac < 0.50:
        col = lerp_color(c_b2, c_b3, (frac - 0.20) / 0.30)
        fnt = F_digit_sm
    elif frac < 0.78:
        col = lerp_color(c_b3, c_b4, (frac - 0.50) / 0.28)
        fnt = F_digit_xs
    else:
        # Outermost digits: very dim, almost vanishing
        t = (frac - 0.78) / 0.22
        col = lerp_color(c_b4, hex2rgb('#0c1830'), t)
        fnt = F_digit_xs

    cw = draw.textlength(digit, font=fnt)
    ch = fnt.size
    draw.text((int(x - cw / 2), int(y - ch / 2)), digit, font=fnt, fill=col)

# ── Large π symbol — TRUE GAUSSIAN GLOW ──────────────────────────────────────
if F_pi is not None:
    pi_char = "π"
    bbox    = F_pi.getbbox(pi_char)
    # Visual center of glyph
    pi_x    = int(icx - (bbox[0] + bbox[2]) / 2)
    pi_y    = int(icy - (bbox[1] + bbox[3]) / 2)

    # Step 1: render π on an oversized RGBA canvas
    pad = int(180 * base)
    glow_w = int(bbox[2] - bbox[0]) + pad * 2 + 200
    glow_h = int(bbox[3] - bbox[1]) + pad * 2 + 200
    glow_canvas = Image.new('RGBA', (glow_w, glow_h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow_canvas)
    gx = pad - bbox[0]
    gy = pad - bbox[1]

    # Draw in amber-gold
    gd.text((gx, gy), pi_char, font=F_pi, fill=(*c_gold_c, 255))

    # Step 2: progressively blur and composite — wide warm glow
    from PIL import ImageFilter as IF
    glow_result = Image.new('RGBA', (glow_w, glow_h), (0, 0, 0, 0))
    # (radius, alpha_strength) — outer layers intentionally strong
    for radius, strength in [
        (90, 0.30), (70, 0.40), (50, 0.50),
        (30, 0.60), (18, 0.70), (10, 0.80),
        ( 5, 0.90), ( 2, 1.00),
    ]:
        blurred = glow_canvas.filter(IF.GaussianBlur(radius=radius))
        br, bg_c, bb, ba = blurred.split()
        ba = ba.point(lambda p: int(p * strength))
        blurred = Image.merge('RGBA', (br, bg_c, bb, ba))
        glow_result = Image.alpha_composite(glow_result, blurred)

    # Step 3: add a very wide soft amber ambient bloom behind π
    bloom_r = int(500 * base)
    bloom_canvas = Image.new('RGBA', (glow_w, glow_h), (0, 0, 0, 0))
    bc = ImageDraw.Draw(bloom_canvas)
    bx = glow_w // 2
    by = glow_h // 2
    for r_b, a_b in [(bloom_r, 30), (bloom_r//2, 18), (bloom_r//3, 12)]:
        bc.ellipse([bx-r_b, by-r_b, bx+r_b, by+r_b],
                   fill=(*hex2rgb(C_GOLD_DIM), a_b))
    bloom_blur = bloom_canvas.filter(IF.GaussianBlur(radius=120))
    glow_result = Image.alpha_composite(bloom_blur, glow_result)

    # Step 4: paste glow + bloom onto main image
    glow_x = pi_x + bbox[0] - pad
    glow_y = pi_y + bbox[1] - pad
    img_rgba = img.convert('RGBA')
    img_rgba.paste(glow_result, (glow_x, glow_y), glow_result)

    # Step 5: draw the crisp sharp π on top
    img_draw_final = ImageDraw.Draw(img_rgba)
    img_draw_final.text((pi_x, pi_y), pi_char, font=F_pi, fill=c_gold_c)

    img = img_rgba.convert('RGB')
    draw = ImageDraw.Draw(img)   # refresh draw handle

# ── Euler's identity — e^(iπ) + 1 = 0 ────────────────────────────────────────
euler_str = "e\u1d35\u1d56  +  1  =  0"   # superscript i·π attempt
# Fallback: plain text
euler_str = "e^(i\u03c0)  +  1  =  0"

euler_y = int(icy + iR * 1.10)
ew = draw.textlength(euler_str, font=F_euler)
draw.text((int(icx - ew / 2), euler_y), euler_str, font=F_euler, fill=c_euler)

# Decorative rule lines flanking the equation
flank = int(ew / 2 + int(55 * base))
rule_y_top = euler_y - int(14 * base)
rule_y_bot = euler_y + int(F_euler.size + 14 * base)
for ry in [rule_y_top, rule_y_bot]:
    draw.line([(int(icx - flank), ry), (int(icx + flank), ry)],
              fill=c_dim, width=1)

# ── Definition annotation ─────────────────────────────────────────────────────
# "C = 2πr" just outside the large circle at bottom
def_y = int(icy + iR + int(55 * base))
def_str = "C  =  2\u03c0r"
dw = draw.textlength(def_str, font=F_sm)
draw.text((int(icx - dw / 2), def_y), def_str, font=F_sm, fill=c_dim)

# Diameter label along the horizontal diameter line
draw.text((int(icx + int(18 * sx)), int(icy + int(10 * base))),
          "d", font=F_tiny, fill=c_dim)
draw.text((int(icx - int(40 * sx)), int(icy + int(10 * base))),
          "d", font=F_tiny, fill=c_dim)

# ── Date: "3 · 14 · 2026" above the large circle ─────────────────────────────
date_str = "3  \u00b7  14  \u00b7  2026"
date_y   = int(icy - iR - int(108 * base))
ddate_w  = draw.textlength(date_str, font=F_sm)
draw.text((int(icx - ddate_w / 2), date_y), date_str, font=F_sm, fill=c_med)

# Small "π Day" label above
pd_str = "PI  DAY"
pdw = draw.textlength(pd_str, font=F_tiny)
draw.text((int(icx - pdw / 2), date_y - int(52 * base)),
          pd_str, font=F_tiny, fill=c_dim)

# ── π = 3.14159… text strip (just inside circle, top arc) ────────────────────
pi_digits_strip = "3.14159265358979323846264338327950288..."
strip_w = draw.textlength(pi_digits_strip, font=F_tiny)
draw.text((int(icx - strip_w / 2), int(icy - iR * 0.88)),
          pi_digits_strip, font=F_tiny, fill=c_dim)

# ── Degree labels at cardinal points of definition circle ────────────────────
for deg, label in [(0, "0°"), (90, "90°"), (180, "180°"), (270, "270°")]:
    a   = np.radians(deg)
    lx  = int(icx + (iR + int(52 * base)) * np.cos(a))
    ly  = int(icy + (iR + int(52 * base)) * np.sin(a))
    lw  = int(draw.textlength(label, font=F_tiny))
    lh  = F_tiny.size
    draw.text((lx - lw // 2, ly - lh // 2), label, font=F_tiny, fill=c_dim)

# ── Header ────────────────────────────────────────────────────────────────────
margin   = int(iw * 0.075)
top_y    = int(ih * 0.036)
border_y = int(ih * 0.052)

draw.line([(margin, border_y), (iw - margin, border_y)], fill=c_dim, width=1)
draw.text((margin, top_y), "IRRATIONAL RETURN  \u00b7  3.14.2026",
          font=F_sm, fill=c_dim)
ref = "\u03c0  =  3.14159..."
rw  = int(draw.textlength(ref, font=F_sm))
draw.text((iw - margin - rw, top_y), ref, font=F_sm, fill=c_dim)

# ── TITLE ─────────────────────────────────────────────────────────────────────
def spaced_text(draw, pos, text, fnt, fill, gap=0):
    x, y = pos
    for ch in text:
        w = draw.textlength(ch, font=fnt)
        draw.text((int(x), int(y)), ch, font=fnt, fill=fill)
        x += w + gap
    return x

def spaced_width(draw, text, fnt, gap=0):
    return sum(draw.textlength(c, font=fnt) for c in text) + gap * (len(text) - 1)

title  = "IRRATIONAL"
gap_t  = int(14 * base)
tw     = spaced_width(draw, title, F_title, gap_t)
ty     = int(ih * 0.857)
spaced_text(draw, ((iw - tw) // 2, ty), title, F_title, c_pri, gap_t)

sub    = "a meditation on the infinite"
sw     = draw.textlength(sub, font=F_sub)
sy_pos = ty + int(F_title.size * 1.08) + int(12 * base)
draw.text((int((iw - sw) // 2), int(sy_pos)), sub, font=F_sub, fill=c_med)

# ── Bottom ────────────────────────────────────────────────────────────────────
bot_y  = int(ih * 0.930)
draw.line([(margin, bot_y), (iw - margin, bot_y)], fill=c_dim, width=1)
draw.text((margin, bot_y + int(12 * base)), "IR-3141", font=F_foot, fill=c_dim)
fn  = "fig. \u03c0  \u2014  digits without end"
fnw = int(draw.textlength(fn, font=F_foot))
draw.text((iw - margin - fnw, bot_y + int(12 * base)), fn, font=F_foot, fill=c_dim)

# ── Vignette ──────────────────────────────────────────────────────────────────
from PIL import ImageFilter
vignette = Image.new('RGBA', (iw, ih), (0, 0, 0, 0))
vd       = ImageDraw.Draw(vignette)
cx_v, cy_v = iw // 2, ih // 2
max_r = int(np.sqrt(cx_v**2 + cy_v**2))

for i in range(65, 0, -1):
    frac  = i / 65
    r     = int(max_r * frac)
    alpha = int(255 * (frac ** 2.5) * 0.52)
    vd.ellipse([cx_v-r, cy_v-r, cx_v+r, cy_v+r], fill=(6, 8, 14, alpha))

img = img.convert('RGBA')
img = Image.alpha_composite(img, vignette)
img = img.convert('RGB')

# ═══════════════════════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════════════════════
img.save(OUT, dpi=(300, 300))
print(f"Saved: {OUT}")
print(f"Final: {img.size[0]} x {img.size[1]} px")
