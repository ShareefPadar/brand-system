"""Teardown canvas: Shareef Padar's brand kit.

One place for every component and format. Values come from tokens.json.
Usage:
    from kit import Brand, ring, arrow, sticky, ...
    b = Brand("carousel")                       # or post, newsletter, banner, thumbnail, story
    b.add(b.head("Text with " + hl("highlight")) + ring(...) + ...)
    b.render(out_dir, name="carousel")          # PNGs, contact sheet, PDF
"""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).parent
T = json.loads((ROOT / "tokens.json").read_text())
C = {k: v["value"] for k, v in T["color"].items()}
F = {k: v["value"] for k, v in T["font"].items()}
FORMATS = T["format"]
FACE = (ROOT / "assets" / "face.jpg").as_uri()
PORTRAIT = (ROOT / "assets" / "portrait.jpg").as_uri()
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
FFMPEG = "/opt/homebrew/opt/ffmpeg-full/bin/ffmpeg"

# ── components ───────────────────────────────────────────────────

def screen(src, size, x, y, w, h, scale, left, top, rot=0):
    """A crop of a real screenshot. src: Path; size: (W, H) of the file; x,y,w,h: crop in file px."""
    W, H = size
    return (f'<div class="screen" style="left:{left}px;top:{top}px;width:{w*scale:.0f}px;height:{h*scale:.0f}px;'
            f'transform:rotate({rot}deg);background-image:url({Path(src).as_uri()});'
            f'background-size:{W*scale:.0f}px {H*scale:.0f}px;background-position:-{x*scale:.0f}px -{y*scale:.0f}px"></div>')


def card(html, left, top, w, rot=0, pad=44):
    """A white card for mock-ups and tables."""
    return (f'<div class="card" style="left:{left}px;top:{top}px;width:{w}px;padding:{pad}px;'
            f'transform:rotate({rot}deg)">{html}</div>')


def photo(left, top, w, rot=-3, src=None):
    """Shareef's portrait as a taped print (thumbnails, covers). Not on carousels: those use the bubble."""
    src = src or PORTRAIT
    return (f'<div class="photo" style="left:{left}px;top:{top}px;width:{w}px;transform:rotate({rot}deg)">'
            f'<img src="{src}"></div>')


def tape(left, top, rot=-8, w=150):
    return f'<div class="tape" style="left:{left}px;top:{top}px;width:{w}px;transform:rotate({rot}deg)"></div>'


def ring(left, top, w, h, rot=-3):
    """Red marker ring: 'look here, this is the problem'."""
    return (f'<svg class="ring" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;'
            f'transform:rotate({rot}deg)" viewBox="0 0 100 100" preserveAspectRatio="none">'
            '<path d="M8,52 C6,22 40,6 62,8 C88,10 97,34 94,56 C91,82 60,95 36,92 C14,89 4,70 9,46 C12,32 22,22 34,16"/>'
            '<path d="M10,48 C9,24 38,9 60,10 C86,13 95,36 92,57 C89,80 58,93 37,90" style="opacity:.55"/></svg>')


def arrow(left, top, w, h, rot=0, flip=False, color=None):
    """Hand-drawn arrow from a note to its target."""
    sx = -1 if flip else 1
    col = f"stroke:{color};" if color else ""
    return (f'<svg class="arrow" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;'
            f'transform:rotate({rot}deg) scaleX({sx})" viewBox="0 0 100 60" preserveAspectRatio="none">'
            f'<path style="{col}" d="M4,52 C28,54 60,42 88,12"/><path style="{col}" d="M68,10 L90,10 L87,32"/></svg>')


def hl(text):
    """Lime highlighter behind key words. One or two phrases per piece, never a whole line."""
    return f'<span class="hl">{text}</span>'


def sticky(text, left, top, w, rot=-2, kind="note", size=44):
    """kind: note (yellow, his thought) · fair (blue, credit to a brand) · mine (lime, his version)."""
    bg = {"note": C["sticky"], "fair": C["sticky-fair"], "mine": C["lime"]}[kind]
    return (f'<div class="sticky" style="left:{left}px;top:{top}px;width:{w}px;'
            f'transform:rotate({rot}deg);background:{bg};font-size:{size}px">{text}</div>')


