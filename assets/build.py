"""
Draws the README pictures in the style of the portfolio site: black panels,
wide Archivo type, one orange signal colour. Each has a wide and a phone size.

Every number is copied from a public file; the source is noted beside it.
Needs Pillow, Microsoft Edge or Chrome, and a connection for the Archivo font.

  python assets/build.py [path/to/browser]
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
BROWSER = sys.argv[1] if len(sys.argv) > 1 else r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SCALE, WIDE, NARROW = 2, 880, 400

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&display=block');
:root{--stage:oklch(18% .003 100);--stage2:oklch(26% .004 100);--ink:oklch(97% .002 100);--muted:oklch(76% .004 100);
--rule:oklch(38% .004 100);--signal:oklch(68% .215 38);--black:oklch(16% .003 100)}
*{box-sizing:border-box;margin:0}body{font:500 19px/1.4 Archivo;color:var(--ink);-webkit-font-smoothing:antialiased}
.f{position:absolute;left:0;overflow:hidden;border-radius:24px;background:var(--stage);padding:40px}
.score,.drishya,.insureclear,.dealflow{border:1px solid var(--rule)}.n{padding:26px 24px;border-radius:20px;font-size:17.5px}
h2{font-weight:650;font-stretch:116%;font-size:46px;line-height:1.04;letter-spacing:-.03em}.n h2{font-size:33px}
b{font-weight:650}.m{color:var(--muted)}.num{font-weight:650;font-stretch:116%;letter-spacing:-.02em}

.hero{padding:0;background:radial-gradient(ellipse 80% 90% at 66% 34%,oklch(67% .003 100),oklch(38% .003 100) 58%,var(--black) 100%)}
.hero img{position:absolute;right:60px;bottom:0;height:500px}
.hero::after{content:"";position:absolute;inset:42% 0 0;background:linear-gradient(transparent,var(--black))}
.hero h1{position:absolute;z-index:2;left:34px;bottom:30px;font-weight:650;font-stretch:116%;font-size:147px;line-height:.8;letter-spacing:-.045em;white-space:nowrap}
.hero p{position:absolute;z-index:2;left:40px;bottom:196px;width:340px;font-size:28px;line-height:1.2;letter-spacing:-.02em}
.n.hero img{right:20px;height:auto;width:360px;bottom:-30px}.n.hero h1{left:20px;bottom:24px;font-size:65px}
.n.hero p{left:24px;bottom:98px;width:330px;font-size:23px}

.call{padding:0;display:grid;grid-template-columns:1fr 1fr}.call>div{padding:34px 38px;display:flex;flex-direction:column}
.call .a{background:#fff;color:var(--black);border:1px solid oklch(84% .003 100);border-right:0;border-radius:24px 0 0 24px}.call .a .m{color:oklch(42% .004 100)}.call .b{border:1px solid var(--rule);border-left:0;border-radius:0 24px 24px 0}
.call q{quotes:none;font-weight:620;font-size:32px;line-height:1.1;letter-spacing:-.025em}.call p{margin-top:auto}
.n.call{grid-template-columns:1fr;grid-template-rows:1fr 1fr}.n.call>div{padding:24px}.n.call q{font-size:26px}.n.call .a{border:1px solid oklch(84% .003 100);border-bottom:0;border-radius:20px 20px 0 0}.n.call .b{border:1px solid var(--rule);border-top:0;border-radius:0 0 20px 20px}

.bars{display:grid;gap:18px}.bars div{position:relative;height:46px;margin-top:6px;border-radius:12px;background:var(--stage2);overflow:hidden}
.bars i{position:absolute;inset:0 auto 0 0}.bars .num{position:absolute;top:50%;transform:translateY(-50%);font-size:27px;padding-left:14px}
.score{display:grid;grid-template-columns:290px 1fr;gap:44px;align-items:center}.score h2{font-size:38px}.score p{margin-top:14px}
.n.score{display:block}.n.score h2{font-size:33px;margin-bottom:22px}.n .bars{gap:14px;margin-top:20px}.n .bars div{height:42px}

.drishya{display:grid;grid-template:auto 1fr/minmax(0,1fr);gap:28px;padding-bottom:0}.drishya img{width:100%;border:1px solid var(--rule);border-bottom:0;border-radius:14px 14px 0 0}
.n.drishya img{width:640px;margin-left:-150px;border-radius:0}

.steps{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:30px}.steps div{background:var(--stage2);border-radius:14px;padding:16px 14px;line-height:1.2}
.steps b{display:block;font-size:18.5px;margin-bottom:5px}.steps span{font-size:16.5px;color:var(--muted)}.steps .on{background:var(--signal);color:var(--black)}.steps .on span{color:var(--black)}
.gain{display:flex;align-items:center;gap:22px;margin-top:26px}.gain .num{font-size:52px;line-height:1;white-space:nowrap}.gain p{max-width:470px}
.n .steps{grid-template-columns:1fr;gap:7px;margin-top:20px}.n .steps div{display:flex;justify-content:space-between;align-items:baseline;padding:11px 14px}.n .steps b{margin:0;font-size:17.5px}
.n .gain{display:block;margin-top:20px}.n .gain .num{font-size:42px;margin-bottom:8px}

.dealflow h2{font-size:44px}.n.dealflow h2{font-size:33px}.quote{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:30px}.quote div{background:var(--stage2);border-radius:14px;padding:20px 22px}
.quote .num{display:block;font-size:42px;line-height:1.1;margin:4px 0}.quote .old{background:#fff;color:var(--black)}.quote .old .m{color:oklch(42% .004 100)}
.quote .no{display:inline-block;margin-top:12px;padding:5px 14px;border-radius:99px;background:var(--signal);color:var(--black);font-weight:650}.quote .ok{background:var(--ink)}
.n .quote{grid-template-columns:1fr;gap:10px;margin-top:20px}.n .quote div{padding:16px 18px}.n .quote .num{font-size:34px}
"""


