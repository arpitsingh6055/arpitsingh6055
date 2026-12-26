#!/usr/bin/env python3
"""Build every image used by the profile README.

All text is converted to vector outlines, so the SVGs look identical on every
machine (GitHub serves README SVGs as <img>, which cannot load web fonts).
Every graphic is produced in a dark and a light variant; README.md picks one
with <picture> and prefers-color-scheme, which follows the viewer's GitHub theme.

Brand tokens are copied from the portfolio site (MY_PORTFOLIO/styles.css) so
the profile and the site read as one identity.

Usage:
    pip install fonttools uharfbuzz pillow
    python tools/build_assets.py --fonts <dir with Inter.ttf + Fraunces.ttf> \
        --photos <dir with source screenshots and photos> --out assets
Fonts (SIL OFL): github.com/google/fonts  ofl/inter, ofl/fraunces
"""
from __future__ import annotations

import argparse
import os
from dataclasses import dataclass

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from PIL import Image, ImageDraw, ImageFilter

# ---------------------------------------------------------------- tokens ----
THEMES = {
    "dark": dict(bg="#0d0f0e", surface="#161a17", line="#2a2f2b", ink="#f2eee6",
                 ink2="#b4b8b1", ink3="#8c918a", accent="#f0a944", accent_ink="#1a1206",
                 chip="#1d221f"),
    "light": dict(bg="#f7f4ee", surface="#fffdf8", line="#e2dccf", ink="#161a17",
                  ink2="#4a4f4a", ink3="#62675f", accent="#9a5b00", accent_ink="#fffaf0",
                  chip="#efe9dd"),
}
# Primary buttons keep the site's amber in both themes (dark ink on amber = 9.2:1).
AMBER, AMBER_INK = "#f0a944", "#1a1206"