def bubble(text, left, top, w, size=40):
    """Shareef speaking: his face + a comment bubble. For the takeaway and the closing question."""
    return (f'<div class="bubble" style="left:{left}px;top:{top}px;width:{w}px;font-size:{size}px">'
            f'<img src="{FACE}"><div>{text}</div></div>')


def stamp(text, left, top, rot=-6, size=96, tone="bad"):
    """A number that matters, stamped. tone: bad (red) or good (green)."""
    col = C["marker"] if tone == "bad" else C["good"]
    return (f'<div class="stamp" style="left:{left}px;top:{top}px;transform:rotate({rot}deg);'
            f'font-size:{size}px;color:{col};border-color:{col}">{text}</div>')


def chip(text, kind, left, top):
    """Verdict chip. kind: good · meh · bad."""
    bg, fg, icon = {"good": (C["good-bg"], C["good"], "✓"), "meh": (C["warn-bg"], C["warn"], "–"),
                    "bad": ("#FDE4E2", "#B3261E", "✕")}[kind]
    return (f'<div class="chip" style="left:{left}px;top:{top}px;background:{bg};color:{fg}">'
            f'<span style="background:{fg}">{icon}</span>{text}</div>')


def mine(text, left, top, rot=-3):
    """Cobalt tag: marks Shareef's own fix or concept."""
    return f'<div class="mine" style="left:{left}px;top:{top}px;transform:rotate({rot}deg)">{text}</div>'


def why(title, text, left, top, w=920, label="Why it hurts"):
    """The psychology behind the moment. One per piece, at the pain point. label can be 'Why it works'."""
    return (f'<div class="why" style="left:{left}px;top:{top}px;width:{w}px">'
            f'<div class="why-k">{label}</div><div class="why-t">{title}</div><div class="why-b">{text}</div></div>')


def scorecard(cols, rows, left, top, w=920, win=None):
    """rows: [(name, [True/False...])]. win: row name to tint lime."""
    y, n = '<span class="y">✓</span>', '<span class="n">—</span>'
    head = "".join(f"<th>{c}</th>" for c in cols)
    body = "".join(f'<tr class="{"win" if r == win else ""}"><td>{r}</td>' + "".join(f"<td>{y if v else n}</td>" for v in vals)
                   + "</tr>" for r, vals in rows)
    return (f'<div class="card" style="left:{left}px;top:{top}px;width:{w}px;padding:0;overflow:hidden;transform:rotate(-.6deg)">'
            f'<table class="score"><tr><th></th>{head}</tr>{body}</table></div>')


def text(html, left, top, w=None, size=26, color=None, weight=500):
    wd = f"width:{w}px;" if w else ""
    return (f'<div class="text" style="left:{left}px;top:{top}px;{wd}font-size:{size}px;font-weight:{weight};'
            f'color:{color or C["muted"]}">{html}</div>')


def signature(left, top, size=30, avatar=48):
    """Name lockup: avatar + name. The only logo."""
    return (f'<div class="sig" style="left:{left}px;top:{top}px;font-size:{size}px">'
            f'<img src="{FACE}" style="width:{avatar}px;height:{avatar}px"><b>Shareef Padar</b></div>')


# ── page ─────────────────────────────────────────────────────────

