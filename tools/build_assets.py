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
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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
    display_it: Face   # Fraunces 400 (soft)
    sans: Face         # Inter 400
    sans_md: Face      # Inter 500
    sans_bd: Face      # Inter 600
    sans_xb: Face      # Inter 700


def load_fonts(d: str) -> Fonts:
    fr, it = os.path.join(d, "Fraunces.ttf"), os.path.join(d, "Inter.ttf")
    return Fonts(
        display=Face(fr, opsz=144, wght=600, SOFT=0, WONK=0),
        display_it=Face(fr, opsz=144, wght=400, SOFT=50, WONK=0),
        sans=Face(it, opsz=14, wght=400),
        sans_md=Face(it, opsz=14, wght=500),
        sans_bd=Face(it, opsz=14, wght=600),
        sans_xb=Face(it, opsz=32, wght=700),
    )


def svg_doc(w: int, h: int, title: str, body: str, style: str = "") -> str:
    st = f"<style>{style}</style>" if style else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f"<title>{title}</title>{st}{body}</svg>\n")


# ------------------------------------------------------------------ hero ----
TIMELINE = [("2019", "Pune", "B.E. Mechanical, AIT"),
            ("2023", "Oracle", "Banking release tooling"),
            ("2025", "Builds", "Two products of my own"),
            ("2026", "IMT", "PGDM, Ghaziabad")]


def hero(F: Fonts, t: dict) -> str:
    W, H = 1280, 470
    P = 64
    b = [f'<rect width="{W}" height="{H}" rx="22" fill="{t["bg"]}"/>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="21.5" fill="none" stroke="{t["line"]}"/>']
    # faint contour lines (a nod to the Sahyadri ridgelines on the portfolio)
    ridge = []
    for i, (amp, yy, op) in enumerate([(26, 150, .10), (34, 196, .08), (22, 242, .06)]):
        ridge.append(f'<path d="M1010 {yy-40} C1070 {yy-40-amp} 1110 {yy-40+amp*.6} 1160 {yy-40-amp*.4} '
                     f'S1230 {yy-40-amp} 1279 {yy-40-amp*.2}" fill="none" stroke="{t["accent"]}" '
                     f'stroke-opacity="{op}" stroke-width="2"/>')
    b += ridge
    # kicker
    b.append(f'<path fill="{t["accent"]}" d="{F.sans_bd.path("MECHANICAL ENGINEER  ·  EX-ORACLE  ·  PGDM ’28, IMT GHAZIABAD", P, 92, 17, .14)}"/>')
    # name with amber full stop, as on the site's "AS." mark
    name_size = 124
    b.append(f'<path fill="{t["ink"]}" d="{F.display.path("Arpit Singh", P - 4, 212, name_size, -0.01)}"/>')
    nx = P - 4 + F.display.width("Arpit Singh", name_size, -0.01)
    b.append(f'<path class="dot" fill="{t["accent"]}" d="{F.display.path(".", nx + 2, 212, name_size)}"/>')
    # one-line positioning
    b.append(f'<path fill="{t["ink2"]}" d="{F.sans.path("I build tools that make complex workflows easier to run.", P, 270, 31)}"/>')
    # timeline
    ty = 362
    x0, x1 = P + 8, W - P - 8
    step = (x1 - x0) / (len(TIMELINE) - 1)
    b.append(f'<line x1="{x0}" y1="{ty}" x2="{x1}" y2="{ty}" stroke="{t["line"]}" stroke-width="2"/>')
    b.append(f'<line class="fill" x1="{x0}" y1="{ty}" x2="{x1}" y2="{ty}" stroke="{t["accent"]}" '
             f'stroke-width="2" stroke-dasharray="{x1-x0:.0f}" stroke-dashoffset="0"/>')
    for i, (yr, lbl, sub) in enumerate(TIMELINE):
        cx = x0 + i * step
        anchor = "start" if i == 0 else ("end" if i == len(TIMELINE) - 1 else "middle")
        tx = cx - 8 if anchor == "start" else (cx + 8 if anchor == "end" else cx)
        b.append(f'<g class="n n{i}"><circle cx="{cx:.1f}" cy="{ty}" r="9" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="2"/>'
                 f'<circle cx="{cx:.1f}" cy="{ty}" r="4.5" fill="{t["accent"]}"/></g>')
        b.append(f'<path fill="{t["ink3"]}" d="{F.sans_bd.path(yr, tx, ty - 26, 16, .06, anchor)}"/>')
        b.append(f'<path fill="{t["ink"]}" d="{F.sans_bd.path(lbl, tx, ty + 44, 22, 0, anchor)}"/>')
        b.append(f'<path fill="{t["ink3"]}" d="{F.sans.path(sub, tx, ty + 72, 17, 0, anchor)}"/>')
    # motion: the timeline draws itself once; nothing moves for reduced-motion users
    L = x1 - x0
    style = (f".fill{{animation:draw 2.4s cubic-bezier(.16,.84,.24,1) .3s backwards}}"
             ".n{animation:on .5s ease backwards}"
             + "".join(f".n{i}{{animation-delay:{.3 + i*0.75:.2f}s}}" for i in range(4)) +
             f"@keyframes draw{{from{{stroke-dashoffset:{L:.0f}}}}}@keyframes on{{from{{opacity:.25}}}}"
             "@media (prefers-reduced-motion:reduce){.fill,.n{animation:none}}")
    alt = ("Arpit Singh. Mechanical engineer, ex-Oracle, PGDM 2028 at IMT Ghaziabad. "
           "I build tools that make complex workflows easier to run. "
           "Timeline: 2019 Pune, 2023 Oracle, 2025 independent builds, 2026 IMT.")
    return svg_doc(W, H, alt, "".join(b), style)


