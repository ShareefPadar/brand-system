"""One real example per format, all built from the brand kit.
Run: /usr/bin/python3 build.py -> png/ + formats-sheet.png
"""
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import kit  # noqa: E402
from kit import (Brand, screen, card, photo, tape, ring, arrow, hl, sticky, bubble, stamp, chip, mine,  # noqa: E402
                 why, scorecard, text, signature, caption)

SC = HERE.parent / "assets" / "screens"
CARREFOUR = (SC / "carrefour-modes.png", (1360, 272))
NOON = (SC / "noon-delivery.png", (1072, 368))
NAMSHI = (SC / "namshi-delivery.png", (1310, 430))
IKEA = (SC / "ikea-delivery.png", (1032, 184))
out = HERE
made = []

# 1. Carousel cover (1080 x 1350)
b = Brand("carousel")
b.add(b.head(f'"Now" is {hl("slower")}<br>than "Rapid".')
      + screen(*CARREFOUR, 370, 8, 700, 120, 1.36, 64, 390, rot=-1) + tape(30, 372, -14) + tape(900, 372, 12)
      + ring(40, 360, 500, 215, -3) + ring(505, 360, 500, 215, 3)
      + stamp("60 min", 110, 650, -6, 100) + stamp("27 min", 580, 650, 5, 100, tone="good")
      + sticky("Which one<br>would you tap?", 560, 930, 420, rot=4, size=50) + arrow(330, 880, 230, 120, rot=180, flip=True)
      + text("Carrefour UAE · 15 Dec 2026", 80, 1150, size=28))
b.add(b.head(f'What every store<br>could show: {hl("3 things.")}')
      + card('<div style="font-size:28px;font-weight:700;color:#6B7385">Delivery</div>'
             '<div style="margin-top:18px;font-size:52px;font-weight:800">Tomorrow, 9 am – 1 pm</div>'
             '<div style="margin-top:18px;display:inline-block;background:#FFF1E8;color:#9A3412;font-size:34px;font-weight:700;'
             'padding:10px 20px;border-radius:12px">Order in the next 9h 16m</div>', 80, 380, 920, rot=-1)
      + tape(40, 362, -12) + tape(900, 366, 12) + mine("My version", 720, 330, rot=4)
      + bubble("A day. A window. A deadline. That's the whole promise.", 80, 900, 920, size=44))
made += b.render(out, "carousel")

# 2. Single post image (1080 x 1350): an opinion with one proof
b = Brand("post", footer=True)
b.add(b.head(f'Naming is UX.<br>{hl("Speed is a promise.")}', size=96)
      + screen(*CARREFOUR, 370, 8, 700, 120, 1.36, 64, 470, rot=2) + tape(860, 450, 12)
      + ring(505, 440, 500, 215, 3)
      + sticky('"Rapid" should<br>never lose to "Now".', 120, 780, 520, rot=-3, size=48)
      + bubble("If the label says fast, the number has to agree.", 80, 1040, 920, size=38))
made += b.render(out, "post")

# 3. Newsletter cover (1920 x 1080), Edition 4
b = Brand("newsletter")
b.add(b.head(f'A delivery date<br>is a promise<br>{hl("someone else")}<br>has to keep.', left=110, top=110, size=104, width=980)
      + text("Other Side of the Marketplace · Edition 4", 110, 660, size=38, color=kit.C["ink-soft"], weight=600)
      + signature(110, 920, size=36, avatar=64)
      + screen(*NOON, 0, 0, 1072, 368, 0.68, 1150, 150, rot=3) + tape(1090, 120, -16, 110) + tape(1820, 140, 16, 110)
      + screen(*NAMSHI, 10, 340, 290, 80, 1.9, 1180, 560, rot=-3) + tape(1150, 540, -14, 120)
      + ring(1140, 530, 640, 220, -2)
      + sticky("Until when?", 1440, 820, 330, rot=5, size=50))
made += b.render(out, "newsletter")

# 4. LinkedIn banner (1584 x 396). Left 560 px stays low: the profile photo covers it.
b = Brand("banner")
b.add(b.head(f'I design {hl("marketplaces")}<br>&amp; e-commerce.', left=600, top=92, size=62, width=620)
      + text("Author of The Marketplace UX Playbook · Dubai", 600, 252, size=26, color=kit.C["ink-soft"], weight=600)
      + screen(*CARREFOUR, 370, 8, 700, 120, 0.46, 1210, 56, rot=4) + tape(1500, 44, 14, 90)
      + screen(*NOON, 800, 88, 240, 68, 0.95, 1260, 210, rot=-3)
      + ring(1238, 190, 280, 105, -3))
made += b.render(out, "banner")

# 5. Video thumbnail (1280 x 720)
b = Brand("thumbnail")
b.add(photo(80, 70, 420, rot=-4) + tape(200, 50, -6, 170)
      + b.head(f'"Now" is<br>{hl("slower")} than<br>"Rapid"?', left=580, top=90, size=104, width=640)
      + stamp("60 min", 600, 470, -6, 70) + stamp("27 min", 890, 480, 5, 70, tone="good"))
made += b.render(out, "thumbnail")

# 6. Vertical video frame (1080 x 1920): a frame from a talking-head video with a taped screen + caption
b = Brand("story")
b.add(f'<img src="{kit.PORTRAIT}" style="position:absolute;left:-120px;top:0;width:1320px;height:1920px;object-fit:cover;filter:saturate(.9)">'
      + screen(*CARREFOUR, 370, 8, 700, 120, 1.25, 80, 260, rot=-2) + tape(50, 240, -12) + tape(900, 244, 12)
      + ring(60, 230, 480, 200, -3)
      + sticky("60 min?!", 700, 1160, 310, rot=6, size=52)
      + caption(f'"Now" is {hl("slower")}', 140, 1440, size=86))
made += b.render(out, "story")

# formats sheet: every example scaled to the same height, on paper
ims = [Image.open(p) for p in made]
H = 600
scaled = [im.resize((int(im.width * H / im.height), H)) for im in ims]
rows, row, x = [], [], 0
for im in scaled:
    if x + im.width > 3000 and row:
        rows.append(row); row, x = [], 0
    row.append(im); x += im.width + 40
rows.append(row)
W = max(sum(i.width + 40 for i in r) for r in rows) + 40
sheet = Image.new("RGB", (W, len(rows) * (H + 40) + 40), "#E6E3DC")
y = 40
for r in rows:
    x = 40
    for im in r:
        sheet.paste(im, (x, y)); x += im.width + 40
    y += H + 40
sheet.save(out / "formats-sheet.png")
print("examples", len(made))