# ------------------------------------------------------- text to outlines ----
class Face:
    def __init__(self, path: str, **axes: float):
        blob = hb.Blob.from_file_path(path)
        self.face = hb.Face(blob)
        self.font = hb.Font(self.face)
        self.font.set_variations(axes)
        self.upem = self.face.upem

    def shape(self, text: str, features: dict | None = None):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.font, buf, features or {"kern": True, "liga": True})
        return buf.glyph_infos, buf.glyph_positions

    def width(self, text: str, size: float, tracking: float = 0) -> float:
        infos, pos = self.shape(text)
        adv = sum(p.x_advance for p in pos) * size / self.upem
        return adv + tracking * size * max(len(infos) - 1, 0)

    def path(self, text: str, x: float, y: float, size: float, tracking: float = 0,
             anchor: str = "start") -> str:
        """SVG path data for `text` with its baseline at y. tracking is in em."""
        w = self.width(text, size, tracking)
        if anchor == "middle":
            x -= w / 2
        elif anchor == "end":
            x -= w
        s = size / self.upem
        infos, pos = self.shape(text)
        pen = SVGPathPen(None, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        cx = x
        for info, p in zip(infos, pos):
            tp = TransformPen(pen, (s, 0, 0, -s, cx + p.x_offset * s, y - p.y_offset * s))
            self.font.draw_glyph_with_pen(info.codepoint, tp)
            cx += p.x_advance * s + tracking * size
        return pen.getCommands()


@dataclass
class Fonts:
    display: Face      # Fraunces 600
    sans: Face         # Inter 400
    sans_md: Face      # Inter 500
    sans_bd: Face      # Inter 600


def load_fonts(d: str) -> Fonts:
    fr, it = os.path.join(d, "Fraunces.ttf"), os.path.join(d, "Inter.ttf")
    return Fonts(
        display=Face(fr, opsz=144, wght=600, SOFT=0, WONK=0),
        sans=Face(it, opsz=14, wght=400),
        sans_md=Face(it, opsz=14, wght=500),
        sans_bd=Face(it, opsz=14, wght=600),
    )


def svg_doc(w: int, h: int, title: str, body: str, style: str = "") -> str:
    st = f"<style>{style}</style>" if style else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{st}{body}</svg>\n")


# ------------------------------------------------------------------ hero ----
# (x, y, year, label): the career drawn as a ridge profile, left to right
ROUTE = [(48, 332, "2019", "AIT Pune"),
         (300, 296, "2023", "Oracle"),
         (560, 268, "2025", "Own products"),
         (832, 214, "2026", "IMT Ghaziabad")]
RIDGE = ("M0 346 L48 332 L96 338 L150 312 L196 322 L246 288 L300 296 L352 306 L410 270 L452 284 "
         "L508 246 L560 268 L612 276 L668 232 L706 246 L772 196 L832 214 L880 188")


def hero(F: Fonts, t: dict) -> str:
    """880 px wide, the width of a profile README, so text is 1:1 on desktop and still legible on a phone."""
    W, H, P = 880, 420, 44
    b = [f'<clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>'
         f'<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{t["accent"]}" stop-opacity=".16"/>'
         f'<stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/></linearGradient>',
         f'<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="{t["bg"]}"/>'
         f'<path d="{RIDGE} L880 420 L0 420 Z" fill="url(#g)"/></g>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="17.5" fill="none" stroke="{t["line"]}"/>']
    size = 92
    b.append(f'<path fill="{t["ink"]}" d="{F.display.path("Arpit Singh", P - 3, 112, size, -0.01)}"/>')
    nx = P - 3 + F.display.width("Arpit Singh", size, -0.01)
    b.append(f'<path fill="{t["accent"]}" d="{F.display.path(".", nx + 2, 112, size)}"/>')
    b.append(f'<path fill="{t["ink2"]}" d="{F.sans.path("I build tools that make", P, 160, 27)}"/>')
    b.append(f'<path fill="{t["ink2"]}" d="{F.sans.path("complex workflows easier to run.", P, 195, 27)}"/>')
    b.append(f'<path class="ridge" pathLength="1" d="{RIDGE}" fill="none" stroke="{t["accent"]}" '
             f'stroke-width="2.5" stroke-linejoin="round" stroke-dasharray="1" stroke-dashoffset="0"/>')
    for i, (x, y, year, label) in enumerate(ROUTE):
        anchor = "start" if i == 0 else ("end" if i == len(ROUTE) - 1 else "middle")
        tx = x - 4 if anchor == "start" else (x + 4 if anchor == "end" else x)
        b.append(f'<line x1="{x}" y1="{y+10}" x2="{x}" y2="352" stroke="{t["line"]}" stroke-width="1.5"/>'
                 f'<circle cx="{x}" cy="{y}" r="7" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="2.5"/>')
        b.append(f'<path fill="{t["ink3"]}" d="{F.sans_md.path(year, tx, 376, 19, 0, anchor)}"/>')
        b.append(f'<path fill="{t["ink"]}" d="{F.sans_bd.path(label, tx, 401, 21, 0, anchor)}"/>')
    # the ridge draws itself once; nothing moves for people who ask for reduced motion
    style = (".ridge{animation:draw 1.8s cubic-bezier(.22,1,.36,1) .2s backwards}"
             "@keyframes draw{from{stroke-dashoffset:1}}"
             "@media (prefers-reduced-motion:reduce){.ridge{animation:none}}")
    alt = ("Arpit Singh. I build tools that make complex workflows easier to run. "
           "2019 AIT Pune, 2023 Oracle, 2025 own products, 2026 IMT Ghaziabad.")
    return svg_doc(W, H, alt, "".join(b), style)


# --------------------------------------------------------------- buttons ----
def button(F: Fonts, label: str, kind: str, t: dict, icon: str = "") -> str:
    size, padx, h = 15, 20, 40
    text_w = F.sans_bd.width(label, size, .01)
    icon_w = 22 if icon else 0
    W = int(round(text_w + padx * 2 + icon_w))
    if kind == "primary":
        bg, fg, stroke = AMBER, AMBER_INK, AMBER
    else:
        bg, fg, stroke = t["surface"], t["ink"], t["line"]
    b = [f'<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="{(h-1)/2}" fill="{bg}" stroke="{stroke}"/>']
    x = padx
    if icon:
        b.append(f'<g transform="translate({x} {h/2-8})" fill="none" stroke="{fg}" stroke-width="1.7" '
                 f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
        x += icon_w
    b.append(f'<path fill="{fg}" d="{F.sans_bd.path(label, x, h/2 + 5.4, size, .01)}"/>')
    return svg_doc(W, h, label, "".join(b))


ICONS = {  # 16x16 line icons, drawn for this README
    "globe": '<circle cx="8" cy="8" r="6.5"/><path d="M1.5 8h13M8 1.5c2 2 2.8 4.2 2.8 6.5S10 12.5 8 14.5C6 12.5 5.2 10.3 5.2 8S6 3.5 8 1.5z"/>',
    "in": '<rect x="1.5" y="1.5" width="13" height="13" rx="2.5"/><path d="M5 7v4.5M5 4.6v.1M8 11.5V7m0 2c0-1.4.9-2.1 2-2.1s1.8.7 1.8 2v2.6"/>',
    "doc": '<path d="M4 1.5h5l3.5 3.5v9.5H4z"/><path d="M9 1.5V5h3.5M6.3 8.5h3.6M6.3 11h3.6"/>',
    "mail": '<rect x="1.5" y="3" width="13" height="10" rx="2"/><path d="m2 4 6 5 6-5"/>',
    "edge": '<path d="M2 9.5C2 5 5 2 9 2c3.3 0 5.5 2.2 5.5 4.8 0 1.6-1.3 2.7-3 2.7H6.3c.2 2.3 2 3.8 4.4 3.8 1.2 0 2.3-.3 3.3-.9-1.2 1.6-3.1 2.6-5.3 2.6C4.8 15 2 12.8 2 9.5z"/>',
    "code": '<path d="m5.5 4.5-4 3.5 4 3.5M10.5 4.5l4 3.5-4 3.5"/>',
    "play": '<circle cx="8" cy="8" r="6.5"/><path d="m6.6 5.3 4.2 2.7-4.2 2.7z"/>',
    "dl": '<path d="M8 2v8.5m-3.5-3.2L8 10.8l3.5-3.5M2.5 13.5h11"/>',
}


# ----------------------------------------------------------------- panels ----
# Drawn at 2x for the 880 px README column. Captions are Markdown text, not pixels.
PW = 1760


def _hex(c: str):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _rounded(im: Image.Image, r: int) -> Image.Image:
    m = Image.new("L", (im.width * 2, im.height * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, m.width - 1, m.height - 1], r * 2, fill=255)
    out = im.convert("RGBA")
    out.putalpha(m.resize(im.size, Image.LANCZOS))
    return out


def panel(t: dict, height: int, shots: list[tuple[str, int, int, int]], out: str, radius: int = 24,
          trim: tuple[int, int, int, int] = (0, 0, 0, 0)) -> None:
    """Place screenshots (path, x, y, width) on a brand panel, later ones on top; they may run off its edges.

    `trim` cuts source pixels off the left, top, right and bottom of every screenshot first.
    """
    canvas = Image.new("RGBA", (PW, height), _hex(t["chip"]) + (255,))
    dark = t is THEMES["dark"]
    for path, x, y, w in shots:
        im = Image.open(path).convert("RGB")
        im = im.crop((trim[0], trim[1], im.width - trim[2], im.height - trim[3]))
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        shadow = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle([x, y + 14, x + w, y + 14 + im.height], radius,
                                                 fill=(0, 0, 0, 130 if dark else 52))
        canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(26)))
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        layer.paste(_rounded(im, radius), (x, y))
        ImageDraw.Draw(layer).rounded_rectangle([x, y, x + w - 1, y + im.height - 1], radius,
                                                outline=_hex(t["line"]) + (255,), width=2)
        canvas.alpha_composite(layer)
    ImageDraw.Draw(canvas).rounded_rectangle([0, 0, PW - 1, height - 1], 36, outline=_hex(t["line"]) + (255,), width=2)
    _rounded(canvas.convert("RGB"), 36).save(out, "WEBP", quality=86, method=6)