def css():
    v = "".join(f"--{k}:{val};" for k, val in C.items())
    return f"""
:root {{ {v} --display:{F['display']}; --text:{F['text']}; --hand:{F['hand']}; }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
body {{ font-family:var(--text); color:var(--ink); -webkit-font-smoothing:antialiased; overflow:hidden;
  background:var(--paper) radial-gradient(var(--paper-dot) 1.6px, transparent 1.7px) 0 0 / 36px 36px; }}
body::after {{ content:""; position:fixed; inset:0; pointer-events:none; opacity:.32; mix-blend-mode:multiply;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .45  0 0 0 0 .42  0 0 0 0 .36  0 0 0 .55 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }}
.page {{ position:relative; overflow:hidden; }}
.head {{ position:absolute; font-family:var(--display); font-weight:850; letter-spacing:-.03em; line-height:1.02; color:var(--ink); }}
.hl {{ background:linear-gradient(transparent 52%, var(--lime) 52%, var(--lime) 92%, transparent 92%); padding:0 6px; margin:0 -6px;
  -webkit-box-decoration-break:clone; }}
.screen {{ position:absolute; background-repeat:no-repeat; border-radius:18px; background-color:#fff;
  box-shadow:0 2px 0 rgba(0,0,0,.06), 0 18px 40px rgba(0,0,0,.14); }}
.card {{ position:absolute; background:#fff; border-radius:22px; box-shadow:0 2px 0 rgba(0,0,0,.06), 0 18px 40px rgba(0,0,0,.14); }}
.photo {{ position:absolute; background:#fff; padding:16px 16px 56px; box-shadow:0 18px 40px rgba(0,0,0,.22); }}
.photo img {{ display:block; width:100%; }}
.tape {{ position:absolute; height:46px; z-index:5; background:var(--tape); box-shadow:0 2px 4px rgba(0,0,0,.08); }}
.ring, .arrow {{ position:absolute; overflow:visible; z-index:6; }}
.ring path, .arrow path {{ fill:none; stroke:var(--marker); stroke-linecap:round; stroke-linejoin:round; vector-effect:non-scaling-stroke; }}
.ring path {{ stroke-width:7; }} .arrow path {{ stroke-width:6; }}
.sticky {{ position:absolute; z-index:7; padding:32px 34px 38px; line-height:1.12; font-family:var(--hand); font-weight:700; color:#1b1b1b;
  box-shadow:0 14px 26px rgba(0,0,0,.16); }}
.bubble {{ position:absolute; display:flex; gap:22px; align-items:flex-start; z-index:7; }}
.bubble img {{ width:104px; height:104px; border-radius:50%; border:5px solid #fff; box-shadow:0 8px 18px rgba(0,0,0,.18); flex:none; object-fit:cover; }}
.bubble div {{ background:#fff; border-radius:8px 30px 30px 30px; padding:26px 32px; line-height:1.22; font-weight:600;
  box-shadow:0 12px 28px rgba(0,0,0,.14); margin-top:26px; }}
.stamp {{ position:absolute; z-index:6; font-family:var(--display); font-weight:900; letter-spacing:-.03em; border:9px solid; border-radius:22px;
  padding:2px 26px 8px; background:rgba(255,255,255,.9); }}
.chip {{ position:absolute; display:flex; gap:14px; align-items:center; font-size:34px; font-weight:800; padding:14px 28px 14px 18px;
  border-radius:999px; box-shadow:0 6px 14px rgba(0,0,0,.08); }}
.chip span {{ width:46px; height:46px; border-radius:50%; display:grid; place-items:center; font-size:28px; color:#fff; }}
.mine {{ position:absolute; z-index:7; background:var(--cobalt); color:#fff; font-weight:800; font-size:34px; padding:12px 26px;
  border-radius:14px; box-shadow:0 10px 22px rgba(36,64,255,.3); }}
.why {{ position:absolute; z-index:6; background:var(--ink); color:#fff; border-radius:22px; padding:30px 34px 34px;
  box-shadow:0 18px 36px rgba(0,0,0,.22); transform:rotate(-1.5deg); }}
.why-k {{ font-size:26px; font-weight:700; color:var(--lime); }}
.why-t {{ margin-top:10px; font-family:var(--display); font-size:52px; font-weight:850; letter-spacing:-.02em; line-height:1.08; }}
.why-b {{ margin-top:14px; font-size:34px; line-height:1.32; color:#D8D5CE; }}
table.score {{ border-collapse:collapse; width:100%; font-size:42px; }}
.score th {{ font-size:30px; font-weight:700; color:var(--muted); text-align:center; padding:22px 8px 14px; }}
.score th:first-child, .score td:first-child {{ text-align:left; padding-left:34px; }}
.score td {{ padding:26px 8px; text-align:center; border-top:2px solid #EEEAE2; font-weight:800; }}
.y {{ color:var(--good); }} .n {{ color:var(--paper-dot); }}
.score tr.win td {{ background:#F4FFD0; }}
.text {{ position:absolute; line-height:1.35; }}
.sig {{ position:absolute; display:flex; align-items:center; gap:14px; color:var(--ink); }}
.sig img {{ border-radius:50%; object-fit:cover; }}
.foot {{ position:absolute; left:80px; right:80px; bottom:56px; display:flex; align-items:center; justify-content:space-between;
  font-size:28px; color:var(--ink-soft); }}
.foot > span:first-child {{ display:flex; align-items:center; gap:14px; }}
.foot img {{ width:48px; height:48px; border-radius:50%; object-fit:cover; }}
.foot b {{ color:var(--ink); }}
"""