def bar(label, value, colour):
    return (f'<section>{label}<div><i style="width:{value:.1%};background:{colour}"></i>'
            f'<span class="num" style="left:{value:.1%}">{value:.2f}</span></div></section>')


portrait = (HERE / "source/portrait.webp").as_uri()
drishya = (HERE / "source/drishya.png").as_uri()

# name: (wide height, phone height, html)
FIGURES = {
    "hero": (520, 500, f'<img src="{portrait}"><p>I train small models to make decisions you can check.</p><h1>Harsh Jain</h1>'),
    # Case c1c6804c in Conflict_Bench data/test_v1.jsonl.
    "call": (300, 440, """<div class="a"><q>Bonuses company-wide will be paid as planned.</q><p><b>Senior Finance Director</b><br><span class="m">12 March</span></p></div>
        <div class="b"><q>Cancel this cycle’s spot bonuses company-wide.</q><p><b>Senior Regulatory Counsel</b><br><span class="m">2 March</span></p></div>"""),
    # Conflict_Bench README, "Results so far": 0.106, 0.682, 0.730.
    "score": (350, 456, '<div><h2>A one-line rule still beats my model</h2><p class="m">Average score out of 1 on 600 scenarios it never saw.</p></div><div class="bars">'
              + bar("Qwen2.5-3B before training", 0.106, "oklch(74% .004 100)")
              + bar("The same model after my training", 0.682, "var(--signal)")
              + bar("Always picking the newest memo", 0.730, "var(--ink)") + "</div>"),
    # docs/readme/live-view.png in drishya-dev/drishya.
    "drishya": (560, 420, f'<h2>Watch what the coding agent really did</h2><div><img src="{drishya}"></div>'),
    # Threshold and limit: Insureclear orchestrator/main.py. Gain: 14 rewritten drafts, 7 Nov 2026 pilot logs.
    "insureclear": (330, 530, '<h2>A weak letter goes back</h2><div class="steps">'
                    + "".join(f'<div class="{c}"><b>{a}</b><span>{d}</span></div>' for a, d, c in [
                        ("Auditor", "pulls out facts", ""), ("Analyst", "reads the policy", ""), ("Rule checker", "checks the rules", ""),
                        ("Writer", "drafts the letter", ""), ("Judge", "scores the draft", "on")])
                    + '</div><div class="gain"><span class="num">0.70 → 0.84</span><p class="m">Mean judge score after the first rewrite. Anything under 0.75 is sent back, at most twice.</p></div>'),
    "dealflow": (344, 500, """<h2>Nobody accepts yesterday’s price</h2><div class="quote">
        <div><b>The seller has moved on</b><span class="num">₹1,20,000</span><span class="m">Quote revision 4</span><br><span class="no ok">Current</span></div>
        <div class="old"><b>The customer clicks accept on</b><span class="num">₹1,10,000</span><span class="m">Quote revision 3</span><br><span class="no">Refused, out of date</span></div></div>"""),
}


def main():
    page, boxes, y = "", [], 0
    for name, (wide, narrow, html) in FIGURES.items():
        for suffix, w, h in (("", WIDE, wide), ("-phone", NARROW, narrow)):
            page += f'<div class="f {name}{" n" if suffix else ""}" style="top:{y}px;width:{w}px;height:{h}px">{html}</div>'
            boxes.append((name + suffix, y, w, h))
            y += h + 20
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        src, shot = Path(tmp, "page.html"), Path(tmp, "shot.png")
        src.write_text(f"<!doctype html><meta charset=utf-8><style>{CSS}</style>{page}", encoding="utf-8")
        subprocess.run([BROWSER, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--default-background-color=00000000", f"--force-device-scale-factor={SCALE}", f"--user-data-dir={tmp}/profile",
                        f"--window-size={WIDE},{y}", "--virtual-time-budget=4000", f"--screenshot={shot}", src.as_uri()],
                       capture_output=True, timeout=60)
        sheet = Image.open(shot).convert("RGBA")
        for name, top, w, h in boxes:
            sheet.crop((0, top * SCALE, w * SCALE, (top + h) * SCALE)).save(HERE / f"{name}.webp", quality=88, method=6)
    print("wrote", len(boxes), "pictures,", sum((HERE / f"{b[0]}.webp").stat().st_size for b in boxes) // 1024, "KB")


main()
