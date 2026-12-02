"""Render send-x-hammsyyh video frames: 1080x1920, 30 fps, 10.0 s (300 frames).
Code-rendered in PIL; no filmed footage. First frame carries the full hook.
Beats are cut to the voiceover lines: l1 0-3.65s, l2 3.65-6.82s, l3 6.82-10s.
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1080, 1920, 30, 10.0
N = int(FPS * DUR)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "frames")
os.makedirs(OUT, exist_ok=True)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size)


CYAN = (77, 227, 255)
GREEN = (74, 222, 128)
WHITE = (255, 255, 255)
MUTED = (178, 190, 220)
PILL_BG = (30, 42, 85)
CARD_BG = (22, 32, 66)
CARD_EDGE = (64, 84, 150)

# --- static background: vertical gradient + soft glow sprite -----------------
top = np.array([11, 16, 38], dtype=np.float32)
bot = np.array([26, 34, 78], dtype=np.float32)
grad = np.zeros((H, W, 3), dtype=np.uint8)
for y in range(H):
    a = y / (H - 1)
    grad[y, :, :] = (top * (1 - a) + bot * a).astype(np.uint8)
BG = Image.fromarray(grad, "RGB").convert("RGBA")

glow = Image.new("L", (700, 700), 0)
gd = ImageDraw.Draw(glow)
for r in range(350, 0, -2):
    a = int(46 * (1 - r / 350) ** 2)
    gd.ellipse([350 - r, 350 - r, 350 + r, 350 + r], fill=a)
GLOW = Image.new("RGBA", (700, 700), (64, 140, 255, 255))
GLOW.putalpha(glow)

random.seed(7)
DOTS = [(random.uniform(40, W - 40), random.uniform(120, H - 120),
         random.uniform(2, 5), random.uniform(0, 6.28)) for _ in range(46)]


def text_center(d, cx, y, s, f, fill, spacing=0):
    w = d.textlength(s, font=f)
    d.text((cx - w / 2, y), s, font=f, fill=fill)
    return w


def pill(d, cx, y, s, f, fg=WHITE, bg=PILL_BG, pad_x=30, pad_h=64):
    w = d.textlength(s, font=f) + pad_x * 2
    x0, x1 = cx - w / 2, cx + w / 2
    d.rounded_rectangle([x0, y, x1, y + pad_h], radius=pad_h // 2, fill=bg + (255,))
    d.text((cx - d.textlength(s, font=f) / 2, y + pad_h / 2 - f.size / 2 - 4),
           s, font=f, fill=fg + (255,))
    return w


def card(d, y, label, desc, accent, slide):
    x0, x1 = 90 + slide, W - 90 + slide
    d.rounded_rectangle([x0, y, x1, y + 210], radius=36,
                        fill=CARD_BG + (255,), outline=CARD_EDGE + (255,), width=3)
    d.ellipse([x0 + 44, y + 78, x0 + 76, y + 110], fill=accent + (255,))
    d.text((x0 + 110, y + 34), label, font=font(52), fill=WHITE + (255,))
    d.text((x0 + 110, y + 108), desc, font=font(38, bold=False), fill=MUTED + (255,))
    tag = "EARLY"
    tf = font(34)
    tw = d.textlength(tag, font=tf) + 36
    tx = x1 - tw - 36
    d.rounded_rectangle([tx, y + 40, tx + tw, y + 40 + 58], radius=29,
                        fill=(20, 90, 52, 255))
    d.text((tx + 18, y + 40 + 8), tag, font=tf, fill=GREEN + (255,))


def frame(i):
    t = i / FPS
    img = BG.copy()
    # drifting glow
    gx = 540 + int(180 * math.sin(t * 0.55)) - 350
    gy = 480 + int(260 * math.sin(t * 0.31 + 1.2)) - 350
    img.alpha_composite(GLOW, (gx, gy))
    d = ImageDraw.Draw(img)
    # twinkling dots
    for (x, y, r, ph) in DOTS:
        a = int(60 + 50 * math.sin(t * 1.4 + ph))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(140, 180, 255, max(0, a)))
    # persistent top chip
    pill(d, W // 2, 96, "@hammsyyh_", font(44), fg=CYAN, bg=(16, 24, 54))

    if t < 3.65:  # BEAT 1 — hook, complete on frame 0
        pulse = 1.0 + 0.012 * math.sin(t * 2.4)
        text_center(d, W // 2, 560, "FOLLOW", font(int(190 * pulse)), WHITE)
        text_center(d, W // 2, 800, "@hammsyyh_", font(int(128 * pulse)), CYAN)
        text_center(d, W // 2, 1010, "AI agents, Web3 & crypto insights,",
                    font(46, bold=False), MUTED)
        text_center(d, W // 2, 1078, "straight from the source.",
                    font(46, bold=False), MUTED)
        labels = ["AI AGENTS", "WEB3", "CRYPTO"]
        widths = [d.textlength(s, font=font(42)) + 56 for s in labels]
        gap, total = 28, sum(widths) + 28 * 2
        x = W // 2 - total // 2
        for s, w in zip(labels, widths):
            d.rounded_rectangle([x, 1260, x + w, 1260 + 76], radius=38,
                                fill=PILL_BG + (255,))
            d.text((x + 28, 1260 + 14), s, font=font(42), fill=WHITE + (255,))
            x += w + gap
        text_center(d, W // 2, 1460, "One account. The whole space.",
                    font(48), WHITE)
    elif t < 6.82:  # BEAT 2 — the moves, early
        text_center(d, W // 2, 300, "He flags the moves", font(84), WHITE)
        text_center(d, W // 2, 400, "early.", font(84), CYAN)
        lt = t - 3.65
        cards = [("AI AGENTS", "New agent drops, explained", CYAN),
                 ("WEB3", "On-chain moves worth knowing", (167, 139, 250)),
                 ("CRYPTO", "Market signal, not noise", GREEN)]
        for k, (label, desc, acc) in enumerate(cards):
            appear = k * 0.55
            p = min(1.0, max(0.0, (lt - appear) / 0.35))
            ease = 1 - (1 - p) ** 3
            slide = int((1 - ease) * 700)
            card(d, 560 + k * 260, label, desc, acc, slide)
        text_center(d, W // 2, 1400, "before they flood your timeline.",
                    font(48, bold=False), MUTED)
    else:  # BEAT 3 — end card
        text_center(d, W // 2, 560, "One follow.", font(150), WHITE)
        text_center(d, W // 2, 760, "and you're caught up", font(64, bold=False), MUTED)
        text_center(d, W // 2, 850, "every single day.", font(64, bold=False), MUTED)
        pill(d, W // 2, 1080, "Follow @hammsyyh_", font(58), fg=CYAN,
             bg=(16, 24, 54), pad_h=96)
        text_center(d, W // 2, 1300, "AI  ·  WEB3  ·  CRYPTO", font(46), MUTED)
        text_center(d, W // 2, 1560, "AI agents, Web3 & crypto insights.",
                    font(40, bold=False), (140, 152, 190))

    # progress bar
    p = t / DUR
    d.rectangle([0, H - 14, W * p, H], fill=CYAN + (255,))
    return img.convert("RGB")


for i in range(N):
    out = os.path.join(OUT, f"f{i:04d}.png")
    if os.path.exists(out):
        continue
    frame(i).save(out)
print(f"rendered {N} frames to {OUT}")
