import sys, os
out = sys.argv[1]
SEQ = ["0","3","2","D","L","-","2","1","D","3","1","D","S","1"]
# segments a b c d e f g from the project's truth table
SEG = {
 "0":"1111110","3":"1111001","2":"1101101","D":"1111110","L":"0001110",
 "-":"0000001","1":"0110000","S":"1011011",
}
COLORS = ["#ff1744","#ff6d00","#ffd600","#00e676","#00e5ff","#2979ff","#d500f9",
          "#ff4081","#ff9100","#c6ff00","#1de9b6","#00b0ff","#651fff","#f50057"]
N = len(SEQ)

def seg_polys(x, y, w, h, t):
    """Return 7 hexagon point strings (a..g) for a digit at x,y of size w,h, thickness t."""
    g = t * 0.15
    hh = h / 2
    def hseg(cx0, cy, length):
        x0, x1 = cx0 + g, cx0 + length - g
        return f"{x0},{cy} {x0+t/2},{cy-t/2} {x1-t/2},{cy-t/2} {x1},{cy} {x1-t/2},{cy+t/2} {x0+t/2},{cy+t/2}"
    def vseg(cx, cy0, length):
        y0, y1 = cy0 + g, cy0 + length - g
        return f"{cx},{y0} {cx+t/2},{y0+t/2} {cx+t/2},{y1-t/2} {cx},{y1} {cx-t/2},{y1-t/2} {cx-t/2},{y0+t/2}"
    sk = 0  # no skew, keep it clean
    return [
        hseg(x, y, w),            # a
        vseg(x + w, y, hh),       # b
        vseg(x + w, y + hh, hh),  # c
        hseg(x, y + h, w),        # d
        vseg(x, y + hh, hh),      # e
        vseg(x, y, hh),           # f
        hseg(x, y + hh, w),       # g
    ]

def kf(name, values, prop):
    parts = []
    for i, v in enumerate(values):
        parts.append(f"{i*100/N:.4f}%{{{prop}:{v}}}")
    parts.append(f"100%{{{prop}:{values[-1]}}}")
    return f"@keyframes {name}{{{''.join(parts)}}}"

STEP = 0.9
DUR = STEP * N

