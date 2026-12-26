# Tạo assets/header.svg (sáng) và assets/header-dark.svg (tối). Sửa phần cấu hình rồi chạy lại.
import random
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

NAME = "Trần Quang Hưng"
LAND = [0, 2, 5, 7, 9, 11, 13, 14]        # các chữ nhân vật đáp xuống
SKILLS = [("React", "blue"), ("Node.js", "green"), ("Mobile", "purple"), ("Database", "amber"), ("Docker", "red")]
PREFIX = "I build "
PHRASES = ["web apps with React", "APIs with Node.js and Express", "mobile apps with React Native"]

FONT = TTFont("C:/Windows/Fonts/segoeuib.ttf")
THEMES = {
  "header.svg": dict(ink="#1f2328", muted="#59636e", accent="#1a7f37", slot="#afb8c1", tag="#ffffff",
                     blue="#0969da", green="#1a7f37", purple="#8250df", amber="#9a6700", red="#cf222e"),
  "header-dark.svg": dict(ink="#f0f6fc", muted="#9198a1", accent="#3fb950", slot="#484f58", tag="#0d1117",
                     blue="#58a6ff", green="#3fb950", purple="#bc8cff", amber="#d29922", red="#ff7b72"),
}
W, H, X0, BASE, T = 1280, 392, 16, 302, 16.0
JUMP, REST, START = 0.64, 0.24, 0.9
HERO = 77                                 # chiều cao nhân vật
BADGE_Y = 36
upm, gs, cmap, hmtx = FONT["head"].unitsPerEm, FONT.getGlyphSet(), FONT.getBestCmap(), FONT["hmtx"]
n = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
adv = lambda ch, size: hmtx[cmap[ord(ch)]][0] * size / upm
width = lambda t, size: sum(adv(c, size) for c in t)

def bounds(ch, size):
    b = BoundsPen(gs); gs[cmap[ord(ch)]].draw(b); return [v * size / upm for v in b.bounds]
def path(t, x, y, size):
    p, s = SVGPathPen(gs, ntos=n), size / upm
    for c in t:
        gs[cmap[ord(c)]].draw(TransformPen(p, (s, 0, 0, -s, x, y))); x += adv(c, size)
    return p.getCommands()

css = []
def kf(name, frames):
    """frames: (giây, khai báo css). Tự thêm mốc 0 và T."""
    frames = sorted(frames, key=lambda f: f[0])
    if frames[0][0] > 0: frames.insert(0, (0, frames[0][1]))
    if frames[-1][0] < T: frames.append((T, frames[-1][1]))
    css.append(f"@keyframes {name}{{" + "".join(f"{f[0]/T*100:.2f}%{{{f[1]}}}" for f in frames) + f"}}.{name}{{animation:{name} {n(T)}s linear infinite}}")

HERO_ART = '''<g stroke="#1b2a4a" stroke-width="2" stroke-linejoin="round" stroke-linecap="round">
<path class="cape" d="M-8-31C-16-24-20-14-23-4Q-16-7-12-3Q-6-7 0-3Q6-7 12-3Q16-7 23-4C20-14 16-24 8-31Z" fill="#2f6fed"/>
<path d="M-8-12V-2H-1V-10H1V-2H8V-12Z" fill="#fff"/><path d="M-9-1H-2M2-1H9" stroke-width="4"/>
<path d="M-9-29H9L10-11H-10Z" fill="#fff"/><path d="M-3-29L0-26L3-29L1.5-17L0-15L-1.5-17Z" fill="#e5484d" stroke-width="1"/>
<circle cy="-40" r="12" fill="#ffe3c8"/><path d="M-12-41Q-12-50 0-50T12-41L8-46L5-42L1-47L-3-42L-7-46Z" fill="#1b2a4a" stroke-width="1"/>
<g class="eye"><path d="M-5-38V-36M5-38V-36" stroke-width="3"/></g><circle cx="5" cy="-37" r="4.6" fill="#bfe3ff" fill-opacity=".45" stroke="#d99a1c" stroke-width="1.6"/>
<path d="M-3-32Q0-30 3-32" fill="none" stroke-width="1.6"/>
<path d="M-10-50L-11-69Q0-72 11-69L10-50Z" fill="#fff"/><path d="M-10.3-55H10.3L10-50H-10Z" fill="#2f6fed" stroke-width="1"/><ellipse cy="-49.5" rx="17" ry="3.4" fill="#fff"/></g>'''
GEM = '<g stroke="#1b2a4a" stroke-width="1.6" stroke-linejoin="round"><path d="M-8-9H8L14-1L0 14L-14-1Z" fill="#38d6e8"/><path d="M-14-1H14M-8-9L-5-1L0 14L5-1L8-9M-5-1L0-9L5-1" fill="none" stroke-width="1.1"/></g>'