def photo_strip(photos: list[str], out: str) -> None:
    """Three photos at one height with transparent gaps, so one file works on light and dark pages."""
    gap, h = 24, 440
    w = (PW - 2 * gap) // 3
    canvas = Image.new("RGBA", (PW, h), (0, 0, 0, 0))
    for i, p in enumerate(photos):
        im = Image.open(p).convert("RGB")
        r = max(w / im.width, h / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        left, top = (im.width - w) // 2, int((im.height - h) * 0.45)
        canvas.paste(_rounded(im.crop((left, top, left + w, top + h)), 24), (i * (w + gap), 0))
    canvas.save(out, "WEBP", quality=82, method=6)


# ------------------------------------------------------------------ main ----
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--out", default="assets")
    a = ap.parse_args()
    F = load_fonts(a.fonts)
    os.makedirs(os.path.join(a.out, "buttons"), exist_ok=True)
    ph = lambda *p: os.path.join(a.photos, *p)

    for name, t in THEMES.items():
        open(os.path.join(a.out, f"hero-{name}.svg"), "w").write(hero(F, t))
        for key, label, kind, icon in [
            ("portfolio", "Portfolio", "primary", "globe"),
            ("linkedin", "LinkedIn", "ghost", "in"),
            ("cv", "CV (PDF)", "ghost", "doc"),
            ("email", "Email", "ghost", "mail"),
            ("site", "Live site", "ghost", "globe"),
            ("edge", "Edge Add-ons", "primary", "edge"),
            ("source", "Source", "ghost", "code"),
            ("apk", "Android APK", "primary", "dl"),
            ("windows", "Windows preview", "primary", "dl"),
        ]:
            open(os.path.join(a.out, "buttons", f"{key}-{name}.svg"), "w").write(button(F, label, kind, t, icon))
        panel(t, 1000, [(ph(f"rs-jobs-{name}.png"), 64, 72, 1250), (ph(f"rs-people-{name}.png"), 1130, 200, 540)],
              os.path.join(a.out, f"referral-scout-{name}.webp"))
        panel(t, 900, [(ph("sc-today.png"), 100, 72, 470), (ph("sc-calendar.png"), 645, 72, 470),
                       (ph("sc-insights.png"), 1190, 72, 470)],
              os.path.join(a.out, f"shecare-{name}.webp"), radius=36,
              trim=(0, 66, 0, 126))  # Android status and navigation bars
        panel(t, 960, [(ph("vp-write.png"), 660, 72, 1010), (ph("vp-app.png"), 90, 226, 1056)],
              os.path.join(a.out, f"veilprompter-{name}.webp"), radius=30,
              trim=(10, 10, 12, 12))  # the desktop behind the app window
    photo_strip([ph("shirdi.webp"), ph("trail.webp"), ph("pawna-sunset.webp")], os.path.join(a.out, "outside.webp"))

if __name__ == "__main__":
    main()