# --------------------------------------------------------------- numbers ----
NUMBERS = [("50+", "teams on the release", "hub I built at Oracle"),
           ("100%", "OS and WebLogic", "patch compliance"),
           ("2", "products of my own,", "one live on Edge"),
           ("360 km", "Pune to Shirdi and", "back, by bicycle")]


def numbers(F: Fonts, t: dict) -> str:
    W, H = 1280, 206
    cw = W / 4
    b = [f'<rect width="{W}" height="{H}" rx="18" fill="{t["surface"]}"/>',
         f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="17.5" fill="none" stroke="{t["line"]}"/>']
    for i, (big, l1, l2) in enumerate(NUMBERS):
        x = i * cw + 40
        if i:
            b.append(f'<line x1="{i*cw:.0f}" y1="34" x2="{i*cw:.0f}" y2="{H-34}" stroke="{t["line"]}"/>')
        b.append(f'<path fill="{t["accent"]}" d="{F.display.path(big, x, 96, 62, -0.01)}"/>')
        b.append(f'<path fill="{t["ink2"]}" d="{F.sans.path(l1, x, 136, 22)}"/>')
        b.append(f'<path fill="{t["ink2"]}" d="{F.sans.path(l2, x, 166, 22)}"/>')
    alt = "; ".join(f"{a} {b_} {c}" for a, b_, c in NUMBERS)
    return svg_doc(W, H, alt, "".join(b))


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


# -------------------------------------------------------------- showcases ----
def _rounded(im: Image.Image, r: int) -> Image.Image:
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    out = im.convert("RGBA")
    out.putalpha(m)
    return out


def _hex(c: str):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def showcase(shots: list[tuple[str, str]], t: dict, F_path: str, out: str,
             crop_h_ratio: float, shot_w: int = 340, gap: int = 44, crop_top: float = 0) -> None:
    """Three product screens on a brand panel, with a caption under each."""
    pad_x, pad_top, cap_h, pad_bot = 70, 56, 58, 22
    ims = []
    for path, _ in shots:
        im = Image.open(path).convert("RGB")
        top = int(im.height * crop_top)
        im = im.crop((0, top, im.width, top + int(im.width * crop_h_ratio)))
        im = im.resize((shot_w, int(shot_w * crop_h_ratio)), Image.LANCZOS)
        ims.append(im)
    sh = ims[0].height
    W = pad_x * 2 + shot_w * len(ims) + gap * (len(ims) - 1)
    H = pad_top + sh + cap_h + pad_bot
    S = 2  # supersample for crisp corners and text
    canvas = Image.new("RGBA", (W * S, H * S), _hex(t["surface"]) + (255,))
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle([0, 0, W * S - 1, H * S - 1], 22 * S, outline=_hex(t["line"]), width=S)
    font = ImageFont.truetype(F_path, 17 * S)
    try:
        font.set_variation_by_axes([14, 500])
    except Exception:
        pass
    x = pad_x
    for im, (_, cap) in zip(ims, shots):
        big = im.resize((im.width * S, im.height * S), Image.LANCZOS)
        shadow = Image.new("RGBA", (big.width + 60 * S, big.height + 60 * S), (0, 0, 0, 0))
        ImageDraw.Draw(shadow).rounded_rectangle(
            [30 * S, 36 * S, 30 * S + big.width, 36 * S + big.height], 18 * S,
            fill=(0, 0, 0, 110 if t is THEMES["dark"] else 46))
        shadow = shadow.filter(ImageFilter.GaussianBlur(14 * S))
        canvas.alpha_composite(shadow, ((x - 30) * S, (pad_top - 30) * S))
        rb = _rounded(big, 18 * S)
        canvas.alpha_composite(rb, (x * S, pad_top * S))
        d.rounded_rectangle([x * S, pad_top * S, x * S + big.width - 1, pad_top * S + big.height - 1],
                            18 * S, outline=_hex(t["line"]), width=S)
        tw = d.textlength(cap, font=font)
        d.text((x * S + (big.width - tw) / 2, (pad_top + sh + 22) * S), cap, font=font,
               fill=_hex(t["ink3"]))
        x += shot_w + gap
    canvas = canvas.resize((W, H), Image.LANCZOS)
    # transparent outside the rounded panel so corners sit cleanly on GitHub's background
    canvas = _rounded(canvas.convert("RGB"), 22)
    canvas.save(out, "WEBP", quality=90, method=6)


def photo_strip(photos: list[tuple[str, str]], t: dict, F_path: str, out: str) -> None:
    """Three outside-work photos at a common height, captioned."""
    h, gap, pad, cap_h = 300, 16, 0, 50
    fw = 400
    framed = []
    for p, _ in photos:
        im = Image.open(p).convert("RGB")
        r = max(fw / im.width, h / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        l, tp = (im.width - fw) // 2, int((im.height - h) * 0.45)
        framed.append(im.crop((l, tp, l + fw, tp + h)))
    W = sum(i.width for i in framed) + gap * (len(framed) - 1)
    H = h + cap_h
    S = 2
    canvas = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(F_path, 21 * S)
    try:
        font.set_variation_by_axes([14, 400])
    except Exception:
        pass
    x = 0
    for im, (_, cap) in zip(framed, photos):
        big = _rounded(im.resize((im.width * S, im.height * S), Image.LANCZOS), 14 * S)
        canvas.alpha_composite(big, (x * S, 0))
        d.text((x * S + 2 * S, (h + 14) * S), cap, font=font, fill=_hex(t["ink3"]) + (255,))
        x += im.width + gap
    canvas.resize((W, H), Image.LANCZOS).save(out, "WEBP", quality=88, method=6)


# ------------------------------------------------------------------ main ----
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonts", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--out", default="assets")
    a = ap.parse_args()
    F = load_fonts(a.fonts)
    inter = os.path.join(a.fonts, "Inter.ttf")
    os.makedirs(os.path.join(a.out, "buttons"), exist_ok=True)
    ph = lambda *p: os.path.join(a.photos, *p)

    for name, t in THEMES.items():
        open(os.path.join(a.out, f"hero-{name}.svg"), "w").write(hero(F, t))
        open(os.path.join(a.out, f"numbers-{name}.svg"), "w").write(numbers(F, t))
        for key, label, kind, icon in [
            ("portfolio", "Portfolio", "primary", "globe"),
            ("linkedin", "LinkedIn", "ghost", "in"),
            ("cv", "CV (PDF)", "ghost", "doc"),
            ("email", "Email", "ghost", "mail"),
            ("leetcode", "LeetCode", "ghost", "code"),
            ("site", "Live site", "ghost", "globe"),
            ("edge", "Edge Add-ons", "primary", "edge"),
            ("source", "Source", "ghost", "code"),
            ("apk", "APK v0.2.0", "primary", "dl"),
        ]:
            open(os.path.join(a.out, "buttons", f"{key}-{name}.svg"), "w").write(button(F, label, kind, t, icon))
        showcase([(ph("rs-home.png"), "Home: the four-step flow"),
                  (ph("rs-jobs.png"), "Jobs: pipeline per company"),
                  (ph("rs-tracker.png"), "Live search, dark mode")],
                 t, inter, os.path.join(a.out, f"referral-scout-{name}.webp"), crop_h_ratio=1.62)
        showcase([(ph("sc-today.png"), "Today: an estimate, with its basis"),
                  (ph("sc-calendar.png"), "Calendar: estimates are dashed"),
                  (ph("sc-insights.png"), "Insights: cycle-to-cycle")],
                 t, inter, os.path.join(a.out, f"shecare-{name}.webp"), crop_h_ratio=1.62, crop_top=0.034)
        photo_strip([(ph("shirdi.webp"), "Pune to Shirdi and back, 360 km · Feb 2020"),
                     (ph("trail.webp"), "Himalayan trek · May 2025"),
                     (ph("pawna-sunset.webp"), "Pawna Lake at sunset · Mar 2026")],
                    t, inter, os.path.join(a.out, f"outside-{name}.webp"))


if __name__ == "__main__":
    main()
