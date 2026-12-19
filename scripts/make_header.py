# Builds assets/header-light.svg and assets/header-dark.svg
import base64, io, sys
from fontTools.ttLib import TTFont
from fontTools import subset

OUT = sys.argv[1]
INTER_B = "/Applications/StarUML.app/Contents/Resources/resources/fonts/Inter/Inter-Bold.ttf"
INTER_R = "/Applications/StarUML.app/Contents/Resources/resources/fonts/Inter/Inter-Regular.ttf"
MONO = "/Applications/Android Studio.app/Contents/jbr/Contents/Home/lib/fonts/JetBrainsMono-Regular.ttf"

W, H, PAD = 1200, 330, 64

EYEBROW = "COMPUTER SCIENCE  ·  BMS COLLEGE OF ENGINEERING  ·  CLASS OF 2028"
NAME = "Priyanshu Sharan"
TAGLINE = "AI agents, ML models and mobile apps. Built, then measured."
FACTS = ["6 AWARDS IN 2026", "10 LIVE DEMOS", "27 PUBLIC REPOS"]
OPEN = "OPEN TO SWE / ML INTERNSHIPS"

THEMES = {
    "light": dict(bg="#FAF8F4", border="#E4DFD5", ink="#15171C", muted="#6A6F79", faint="#B9B4AA", accent="#D4460E", rule="#E4DFD5"),
    "dark":  dict(bg="#11151B", border="#262C35", ink="#EDEBE6", muted="#8E949E", faint="#4A515C", accent="#FF7A3D", rule="#262C35"),
}

def font_data(path, text):
    opts = subset.Options(); opts.flavor = "woff"; opts.layout_features = ["kern", "liga", "calt"]
    opts.name_IDs = ["*"]; opts.notdef_outline = True
    f = TTFont(path); s = subset.Subsetter(opts); s.populate(text=text); s.subset(f)
    buf = io.BytesIO(); f.flavor = "woff"; f.save(buf)
    return base64.b64encode(buf.getvalue()).decode()

def width(path, text, size, tracking=0.0):
    f = TTFont(path); cmap = f.getBestCmap(); hm = f["hmtx"]; upm = f["head"].unitsPerEm
    return sum(hm[cmap[ord(c)]][0] for c in text) * size / upm + tracking * (len(text) - 1)

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

# fonts
fb = font_data(INTER_B, NAME)
fr = font_data(INTER_R, TAGLINE)
fm = font_data(MONO, EYEBROW + "".join(FACTS) + OPEN + "/")

# figure-eight (three-body choreography): points for the three bodies
SEGS = [((0,0),(40,-62),(140,-62),(140,0)), ((140,0),(140,62),(40,62),(0,0)),
        ((0,0),(-40,-62),(-140,-62),(-140,0)), ((-140,0),(-140,62),(-40,62),(0,0))]
def bez(p, t):
    (x0,y0),(x1,y1),(x2,y2),(x3,y3) = p; u = 1-t
    return (u**3*x0+3*u*u*t*x1+3*u*t*t*x2+t**3*x3, u**3*y0+3*u*u*t*y1+3*u*t*t*y2+t**3*y3)
def at(s):
    s %= 4; i = int(s); return bez(SEGS[i], s - i)
FIG8 = "M 0 0 C 40 -62, 140 -62, 140 0 C 140 62, 40 62, 0 0 C -40 -62, -140 -62, -140 0 C -140 62, -40 62, 0 0 Z"

name_size, name_track = 82, -2.2
name_w = width(INTER_B, NAME, name_size, name_track)
mark_scale = 0.78
mark_cx = W - PAD - 140 * mark_scale
mark_cy = 140
assert PAD + name_w < mark_cx - 140 * mark_scale - 24, (PAD + name_w, mark_cx)

open_size = 14
open_w = width(MONO, OPEN, open_size, 1.4)

def build(theme):
    t = THEMES[theme]
    bodies = [at(0.35), at(0.35 + 4/3), at(0.35 + 8/3)]
    body_cols = [t["accent"], t["ink"], t["muted"]]
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{5.5/mark_scale:.1f}" fill="{c}"/>' for (x, y), c in zip(bodies, body_cols))

    # facts row
    fx = PAD; parts = []
    for i, f in enumerate(FACTS):
        parts.append(f'<text x="{fx:.1f}" y="290" class="m" fill="{t["ink"]}">{esc(f)}</text>')
        fx += width(MONO, f, 14, 1.4)
        if i < len(FACTS) - 1:
            parts.append(f'<text x="{fx + 16:.1f}" y="290" class="m" fill="{t["faint"]}">/</text>')
            fx += 16 + width(MONO, "/", 14) + 16
    ox = W - PAD - open_w
    parts.append(f'<circle cx="{ox - 14:.1f}" cy="285" r="4" fill="{t["accent"]}"/>')
    parts.append(f'<text x="{ox:.1f}" y="290" class="m" fill="{t["accent"]}">{esc(OPEN)}</text>')

    alt = f"{NAME}. Computer Science at BMS College of Engineering, class of 2028. {TAGLINE} {', '.join(f.lower() for f in FACTS)}. Open to software engineering and machine learning internships."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(alt)}">
  <title>{esc(alt)}</title>
  <style>
    @font-face {{ font-family: "PSB"; src: url(data:font/woff;base64,{fb}) format("woff"); }}
    @font-face {{ font-family: "PSR"; src: url(data:font/woff;base64,{fr}) format("woff"); }}
    @font-face {{ font-family: "PSM"; src: url(data:font/woff;base64,{fm}) format("woff"); }}
    .n {{ font-family: "PSB", Inter, -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; font-weight: 700; font-size: {name_size}px; letter-spacing: {name_track}px; font-kerning: normal; }}
    .t {{ font-family: "PSR", Inter, -apple-system, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 24px; font-kerning: normal; }}
    .m {{ font-family: "PSM", "JetBrains Mono", ui-monospace, Menlo, Consolas, monospace; font-size: 14px; letter-spacing: 1.4px; }}
  </style>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="16" fill="{t["bg"]}" stroke="{t["border"]}"/>
  <text x="{PAD}" y="74" class="m" fill="{t["muted"]}">{esc(EYEBROW)}</text>
  <text x="{PAD - 4}" y="160" class="n" fill="{t["ink"]}">{esc(NAME)}</text>
  <text x="{PAD}" y="210" class="t" fill="{t["muted"]}">{esc(TAGLINE)}</text>
  <g transform="translate({mark_cx:.1f} {mark_cy}) scale({mark_scale})">
    <path d="{FIG8}" fill="none" stroke="{t["faint"]}" stroke-width="{1.4/mark_scale:.2f}"/>
    {dots}
  </g>
  <line x1="{PAD}" y1="248.5" x2="{W - PAD}" y2="248.5" stroke="{t["rule"]}"/>
  {''.join(parts)}
</svg>
"""

for th in THEMES:
    open(f"{OUT}/header-{th}.svg", "w").write(build(th))
print("name ends", round(PAD + name_w), "mark from", round(mark_cx - 140*mark_scale))