class Brand:
    def __init__(self, fmt="carousel", series="Marketplace UX patterns", footer=None):
        self.fmt, self.series = fmt, series
        self.w, self.h = FORMATS[fmt]["w"], FORMATS[fmt]["h"]
        self.footer = (fmt in ("carousel", "post")) if footer is None else footer
        self.pages = []

    def head(self, html, left=80, top=84, size=86, width=None):
        w = f"width:{width}px;" if width else f"right:{80}px;"
        return f'<div class="head" style="left:{left}px;top:{top}px;{w}font-size:{size}px">{html}</div>'

    def add(self, body):
        self.pages.append(body)

    def html(self, i):
        body, total = self.pages[i], len(self.pages)
        foot = ""
        if self.footer:
            count = f"{i+1}/{total}" + (" · swipe →" if i == 0 and total > 1 else "") if total > 1 else ""
            foot = (f'<div class="foot"><span><img src="{FACE}"><span><b>Shareef Padar</b> · {self.series}'
                    f'</span></span><span>{count}</span></div>')
        return (f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css()}"
                f"html,body{{width:{self.w}px;height:{self.h}px}}.page{{width:{self.w}px;height:{self.h}px}}</style></head>"
                f"<body><div class='page'>{body}{foot}</div></body></html>")

    def render(self, out: Path, name="piece", sheet=True, pdf=True):
        out = Path(out)
        (out / "html").mkdir(parents=True, exist_ok=True)
        (out / "png").mkdir(exist_ok=True)
        pngs = []
        for i in range(len(self.pages)):
            h = out / "html" / f"{name}-{i+1}.html"
            h.write_text(self.html(i))
            p = out / "png" / f"{name}-{i+1}.png"
            subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                            f"--window-size={self.w},{self.h}", f"--screenshot={p}", h.as_uri()], capture_output=True, check=True)
            pngs.append(p)
        if pdf and len(pngs) > 1:
            from PIL import Image
            ims = [Image.open(p).convert("RGB") for p in pngs]
            ims[0].save(out / f"{name}.pdf", save_all=True, append_images=ims[1:], resolution=144)
        if sheet and len(pngs) > 1:
            contact_sheet(pngs, out / f"{name}-sheet.png", per_row=4 if len(pngs) > 4 else len(pngs))
        return pngs


def contact_sheet(pngs, dest, per_row=4, bg="#F1EFEA"):
    from PIL import Image
    ims = [Image.open(p) for p in pngs]
    w, h = ims[0].size
    rows = (len(ims) + per_row - 1) // per_row
    sheet = Image.new("RGB", (w * per_row, h * rows), bg)
    for i, im in enumerate(ims):
        sheet.paste(im, ((i % per_row) * w, (i // per_row) * h))
    sheet.thumbnail((2400, 2400 * rows))
    sheet.save(dest)


def caption(html, left, top, size=72, w=None):
    """Video caption: 2-4 words, SF Pro Heavy, white pill; wrap the spoken key word in hl()."""
    wd = f"max-width:{w}px;" if w else ""
    return (f'<div class="caption" style="left:{left}px;top:{top}px;font-size:{size}px;{wd}">{html}</div>')


CAPTION_CSS = """.caption { position:absolute; z-index:8; font-family:var(--display); font-weight:850; letter-spacing:-.02em; line-height:1.05;
  background:#fff; color:var(--ink); padding:14px 30px 20px; border-radius:26px; box-shadow:0 14px 30px rgba(0,0,0,.25); }"""
_css = css
def css():  # noqa: F811  (adds caption styles to the base sheet)
    return _css() + CAPTION_CSS
