"""The visual brand guide: BRAND.md shown in the style itself (1080 x 1350 pages + PDF).
Run: /usr/bin/python3 build.py
"""
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
import kit  # noqa: E402
from kit import (Brand, screen, card, tape, ring, arrow, hl, sticky, bubble, stamp, chip, mine, why,  # noqa: E402
                 scorecard, text, caption)

SC = HERE.parent / "assets" / "screens"
CARREFOUR = (SC / "carrefour-modes.png", (1360, 272))
NOON = (SC / "noon-delivery.png", (1072, 368))
NAMSHI = (SC / "namshi-delivery.png", (1310, 430))
C = kit.C
b = Brand("carousel", series="Teardown canvas · brand system")


def label(t, left, top):
    return text(t, left, top, size=26, color=C["muted"], weight=600)


# 1. Cover
b.add(b.head(f'Teardown<br>{hl("canvas.")}', size=130)
      + text("Shareef Padar's brand system for every carousel, post, cover, banner and video.", 80, 380, w=860, size=40,
             color=C["ink-soft"], weight=600)
      + screen(*CARREFOUR, 370, 8, 700, 120, 1.2, 90, 620, rot=-2) + tape(60, 600, -12) + tape(860, 606, 12)
      + ring(560, 590, 440, 190, 3)
      + sticky("Real screens,<br>marked up.", 120, 900, 400, rot=-3, size=50)
      + arrow(520, 820, 200, 110, rot=-10))

# 2. The idea
def principle(n, title, body, top):
    return (card(f'<div style="display:flex;gap:28px;align-items:flex-start"><div style="font:850 64px var(--display);color:{C["marker"]};'
                 f'line-height:1">{n}</div><div><div style="font:850 46px/1.08 var(--display);letter-spacing:-.02em">{title}</div>'
                 f'<div style="margin-top:12px;font-size:32px;line-height:1.3;color:{C["ink-soft"]}">{body}</div></div></div>',
                 80, top, 920, rot=(-0.8 if n % 2 else 0.8), pad=38))
b.add(b.head(f'Real screens,<br>{hl("marked up.")}')
      + principle(1, "Show the real thing.", "Real screenshots carry the story. Words sit around them.", 340)
      + principle(2, "Mark what matters.", "One problem in red. One or two key words in lime.", 620)
      + principle(3, "Be fair.", "Compare and credit. Every brand gets a fair line.", 880)
      + tape(40, 322, -12, 120) + tape(900, 862, 12, 120))

# 3. Colour
def sw(name, hexv, job, left, top, dark=False):
    fg = "#fff" if dark else C["ink"]
    return (f'<div class="card" style="left:{left}px;top:{top}px;width:445px;padding:0;overflow:hidden">'
            f'<div style="height:96px;background:{hexv};border-bottom:2px solid #EEEAE2"></div>'
            f'<div style="padding:18px 24px 22px"><div style="font-size:30px;font-weight:800">{name} <span style="color:{C["muted"]};'
            f'font-weight:600">{hexv}</span></div><div style="margin-top:6px;font-size:24px;color:{C["ink-soft"]};line-height:1.3">{job}</div></div></div>')
cols = [("Paper", C["paper"], "The canvas, with a dot grid"), ("Ink", C["ink"], "Headlines, the why card"),
        ("Marker", C["marker"], "A problem. Nothing else"), ("Lime", C["lime"], "Key words, highlighter"),
        ("Cobalt", C["cobalt"], "Shareef's own fix"), ("Good", C["good"], "What works: ticks, green stamp"),
        ("Sticky", C["sticky"], "Shareef's notes"), ("Fair", C["sticky-fair"], "Credit to a brand")]