def build(c):
    css.clear(); rnd = random.Random(1412)
    size = min(150, 150 * (W - 2 * X0) / width(NAME, 150))
    # vị trí từng chữ
    xs, cx, tops = [], [], []
    x = X0 + (W - 2 * X0 - width(NAME, size)) / 2
    for ch in NAME:
        xs.append(x)
        if ch == " ": cx.append(x); tops.append(BASE)
        else:
            b = bounds(ch, size); cx.append(x + (b[0] + b[2]) / 2); tops.append(BASE - b[3])
        x += adv(ch, size)
    # hành trình của nhân vật
    pts = [(-60, BASE)] + [(cx[i], tops[i] + 2) for i in LAND]
    fx, fy, sq, landed, apex = [(0, f"transform:translateX({n(pts[0][0])}px)")], [], [], {}, []
    t = START
    for k in range(1, len(pts)):
        (x1, y1), (x2, y2) = pts[k-1], pts[k]
        badge = 2 <= k < 2 + len(SKILLS)
        ya = BADGE_Y + 12 + HERO if badge else min(y1, y2) - 48
        fx += [(t, f"transform:translateX({n(x1)}px)"), (t + JUMP, f"transform:translateX({n(x2)}px)")]
        fy += [(t, f"transform:translateY({n(y1)}px);animation-timing-function:cubic-bezier(.2,.6,.5,1)"),
               (t + JUMP/2, f"transform:translateY({n(ya)}px);animation-timing-function:cubic-bezier(.5,0,.8,.4)"),
               (t + JUMP, f"transform:translateY({n(y2)}px)")]
        sq += [(t, "transform:none"), (t + .1, "transform:scale(.92,1.1)"), (t + JUMP - .02, "transform:none"),
               (t + JUMP + .07, "transform:scale(1.14,.82)"), (t + JUMP + .2, "transform:none")]
        apex.append((t + JUMP/2, (x1 + x2) / 2)); landed[LAND[k-1]] = t + JUMP
        t += JUMP + REST
    got = landed[LAND[-1]]; hx, hy = pts[-1]; gone = T - 1.5
    hops = [got + .7, got + 1.5, got + 3.4]
    for h in hops:
        fy += [(h, f"transform:translateY({n(hy)}px);animation-timing-function:ease-out"),
               (h + .25, f"transform:translateY({n(hy-34)}px);animation-timing-function:ease-in"), (h + .5, f"transform:translateY({n(hy)}px)")]
    fx.append((T - .01, f"transform:translateX({n(hx)}px)")); fx.append((T, f"transform:translateX({n(pts[0][0])}px)"))
    fy.append((T - .01, f"transform:translateY({n(hy)}px)")); fy.append((T, f"transform:translateY({n(BASE)}px)"))
    kf("hx", fx); kf("hy", fy)
    sq += [(gone, "transform:none;opacity:1"), (gone + .12, "transform:scale(1.2,.8);opacity:1"), (gone + .3, "transform:scale(0,1.3);opacity:0"),
           (T - .005, "transform:scale(0);opacity:0"), (T, "transform:none;opacity:1")]
    kf("sq", sq)
    # viên ngọc: nằm trên chữ cuối, rồi được giơ lên
    up = -HERO - 22
    gy = [(0, f"transform:translate({n(hx)}px,{n(hy-16)}px)"), (got - .12, f"transform:translate({n(hx)}px,{n(hy-16)}px);animation-timing-function:ease-out"),
          (got + .25, f"transform:translate({n(hx)}px,{n(hy+up)}px) scale(1.35)")]
    for h in hops:
        gy += [(h, f"transform:translate({n(hx)}px,{n(hy+up)}px) scale(1.35);animation-timing-function:ease-out"),
               (h + .25, f"transform:translate({n(hx)}px,{n(hy+up-34)}px) scale(1.35);animation-timing-function:ease-in"),
               (h + .5, f"transform:translate({n(hx)}px,{n(hy+up)}px) scale(1.35)")]
    gy += [(gone, f"transform:translate({n(hx)}px,{n(hy+up)}px) scale(1.35)"), (gone + .3, f"transform:translate({n(hx)}px,{n(hy+up)}px) scale(0)"),
           (T - .5, f"transform:translate({n(hx)}px,{n(hy-16)}px) scale(0)"), (T, f"transform:translate({n(hx)}px,{n(hy-16)}px)")]
    kf("gem", gy)
    css.append(".cape{animation:cape .7s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 0}@keyframes cape{from{transform:skewX(-7deg)}to{transform:skewX(7deg) scaleX(1.08)}}"
               ".eye{animation:eye 3.1s infinite;transform-origin:0 -37px}@keyframes eye{0%,93%,100%{transform:none}96%{transform:scaleY(.1)}}"
               ".fl{animation:fl 1.5s ease-in-out infinite alternate}@keyframes fl{from{transform:translateY(-3px)}to{transform:translateY(3px)}}"
               ".lt{transform-box:fill-box;transform-origin:50% 100%}")
    o = []
    # chữ tên: lún khi bị đạp + làn sóng khi lấy được ngọc
    for i, ch in enumerate(NAME):
        if ch == " ": continue
        f = []
        if i in landed:
            a = landed[i]
            f += [(a - .02, "transform:none"), (a + .08, "transform:scale(1.05,.86)"), (a + .24, "transform:scale(.98,1.06)"), (a + .4, "transform:none")]
        w = got + 1.0 + (len(NAME) - 1 - i) * .06 if i != LAND[-1] else None
        if w: f += [(w, "transform:none"), (w + .17, "transform:translateY(-16px)"), (w + .36, "transform:none")]
        kf(f"l{i}", f)
        o.append(f'<path class="lt l{i}" fill="{c["ink"]}" d="{path(ch, xs[i], BASE, size)}"/>')
    # khay kỹ năng
    ty, bs, gap = 366, 17, 8
    ws = [width(s, bs) + 22 for s, _ in SKILLS]
    sx = W - X0 - sum(ws) - gap * (len(ws) - 1)
    o.append(f'<path fill="{c["muted"]}" d="{path("skills", sx - width("skills", bs) - 12, ty + 6, bs)}"/>')
    for k, ((s, col), w) in enumerate(zip(SKILLS, ws)):
        tx = sx + w / 2; ta, ax = apex[k + 1]
        o.append(f'<rect x="{n(sx)}" y="{ty-13}" width="{n(w)}" height="26" rx="13" fill="none" stroke="{c["slot"]}" stroke-width="1.5" stroke-dasharray="4 4"/>')
        at = lambda x, y, z: f"transform:translate({n(x)}px,{n(y)}px) scale({z})"
        s0 = .15 + k * .08
        kf(f"k{k}", [(0, at(ax, BADGE_Y, 0)), (s0, at(ax, BADGE_Y, 0)), (s0 + .3, at(ax, BADGE_Y, 1.15)), (s0 + .5, at(ax, BADGE_Y, 1)),
            (ta, at(ax, BADGE_Y, 1)), (ta + .12, at(ax, BADGE_Y - 12, 1.35) + ";animation-timing-function:cubic-bezier(.5,0,.3,1)"),
            (ta + .8, at(tx, ty, 1)), (T - .9, at(tx, ty, 1)), (T - .6, at(tx, ty, 0)), (T, at(ax, BADGE_Y, 0))])
        o.append(f'<g class="k{k}" transform="translate({n(ax)} {BADGE_Y})"><rect x="{n(-w/2)}" y="-13" width="{n(w)}" height="26" rx="13" fill="{c[col]}"/>'
                 f'<path fill="{c["tag"]}" d="{path(s, -w/2 + 11, 6, bs)}"/></g>')
        sx += w + gap
    # pháo giấy
    cols = [c[k] for k in ("blue", "green", "purple", "amber", "red")]
    for q in range(26):
        dx, dy, r = rnd.uniform(-430, 90), rnd.uniform(-95, -10), rnd.randint(200, 700)
        a = got + .25; px, py = hx, hy + up
        kf(f"q{q}", [(0, "opacity:0"), (a, f"opacity:0;transform:translate({n(px)}px,{n(py)}px)"),
            (a + .02, f"opacity:1;transform:translate({n(px)}px,{n(py)}px);animation-timing-function:cubic-bezier(.1,.7,.4,1)"),
            (a + .8, f"opacity:1;transform:translate({n(px+dx)}px,{n(max(12, py+dy))}px) rotate({r}deg);animation-timing-function:ease-in"),
            (a + 2.3 + rnd.random() * .5, f"opacity:0;transform:translate({n(px+dx*1.1)}px,{n(py+190)}px) rotate({r*2}deg)"), (T, "opacity:0")])
        o.append(f'<rect class="q{q}" opacity="0" x="-4" y="-3" width="{rnd.choice([7,9])}" height="6" rx="1" fill="{cols[q%5]}"/>')
    # nhân vật, ngọc, khói biến mất
    o.append(f'<g class="gem" transform="translate({n(hx)} {n(hy-16)})"><g class="fl">{GEM}</g></g>')
    o.append(f'<g class="hx" transform="translate({n(pts[1][0])} 0)"><g class="hy" transform="translate(0 {n(pts[1][1])})"><g class="sq"><g transform="scale(1.08)">{HERO_ART}</g></g></g></g>')
    for q, (dx, dy, r) in enumerate([(0, -40, 26), (-24, -20, 18), (24, -22, 19), (-16, -62, 17), (18, -64, 15)]):
        kf(f"s{q}", [(0, "opacity:0"), (gone + .08, f"opacity:0;transform:translate({n(hx)}px,{n(hy-35)}px) scale(.2)"),
            (gone + .25, f"opacity:.9;transform:translate({n(hx+dx*.7)}px,{n(hy+dy)}px) scale(1)"),
            (gone + .9, f"opacity:0;transform:translate({n(hx+dx*1.5)}px,{n(hy+dy-22)}px) scale(1.3)"), (T, "opacity:0")])
        o.append(f'<circle class="s{q}" opacity="0" r="{r}" fill="{c["slot"]}"/>')
    # dòng chữ gõ máy, khớp đúng một vòng lặp T
    size, base = 30, 374
    o.append(f'<path fill="{c["muted"]}" d="{path(PREFIX, X0, base, size)}"/>')
    x = X0 + width(PREFIX, size); chars = sum(map(len, PHRASES))
    hold = (T - chars * .09 - .2 * len(PHRASES)) / len(PHRASES)
    t, fr = 0.0, []
    for p, s in enumerate(PHRASES):
        ww = [width(s[:j], size) for j in range(len(s) + 1)]
        for j in range(1, len(s) + 1): fr.append((t, p, ww[j])); t += .06
        t += hold
        for j in range(len(s) - 1, -1, -1): fr.append((t, p, ww[j])); t += .03
        t += .2
    kt = ";".join(f"{f[0]/T:.5f}" for f in fr)
    anim = lambda a, v: f'<animate attributeName="{a}" calcMode="discrete" dur="{n(T)}s" repeatCount="indefinite" keyTimes="{kt}" values="{";".join(v)}"/>'
    for p, s in enumerate(PHRASES):
        o.append(f'<clipPath id="c{p}"><rect x="{n(x)}" y="335" width="{n(width(s, size) if p == 0 else 0)}" height="57">'
                 + anim("width", [n(f[2]) if f[1] == p else "0" for f in fr]) + f'</rect></clipPath><path clip-path="url(#c{p})" fill="{c["accent"]}" d="{path(s, x, base, size)}"/>')
    o.append(f'<rect x="{n(x + width(PHRASES[0], size) + 3)}" y="347" width="3" height="34" fill="{c["ink"]}">' + anim("x", [n(x + f[2] + 3) for f in fr])
             + '<animate attributeName="opacity" calcMode="discrete" values="1;0" dur="1s" repeatCount="indefinite"/></rect>')
    style = "".join(css) + "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME}"><title>{NAME}</title><style>{style}</style>\n' + "\n".join(o) + "</svg>"

for f, c in THEMES.items():
    open("assets/" + f, "w", encoding="utf-8").write(build(c))
