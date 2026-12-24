"""
Draws the README figures as SVG, in light and dark, wide and narrow.

Text is drawn as outlines in Bitstream Charter (the resume's typeface), so it
looks the same on every device. Every number is copied from a public file; the
source is noted beside it.

  pip install fonttools
  python assets/build.py            # finds Charter through MiKTeX / TeX Live
"""

import subprocess
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.t1Lib import T1Font

OUT = Path(__file__).parent
THEMES = {
    "light": dict(bg="#F3F6FA", line="#CBD5E1", ink="#14233A", soft="#52627A", accent="#1F3A5F",
                  slip="#FFFFFF", lost="#A8452B", track="#DCE4EE"),
    "dark": dict(bg="#101925", line="#2B3A4F", ink="#EAF0F7", soft="#9AABC2", accent="#A9C4E6",
                 slip="#182536", lost="#E58E70", track="#223146"),
}


class Face:
    def __init__(self, name: str):
        path = subprocess.run(["kpsewhich", name], capture_output=True, text=True).stdout.strip()
        font = T1Font(path)
        font.parse()
        self.glyphs = font.getGlyphSet()
        self.names = {
            " ": "space", ".": "period", ",": "comma", ":": "colon", "-": "hyphen", "–": "endash",
            "/": "slash", "(": "parenleft", ")": "parenright", "%": "percent", "+": "plus",
            "'": "quoteright", "’": "quoteright", "“": "quotedblleft", "”": "quotedblright",
            "&": "ampersand", "_": "underscore", "=": "equal", ";": "semicolon",
            **dict(zip("0123456789", "zero one two three four five six seven eight nine".split())),
        }

    def path(self, text: str, size: float, x: float, y: float) -> tuple[str, float]:
        """SVG path data for text with its baseline at (x, y), and its width."""
        k, cx, out = size / 1000, x, []
        for ch in text:
            glyph = self.glyphs[self.names.get(ch, ch)]
            pen = SVGPathPen(self.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            glyph.draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
            out.append(pen.getCommands())
            cx += glyph.width * k
        return "".join(out), cx - x


ROMAN, BOLD = Face("bchr8a.pfb"), Face("bchb8a.pfb")


def text(s, size, x, y, fill, face=ROMAN, anchor="start", cls=""):
    width = face.path(s, size, 0, 0)[1]
    x -= {"start": 0, "middle": width / 2, "end": width}[anchor]
    c = f' class="{cls}"' if cls else ""
    return f'<path{c} fill="{fill}" d="{face.path(s, size, x, y)[0]}"/>'


def width_of(s, size, face=ROMAN):
    return face.path(s, size, 0, 0)[1]


def svg(name, theme, w, h, body, title, css=""):
    t = THEMES[theme]
    style = f"<style>{css}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>" if css else ""
    (OUT / f"{name}-{theme}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
        f'<title>{title}</title>{style}<rect width="{w}" height="{h}" rx="14" fill="{t["bg"]}"/>{body}</svg>\n',
        encoding="utf-8",
    )


# ---------------------------------------------------------------- hero
# Two instructions that clash and the plan a program can check: the task
# ConflictBench trains models on. The pair is the example in its README.

def slip(t, x, y, w, who, what, lost, size):
    mark = t["lost"] if lost else t["accent"]
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{size * 4.2:.0f}" rx="8" fill="{t["slip"]}" stroke="{t["line"]}"/>'
    b += text(who, size * 0.82, x + 18, y + size * 1.55, t["soft"])
    b += text("overridden" if lost else "applies", size * 0.82, x + w - 18, y + size * 1.55, mark, BOLD, "end",
              "late" if lost else "later")
    ty = y + size * 3.1
    b += text(what, size, x + 18, ty, t["ink"], BOLD)
    if lost:
        b += (f'<path class="strike" pathLength="1" d="M{x + 14} {ty - size * 0.32:.1f}H{x + 22 + width_of(what, size, BOLD):.1f}" '
              f'stroke="{t["lost"]}" stroke-width="2.5" fill="none"/>')
    return b


HERO_CSS = (
    ".strike{stroke-dasharray:1;animation:s .7s .5s ease-out both}"
    ".late{animation:f .4s 1s both}.later{animation:f .4s 1.2s both}"
    "@keyframes s{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}@keyframes f{from{opacity:0}to{opacity:1}}"
)
HERO_TITLE = ("Harsh Jain. I train small models to make decisions you can verify. Example: the instruction "
              "open 4 new positions in Sales is overridden, hiring in Sales is frozen applies.")


def hero(theme):
    t = THEMES[theme]
    b = text("Harsh Jain", 74, 44, 118, t["ink"], BOLD)
    for i, line in enumerate(["I train small models to make", "decisions you can verify."]):
        b += text(line, 25, 46, 172 + i * 34, t["accent"])
    b += text("Final-year AI & Data Science, Pune", 18, 46, 256, t["soft"])
    b += slip(t, 500, 44, 356, "VP, Sales", "Open 4 new positions in Sales", True, 21)
    b += slip(t, 500, 150, 356, "CFO", "Hiring in Sales is frozen", False, 21)
    b += text("Two instructions clash. A program checks the answer.", 14.5, 678, 262, t["soft"], anchor="middle")
    svg("hero", theme, 900, 296, b, HERO_TITLE, HERO_CSS)

    b = text("Harsh Jain", 64, 24, 80, t["ink"], BOLD)
    for i, line in enumerate(["I train small models to make", "decisions you can verify."]):
        b += text(line, 24, 26, 124 + i * 32, t["accent"])
    b += slip(t, 24, 186, 352, "VP, Sales", "Open 4 new positions in Sales", True, 20)
    b += slip(t, 24, 284, 352, "CFO", "Hiring in Sales is frozen", False, 20)
    svg("hero-narrow", theme, 400, 392, b, HERO_TITLE, HERO_CSS)


# ---------------------------------------------------------------- ConflictBench
# Source: Harsh-4210/Conflict_Bench README, "Results so far" (main, 76beeb5).
# (row, base model, step-by-step SFT, latest_wins rule)
SCORES = [("All 600", 0.106, 0.682, 0.730), ("Level 1", 0.152, 0.695, 0.734),
          ("Level 2", 0.099, 0.691, 0.730), ("Level 3", 0.068, 0.662, 0.727)]
CB_TITLE = ("ConflictBench score on 600 held-out scenarios: base model 0.106, after fine-tuning 0.682, "
            "simple latest-wins rule 0.730.")


def conflictbench(theme, narrow=False):
    t = THEMES[theme]
    w, x0, x1, fs = (400, 92, 372, 17) if narrow else (900, 150, 812, 19)
    top, step = (150, 50) if narrow else (124, 48)
    h = top + step * 3 + (66 if narrow else 62)
    X = lambda v: x0 + (x1 - x0) * v / 0.8
    heading = ["Score on scenarios the", "model never trained on"] if narrow else ["Score on scenarios the model never trained on"]
    b = "".join(text(l, 21, 24 if narrow else 40, 40 + i * 26, t["ink"], BOLD) for i, l in enumerate(heading))
    for v in (0, 0.2, 0.4, 0.6, 0.8):
        b += f'<path d="M{X(v):.1f} {top - 22}V{top + step * 3 + 20}" stroke="{t["track"]}"/>'
        b += text(f"{v:.1f}", 14, X(v), top + step * 3 + 42, t["soft"], anchor="middle")
    for i, (label, base, sft, rule) in enumerate(SCORES):
        y, main = top + i * step, i == 0
        b += text(label, fs, x0 - 16, y + 6, t["ink"] if main else t["soft"], BOLD if main else ROMAN, "end")
        b += f'<path d="M{X(base):.1f} {y}H{X(sft):.1f}" stroke="{t["accent"]}" stroke-width="{6 if main else 3}" opacity="{1 if main else .55}"/>'
        b += f'<circle cx="{X(base):.1f}" cy="{y}" r="{7 if main else 5.5}" fill="{t["bg"]}" stroke="{t["accent"]}" stroke-width="2.5"/>'
        b += f'<circle cx="{X(sft):.1f}" cy="{y}" r="{9 if main else 6.5}" fill="{t["accent"]}"/>'
        b += f'<path d="M{X(rule):.1f} {y - 11}v22" stroke="{t["lost"]}" stroke-width="3"/>'
    y = top - 32
    if narrow:
        b += text("base 0.11", 15, X(0.106), y, t["soft"], anchor="middle")
        b += text("tuned 0.68", 15, X(0.625), y, t["accent"], BOLD, "end")
        b += text("rule 0.73", 15, x1 + 14, y, t["lost"], anchor="end")
    else:
        b += text("base model 0.106", 17, X(0.106), y, t["soft"], anchor="middle")
        b += text("after fine-tuning 0.682", 17, X(0.694), y, t["accent"], BOLD, "end")
        b += text("simple rule 0.730", 17, X(0.712), y, t["lost"])
    svg("conflictbench-narrow" if narrow else "conflictbench", theme, w, h, b, CB_TITLE)


# ---------------------------------------------------------------- InsureClear
# Agents: agents/*.py. Threshold and limit: orchestrator/main.py.
# Rewrite gain: 14 rewritten drafts in the 7 Nov 2026 pilot logs.
AGENTS = ["Auditor", "Policy analyst", "IRDAI checker", "Appeal writer", "Judge"]
DOES = ["pulls out facts", "reads the clauses", "checks the rules", "drafts the letter", "scores the draft"]
IC_TITLE = ("InsureClear pipeline: auditor, policy analyst, IRDAI checker, appeal writer, judge. Drafts below 0.75 "
            "go back to the writer, at most twice. The first rewrite raised the mean score from 0.70 to 0.84.")


def insureclear(theme):
    t = THEMES[theme]
    box = lambda x, y, w, h, on: (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{t["slip"]}" '
                                  f'stroke="{t["accent"] if on else t["line"]}" stroke-width="{2 if on else 1}"/>')
    head = lambda x, y, d, c: f'<path d="M{x} {y}{d}" fill="none" stroke="{c}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'

    b, w, gap = "", 146, 22.5
    for i, (a, d) in enumerate(zip(AGENTS, DOES)):
        x = 40 + i * (w + gap)
        b += box(x, 40, w, 78, i > 2)
        b += text(a, 19, x + w / 2, 74, t["ink"], BOLD, "middle") + text(d, 15, x + w / 2, 99, t["soft"], anchor="middle")
        if i < 4:
            b += head(x + w + 7, 73, "l6 6l-6 6", t["soft"])
    xw, xj = 40 + 3 * (w + gap) + w / 2, 40 + 4 * (w + gap) + w / 2
    b += f'<path d="M{xj} 120V152H{xw}V128" fill="none" stroke="{t["lost"]}" stroke-width="2.5"/>' + head(xw - 6, 132, "l6 -7l6 7", t["lost"])
    b += text("below 0.75: rewrite, at most twice", 16, (xw + xj) / 2, 178, t["lost"], anchor="middle")
    b += text("The first rewrite raised the mean score", 18, 40, 158, t["ink"])
    b += text("from 0.70 to 0.84 (14 drafts).", 18, 40, 182, t["ink"], BOLD)
    svg("insureclear", theme, 900, 210, b, IC_TITLE)

    b = ""
    for i, (a, d) in enumerate(zip(AGENTS, DOES)):
        y = 24 + i * 62
        b += box(24, y, 268, 46, i > 2)
        b += text(a, 18, 40, y + 29, t["ink"], BOLD) + text(d, 15, 280, y + 29, t["soft"], anchor="end")
        if i < 4:
            b += head(152, y + 50, "l6 6l6 -6", t["soft"])
    yw, yj = 24 + 3 * 62 + 23, 24 + 4 * 62 + 23
    b += f'<path d="M294 {yj}H322V{yw}H302" fill="none" stroke="{t["lost"]}" stroke-width="2.5"/>' + head(307, yw - 6, "l-7 6l7 6", t["lost"])
    b += text("below", 15, 330, (yw + yj) / 2, t["lost"]) + text("0.75", 15, 330, (yw + yj) / 2 + 17, t["lost"])
    b += text("First rewrite: mean score 0.70 to 0.84", 17, 24, 362, t["ink"], BOLD)
    svg("insureclear-narrow", theme, 400, 388, b, IC_TITLE)


for name in THEMES:
    hero(name)
    conflictbench(name)
    conflictbench(name, narrow=True)
    insureclear(name)
print("wrote", len(list(OUT.glob("*.svg"))), "figures to", OUT)