body = "".join(sw(n, h, j, 80 + (i % 2) * 475, 240 + (i // 2) * 235) for i, (n, h, j) in enumerate(cols))
b.add(b.head(f'Each colour, {hl("one job.")}', size=80) + body)

# 4. Type
b.add(b.head(f'One font. {hl("Heavy.")}')
      + card(f'<div style="font:850 86px/1.02 var(--display);letter-spacing:-.03em">Headline</div>'
             f'<div style="margin-top:10px;font-size:26px;color:{C["muted"]}">SF Pro Display 850 · 86 px · −0.03em · sentence case</div>'
             f'<div style="margin-top:34px;font:600 40px/1.22 var(--text)">Bubble and caption text</div>'
             f'<div style="margin-top:8px;font-size:26px;color:{C["muted"]}">SF Pro Text 600 · 38–44 px</div>'
             f'<div style="margin-top:34px;font:500 30px/1.35 var(--text)">Body text, small and plain.</div>'
             f'<div style="margin-top:8px;font-size:26px;color:{C["muted"]}">SF Pro Text 500 · 30 px · small print 22–26 px</div>',
             80, 310, 920, rot=-0.6)
      + sticky("Handwriting only<br>on sticky notes.", 560, 940, 430, rot=4, size=46)
      + text("Fallbacks: Inter (display and text), Caveat (handwriting).<br>Digits for numbers: 60 min, AED 41.", 80, 960, w=460, size=26))

# 5. Marks
b.add(b.head(f'The marks.')
      + label("Marker ring: the one problem", 80, 290)
      + screen(*NAMSHI, 10, 340, 290, 80, 1.7, 90, 340, rot=-2) + ring(60, 315, 560, 190, -2)
      + label("Arrow: note → target", 660, 290) + arrow(680, 360, 300, 140, rot=-5)
      + label("Highlighter: 1–3 key words", 80, 560)
      + f'<div class="head" style="left:80px;top:610px;font-size:72px">Until {hl("when?")}</div>'
      + label("Stamps: a number that matters", 80, 760)
      + stamp("60 min", 90, 810, -6, 84) + stamp("27 min", 470, 820, 5, 84, tone="good")
      + label("Tape holds every screenshot", 80, 1000) + tape(90, 1050, -8, 170) + tape(300, 1050, 10, 140)
      + label("Shareef's fix", 640, 1000) + mine("My version", 650, 1050, rot=-3))

# 6. Voices
b.add(b.head(f'Who is <em style="font-style:normal">{hl("talking?")}</em>')
      + sticky("Yellow: my<br>thought.", 80, 300, 300, rot=-3, size=44)
      + sticky("Blue: to be fair,<br>credit a brand.", 400, 300, 320, rot=2, kind="fair", size=40)
      + sticky("Lime: my<br>version.", 750, 300, 260, rot=4, kind="mine", size=44)
      + bubble("The bubble is me speaking: the takeaway and the closing question.", 80, 600, 920, size=38)
      + chip("Good", "good", 80, 830) + chip("Not great", "meh", 330, 830) + chip("Broken", "bad", 680, 830)
      + why("A wait with no end feels longer.", "One why card per piece, at the pain moment. A real principle.", 80, 960))

# 7. Story
steps = [("Hook", "The most surprising moment, first."), ("It's everywhere", "Not just this one app."),
         ("The pain", "A feeling, plus the why card."), ("Kept fair", "Credit where it's earned."),
         ("The payoff", "The one that gets it right."), ("My fix", "Cobalt 'My version'."),
         ("Scorecard + question", "Easy to answer in 2 words.")]
rows = "".join(f'<div style="display:flex;gap:24px;align-items:baseline;padding:16px 0;border-top:2px solid #EEEAE2">'
               f'<b style="font:850 40px var(--display);color:{C["marker"] if i == 0 else C["ink"]};width:44px">{i+1}</b>'
               f'<span style="font:850 38px var(--display);letter-spacing:-.02em;width:330px">{t}</span>'
               f'<span style="font-size:30px;color:{C["ink-soft"]}">{d}</span></div>' for i, (t, d) in enumerate(steps))
b.add(b.head(f'Hook first.<br>{hl("Then a story.")}')
      + card(rows, 80, 330, 920, rot=-0.5, pad=34) + tape(40, 312, -12, 120) + tape(900, 316, 12, 120))

# 8. Formats (proportional boxes)
def fmt(name, w, h, left, top, scale):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w*scale:.0f}px;height:{h*scale:.0f}px;background:#fff;'
            f'border-radius:10px;box-shadow:0 10px 24px rgba(0,0,0,.12);display:grid;place-items:center;text-align:center;'
            f'font-size:24px;font-weight:700;line-height:1.25">{name}<br><span style="color:{C["muted"]};font-weight:500">{w} × {h}</span></div>')
s = 0.22
b.add(b.head(f'Six formats,<br>{hl("one look.")}')
      + fmt("Carousel", 1080, 1350, 80, 330, s) + fmt("Post", 1080, 1350, 340, 330, s)
      + fmt("Vertical video", 1080, 1920, 600, 330, s)
      + fmt("Newsletter cover", 1920, 1080, 80, 700, s) + fmt("Thumbnail", 1280, 720, 560, 760, s)
      + fmt("Profile banner", 1584, 396, 80, 1000, s * 1.25)
      + sticky("Same paper, same<br>marks, same font.", 640, 960, 360, rot=4, size=38))

# 9. Never
nev = ["ALL CAPS labels or eyebrows", "Type-only slides with no real screen", "Brutalist shadows, starbursts, pixel fonts",
       "Gradients, glass, neon, emojis", "Stock photos or AI-made people or UI", "Mocking a brand, or claims the screen can't show"]
rows = "".join(f'<div style="display:flex;gap:20px;align-items:center;padding:18px 0;border-top:2px solid #EEEAE2;font-size:34px;font-weight:700">'
               f'<span style="color:{C["marker"]};font:850 40px var(--display)">✕</span>{t}</div>' for t in nev)
b.add(b.head(f'Never.')
      + card(rows, 80, 260, 920, rot=0.5, pad=34) + tape(880, 242, 12, 130)
      + bubble("If it isn't covered here, copy the nearest example. Don't invent a new style.", 80, 980, 920, size=38))

b.render(HERE, "guide")
print("guide pages", len(b.pages))