def header():
    W, H = 1200, 320
    css = []
    # big digit animation
    for s in range(7):
        vals = [SEG[c][s] for c in SEQ]
        css.append(kf(f"s{s}", vals, "opacity"))
    css.append(kf("hue", COLORS, "fill"))
    css.append(kf("glow", COLORS, "stop-color"))
    # strip highlight cursor
    sx0, sw = 470, 48
    css.append(kf("cur", [f"translateX({i*sw}px)" for i in range(N)], "transform"))
    css.append(kf("curc", COLORS, "stroke"))
    anim = f"{DUR}s step-end infinite"
    css.append(f".lit{{animation:hue {anim}}}")
    for s in range(7):
        css.append(f".s{s}{{animation:s{s} {anim},hue {anim}}}")
    css.append(".title{font:800 46px 'Segoe UI',Verdana,sans-serif;letter-spacing:6px}")
    css.append(".sub{font:500 20px 'Segoe UI',Verdana,sans-serif;fill:#b0bec5;letter-spacing:2px}")
    css.append(".tag{font:700 15px Consolas,'Courier New',monospace;fill:#eceff1}")
    css.append("@keyframes pulse{0%,100%{opacity:.35}50%{opacity:.9}}.dp{animation:pulse 1.8s ease-in-out infinite}")
    css.append("@keyframes shift{0%{stop-color:#ff1744}25%{stop-color:#ffd600}50%{stop-color:#00e5ff}75%{stop-color:#d500f9}100%{stop-color:#ff1744}}")
    css.append("@keyframes shift2{0%{stop-color:#00e5ff}25%{stop-color:#d500f9}50%{stop-color:#ff1744}75%{stop-color:#ffd600}100%{stop-color:#00e5ff}}")
    css.append(".g1{animation:shift 8s linear infinite}.g2{animation:shift2 8s linear infinite}")

    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    o.append(f"<style>{''.join(css)}</style>")
    o.append('''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b0f1a"/><stop offset="0.55" stop-color="#151a33"/><stop offset="1" stop-color="#1f0b2e"/></linearGradient>
<linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop class="g1" offset="0" stop-color="#ff1744"/><stop class="g2" offset="1" stop-color="#00e5ff"/></linearGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M24 0H0V24" fill="none" stroke="#ffffff" stroke-opacity="0.04"/></pattern>
</defs>''')
    o.append(f'<rect width="{W}" height="{H}" rx="22" fill="url(#bg)"/>')
    o.append(f'<rect width="{W}" height="{H}" rx="22" fill="url(#grid)"/>')
    o.append(f'<rect x="3" y="3" width="{W-6}" height="{H-6}" rx="20" fill="none" stroke="url(#tg)" stroke-width="3"/>')
    # big display housing
    bx, by, bw, bh = 60, 40, 330, 240
    o.append(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="18" fill="#05070d" stroke="#2a3150" stroke-width="2"/>')
    o.append(f'<text x="{bx+16}" y="{by+26}" class="tag" fill-opacity=".6">7-SEG · CC</text>')
    polys = seg_polys(bx + 115, by + 40, 100, 160, 22)
    for p in polys:
        o.append(f'<polygon points="{p}" fill="#1a1f2e"/>')
    o.append('<g filter="url(#glow)">')
    for s, p in enumerate(polys):
        vals = ";".join(SEG[c][s] for c in SEQ)
        kts = ";".join(f"{i/N:.4f}" for i in range(N))
        o.append(f'<polygon class="lit" points="{p}" opacity="{SEG[SEQ[0]][s]}">'
                 f'<animate attributeName="opacity" calcMode="discrete" values="{vals}" keyTimes="{kts}" dur="{DUR}s" repeatCount="indefinite"/></polygon>')
    o.append('</g>')
    o.append(f'<circle class="dp lit" cx="{bx+250}" cy="{by+205}" r="9" filter="url(#soft)"/>')
    # pins
    for i in range(5):
        o.append(f'<rect x="{bx+95+i*32}" y="{by+bh}" width="8" height="16" rx="2" fill="#9e9e9e"/>')
    # title
    o.append(f'<text x="440" y="100" class="title" fill="url(#tg)">SEVEN SEGMENT DISPLAY</text>')
    o.append(f'<text x="442" y="136" class="sub">CSE231L · DIGITAL LOGIC DESIGN · NORTH SOUTH UNIVERSITY</text>')
    # strip of all chars
    sy = 170
    o.append(f'<rect x="{sx0-12}" y="{sy-14}" width="{N*sw+16}" height="102" rx="12" fill="#05070d" stroke="#2a3150"/>')
    for i, ch in enumerate(SEQ):
        ps = seg_polys(sx0 + i * sw + 6, sy, 26, 56, 7)
        for s, p in enumerate(ps):
            on = SEG[ch][s] == "1"
            col = COLORS[i] if on else "#1a1f2e"
            o.append(f'<polygon points="{p}" fill="{col}"{" filter=\"url(#soft)\"" if on else ""}/>')
        o.append(f'<text x="{sx0+i*sw+19}" y="{sy+80}" text-anchor="middle" class="tag" fill-opacity=".55">{i}</text>')
    vals = ";".join(f"{i*sw} 0" for i in range(N))
    kts = ";".join(f"{i/N:.4f}" for i in range(N))
    cols = ";".join(COLORS)
    o.append(f'<rect x="{sx0-6}" y="{sy-9}" width="{sw-4}" height="92" rx="8" fill="none" stroke-width="2.5" stroke="{COLORS[0]}">'
             f'<animateTransform attributeName="transform" type="translate" calcMode="discrete" values="{vals}" keyTimes="{kts}" dur="{DUR}s" repeatCount="indefinite"/>'
             f'<animate attributeName="stroke" calcMode="discrete" values="{cols}" keyTimes="{kts}" dur="{DUR}s" repeatCount="indefinite"/></rect>')
    # chips row
    chips = [("74151 MUX ×7", "#2979ff"), ("74107 JK ×2", "#00b8d4"), ("NE555 CLOCK", "#aa00ff"), ("MOD-14", "#ffab00")]
    cx = 440
    for label, col in chips:
        w = 18 + len(label) * 9.2
        o.append(f'<rect x="{cx}" y="285" width="{w}" height="26" rx="13" fill="{col}" fill-opacity=".18" stroke="{col}"/>')
        o.append(f'<text x="{cx+w/2}" y="303" text-anchor="middle" class="tag">{label}</text>')
        cx += w + 12
    o.append('</svg>')
    return "\n".join(o)

def strip():
    # static colorful strip of the whole sequence (for the objective section)
    cw, W, H = 64, 64 * N + 40, 160
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    o.append('<defs><filter id="s" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>')
    o.append(f'<rect width="{W}" height="{H}" rx="18" fill="#0b0f1a"/>')
    o.append("<style>.n{font:700 14px Consolas,monospace;fill:#90a4ae}.c{font:800 15px 'Segoe UI',Verdana,sans-serif}"
             "@keyframes on{0%,100%{opacity:1}50%{opacity:.55}}" + "".join(
                 f".d{i}{{animation:on 2.8s ease-in-out {i*0.2:.1f}s infinite}}" for i in range(N)) + "</style>")
    for i, ch in enumerate(SEQ):
        x = 20 + i * cw
        o.append(f'<rect x="{x+4}" y="14" width="{cw-8}" height="108" rx="10" fill="#05070d" stroke="{COLORS[i]}" stroke-opacity=".5"/>')
        ps = seg_polys(x + 18, 28, 28, 60, 8)
        o.append(f'<g class="d{i}">')
        for s, p in enumerate(ps):
            on = SEG[ch][s] == "1"
            o.append(f'<polygon points="{p}" fill="{COLORS[i] if on else "#1a1f2e"}"{" filter=\"url(#s)\"" if on else ""}/>')
        o.append('</g>')
        o.append(f'<text x="{x+cw/2}" y="114" text-anchor="middle" class="n">{i:X}</text>')
        o.append(f'<text x="{x+cw/2}" y="146" text-anchor="middle" class="c" fill="{COLORS[i]}">{ch}</text>')
    o.append('</svg>')
    return "\n".join(o)

def divider():
    W, H = 1200, 12
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    stops = "".join(f'<stop offset="{i/(len(COLORS)-1):.3f}" stop-color="{c}"/>' for i, c in enumerate(COLORS))
    o.append(f'<defs><linearGradient id="r" x1="0" x2="1">{stops}</linearGradient></defs>')
    o.append('<style>@keyframes m{from{transform:translateX(0)}to{transform:translateX(-1200px)}}.m{animation:m 6s linear infinite}</style>')
    o.append(f'<rect width="{W}" height="{H}" rx="6" fill="#0b0f1a"/>')
    o.append(f'<g class="m"><rect y="3" width="{W}" height="6" rx="3" fill="url(#r)"/><rect x="{W}" y="3" width="{W}" height="6" rx="3" fill="url(#r)"/></g>')
    o.append('</svg>')
    return "\n".join(o)

os.makedirs(out, exist_ok=True)
for name, fn in [("header.svg", header), ("sequence.svg", strip), ("divider.svg", divider)]:
    with open(os.path.join(out, name), "w") as f:
        f.write(fn())
print("ok")

def segmap():
    W, H = 170, 230
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    o.append(f'<rect width="{W}" height="{H}" rx="16" fill="#0b0f1a"/>')
    o.append("<style>.l{font:800 20px Consolas,monospace;fill:#fff}</style>")
    ps = seg_polys(45, 30, 80, 150, 20)
    cols = ["#ff1744","#ff9100","#ffd600","#00e676","#00e5ff","#2979ff","#d500f9"]
    pos = [(85,30),(125+16,68),(125+16,143),(85,180),(45-16,143),(45-16,68),(85,105)]
    for i,(p,c) in enumerate(zip(ps,cols)):
        o.append(f'<polygon points="{p}" fill="{c}"/>')
    for i,(x,y) in enumerate(pos):
        col = "#0b0f1a" if i in (0,3,6) else "#ffffff"
        o.append(f'<text x="{x}" y="{y+7}" text-anchor="middle" class="l" fill="{col}" style="fill:{col}">{"abcdefg"[i]}</text>')
    o.append('<text x="85" y="216" text-anchor="middle" style="font:700 13px Consolas,monospace;fill:#90a4ae">a b c d e f g</text>')
    o.append('</svg>')
    return "\n".join(o)
with open(os.path.join(out, "segment-map.svg"), "w") as f:
    f.write(segmap())
