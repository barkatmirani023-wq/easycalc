#!/usr/bin/env python3
"""Generate one distinct SVG illustration per EasyCalc subtopic.

Why: 290 calculators shared only 11 category images, so a Mortgage page
and a Tax page showed the same picture. Now every calculator group gets
its own scene, so the picture on a card is the picture on the page it
opens. Run: python3 scripts/gen_topic_images.py
Output: public/images/topics/<key>.svg, 800x600 each, about 2-3 KB each.
No external hotlinks, no stock photos, no purchases. No text with
comma dot hyphen or underscore inside any image, only single words and
symbol glyphs.
"""
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "images", "topics")

def g(x, y, s, txt, col):
    return (f'<text x="{x}" y="{y}" font-size="{s}" font-weight="bold" '
            f'text-anchor="middle" fill="{col}" font-family="Arial,sans-serif">{txt}</text>')

def rect(x, y, w, h, fill, rx=0, op=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" opacity="{op}"/>'

def circ(cx, cy, r, fill, op=1):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" opacity="{op}"/>'

def poly(pts, fill, op=1):
    return f'<polygon points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="{fill}" opacity="{op}"/>'

def line(x1, y1, x2, y2, col, w=9):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" '
            f'stroke-width="{w}" stroke-linecap="round"/>')

def path(d, fill, op=1):
    return f'<path d="{d}" fill="{fill}" opacity="{op}"/>'

def coin(cx, cy, r, fill, txt="$"):
    return (circ(cx, cy, r, fill) + f'<circle cx="{cx}" cy="{cy}" r="{r-8}" fill="none" '
            f'stroke="#ffffff" stroke-width="4" opacity="0.8"/>' + g(cx, cy + r // 2, int(r * 0.9), txt, "#ffffff"))

def chart(pts, col):
    p = " ".join(f"{x},{y}" for x, y in pts)
    ds = "".join(circ(x, y, 9, col) for x, y in pts)
    return (f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="9" '
            f'stroke-linecap="round" stroke-linejoin="round"/>{ds}')

def bars(x0, base, heights, cols):
    out, x = [], x0
    for h, c in zip(heights, cols):
        out.append(rect(x, base - h, 56, h, c, 8))
        x += 74
    return "".join(out)

def house(cx, base, s, wall, roof):
    w = int(300 * s)
    return (poly([(cx - w // 2 - 30, base - 150 * s), (cx, base - 250 * s), (cx + w // 2 + 30, base - 150 * s)], roof)
            + rect(cx - w // 2, base - 150 * s, w, 150 * s, wall, 10)
            + rect(cx - 40 * s, base - 90 * s, 80 * s, 90 * s, "#7c2d12", 8)
            + rect(cx - w // 2 + 30, base - 120 * s, 70, 60, "#dbeafe", 8)
            + rect(cx + w // 2 - 100, base - 120 * s, 70, 60, "#dbeafe", 8))

def bank(cx, base, s, col):
    w = int(340 * s)
    cols = "".join(rect(cx - w // 2 + 20 + i * 80, base - 140 * s, 44, 140 * s, "#ffffff", 6) for i in range(4))
    return (poly([(cx - w // 2 - 30, base - 170 * s), (cx, base - 280 * s), (cx + w // 2 + 30, base - 170 * s)], col)
            + rect(cx - w // 2, base - 170 * s, w, 30, col)
            + cols + rect(cx - w // 2 - 10, base - 20, w + 20, 20, col))

def car(cx, base, s, col):
    return (rect(cx - 180 * s, base - 90 * s, 360 * s, 70 * s, col, 24)
            + poly([(cx - 120 * s, base - 90 * s), (cx - 60 * s, base - 160 * s), (cx + 90 * s, base - 160 * s), (cx + 140 * s, base - 90 * s)], col)
            + rect(cx - 90 * s, base - 145 * s, 130 * s, 50 * s, "#dbeafe", 8)
            + circ(cx - 110 * s, base, 42 * s, "#111827") + circ(cx - 110 * s, base, 18 * s, "#ffffff")
            + circ(cx + 110 * s, base, 42 * s, "#111827") + circ(cx + 110 * s, base, 18 * s, "#ffffff"))

def heart(cx, cy, s, col):
    return path(f"M{cx} {cy+60*s} C{cx-110*s} {cy-10*s} {cx-70*s} {cy-90*s} {cx} {cy-30*s} "
                f"C{cx+70*s} {cy-90*s} {cx+110*s} {cy-10*s} {cx} {cy+60*s} Z", col)

def drop(cx, cy, s, col):
    return path(f"M{cx} {cy-110*s} Q{cx+90*s} {cy+10*s} {cx+70*s} {cy+70*s} "
                f"Q{cx} {cy+120*s} {cx-70*s} {cy+70*s} Q{cx-90*s} {cy+10*s} {cx} {cy-110*s} Z", col)

def moon(cx, cy, r, col):
    return (circ(cx, cy, r, col) + circ(cx + r * 0.45, cy - r * 0.25, r * 0.85, "#ffffff", 0.95)
            + "".join(circ(x, y, 10, "#fbbf24") for x, y in [(620, 140), (660, 220), (580, 300)]))

def sun(cx, cy, r, col):
    rays = "".join(line(cx + int(150 * (1 if i % 2 == 0 else -1)) * 0 + 0, 0, 0, 0, col, 1) for i in range(0))
    out = [circ(cx, cy, r, col)]
    for ang in range(0, 360, 45):
        import math
        a = math.radians(ang)
        out.append(line(cx + int((r + 18) * math.cos(a)), cy + int((r + 18) * math.sin(a)),
                        cx + int((r + 55) * math.cos(a)), cy + int((r + 55) * math.sin(a)), col, 12))
    return "".join(out)

def flask(cx, cy, s, col, liquid="#22d3ee"):
    return (path(f"M{cx-60*s} {cy-120*s} L{cx-60*s} {cy-20*s} L{cx-130*s} {cy+110*s} "
                f"Q{cx-140*s} {cy+140*s} {cx-100*s} {cy+140*s} L{cx+100*s} {cy+140*s} "
                f"Q{cx+140*s} {cy+140*s} {cx+130*s} {cy+110*s} L{cx+60*s} {cy-20*s} L{cx+60*s} {cy-120*s} Z", col)
            + path(f"M{cx-100*s} {cy+40*s} L{cx+100*s} {cy+40*s} L{cx+70*s} {cy+140*s} "
                   f"L{cx-70*s} {cy+140*s} Z", liquid))

def plane(cx, cy, s, col):
    return (poly([(cx - 180 * s, cy), (cx + 120 * s, cy - 60 * s), (cx + 180 * s, cy), (cx + 120 * s, cy + 60 * s)], col)
            + poly([(cx - 40 * s, cy - 20 * s), (cx + 40 * s, cy - 110 * s), (cx + 90 * s, cy - 20 * s)], col)
            + poly([(cx - 40 * s, cy + 20 * s), (cx + 20 * s, cy + 110 * s), (cx + 80 * s, cy + 20 * s)], col))

def pump(cx, base, s, col):
    return (rect(cx - 90 * s, base - 260 * s, 180 * s, 260 * s, col, 18)
            + rect(cx - 50 * s, base - 200 * s, 100 * s, 90 * s, "#ffffff", 10)
            + g(cx, base - 130 * s, 64 * s, "$", "#ffffff")
            + line(cx + 90 * s, base - 220 * s, cx + 150 * s, base - 120 * s, "#111827", 12))

def tag(cx, cy, s, col):
    return (poly([(cx - 120 * s, cy - 60 * s), (cx + 60 * s, cy - 60 * s), (cx + 130 * s, cy), (cx + 60 * s, cy + 60 * s), (cx - 120 * s, cy + 60 * s)], col)
            + circ(cx - 80 * s, cy, 18, "#ffffff"))

def clock(cx, cy, r, col):
    return (circ(cx, cy, r, "#ffffff") + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="10"/>'
            + line(cx, cy, cx, cy - r * 0.6, "#111827", 10) + line(cx, cy, cx + r * 0.45, cy + r * 0.3, "#111827", 10)
            + circ(cx, cy, 12, col))

def calendar(cx, cy, s, col):
    cells = "".join(rect(cx - 130 * s + (i % 4) * 72 * s, cy - 40 * s + (i // 4) * 72 * s, 56 * s, 56 * s, "#ffffff" if i % 2 == 0 else "#fbcfe8", 8) for i in range(8))
    return (rect(cx - 160 * s, cy - 130 * s, 320 * s, 260 * s, col, 18)
            + rect(cx - 160 * s, cy - 130 * s, 320 * s, 60 * s, "#9d174d", 18)
            + cells + rect(cx - 100 * s, cy - 160 * s, 18, 60, "#111827", 9) + rect(cx + 80 * s, cy - 160 * s, 18, 60, "#111827", 9))

def dumbbell(cx, cy, s, col):
    return (rect(cx - 160 * s, cy - 18 * s, 320 * s, 36 * s, "#374151", 18)
            + circ(cx - 170 * s, cy, 62 * s, col) + circ(cx + 170 * s, cy, 62 * s, col)
            + circ(cx - 250 * s, cy, 42 * s, col) + circ(cx + 250 * s, cy, 42 * s, col))

def person(cx, base, s, col):
    return (circ(cx, base - 220 * s, 62 * s, col) + rect(cx - 90 * s, base - 150 * s, 180 * s, 150 * s, col, 40)
            + line(cx - 80 * s, base - 40 * s, cx - 130 * s, base + 90 * s, col, 22)
            + line(cx + 80 * s, base - 40 * s, cx + 130 * s, base + 90 * s, col, 22))

def scale_body(cx, base, s, col):
    return (rect(cx - 130 * s, base - 30 * s, 260 * s, 30 * s, col, 12)
            + rect(cx - 20 * s, base - 160 * s, 40 * s, 140 * s, col)
            + circ(cx, base - 190 * s, 42 * s, "#ef4444")
            + g(cx - 90 * s, base - 90 * s, 44 * s, "kg", "#ffffff"))

def rocket(cx, cy, s, col):
    return (path(f"M{cx} {cy-140*s} Q{cx+80*s} {cy-40*s} {cx+60*s} {cy+60*s} L{cx-60*s} {cy+60*s} Q{cx-80*s} {cy-40*s} {cx} {cy-140*s} Z", col)
            + circ(cx, cy - 40 * s, 34 * s, "#ffffff")
            + poly([(cx - 60 * s, cy + 40 * s), (cx - 110 * s, cy + 130 * s), (cx - 40 * s, cy + 90 * s)], col)
            + poly([(cx + 60 * s, cy + 40 * s), (cx + 110 * s, cy + 130 * s), (cx + 40 * s, cy + 90 * s)], col)
            + poly([(cx - 25 * s, cy + 60 * s), (cx, cy + 150 * s), (cx + 25 * s, cy + 60 * s)], "#f59e0b"))

def doc(cx, cy, s, col):
    lines = "".join(rect(cx - 90 * s, cy - 60 * s + i * 44 * s, 180 * s, 16, "#ffffff", 8) for i in range(3))
    return rect(cx - 120 * s, cy - 130 * s, 240 * s, 260 * s, col, 16) + lines + g(cx, cy + 110 * s, 52 * s, "%", "#ffffff")

def briefcase(cx, cy, s, col):
    return (rect(cx - 150 * s, cy - 70 * s, 300 * s, 180 * s, col, 18)
            + rect(cx - 150 * s, cy - 70 * s, 300 * s, 56 * s, "#155e75", 18)
            + rect(cx - 50 * s, cy - 110 * s, 100 * s, 44 * s, col, 12)
            + rect(cx - 20 * s, cy + 10 * s, 40 * s, 40 * s, "#f59e0b", 8))

def tree(cx, base, s, col):
    return (rect(cx - 18 * s, base - 120 * s, 36 * s, 120 * s, "#92400e")
            + circ(cx, base - 190 * s, 95 * s, col) + circ(cx - 70 * s, base - 130 * s, 60 * s, col)
            + circ(cx + 70 * s, base - 130 * s, 60 * s, col)
            + coin(cx - 60 * s, base - 200 * s, 26, "#f59e0b") + coin(cx + 60 * s, base - 170 * s, 22, "#fbbf24"))

def piggy(cx, cy, s, col):
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{150*s}" ry="{95*s}" fill="{col}"/>'
            + circ(cx - 90 * s, cy - 95 * s, 22 * s, col) + poly([(cx - 110 * s, cy - 110 * s), (cx - 70 * s, cy - 110 * s), (cx - 90 * s, cy - 70 * s)], col)
            + circ(cx + 110 * s, cy - 20 * s, 14 * s, "#111827")
            + rect(cx - 120 * s, cy + 70 * s, 30 * s, 50 * s, col) + rect(cx + 90 * s, cy + 70 * s, 30 * s, 50 * s, col)
            + rect(cx - 20 * s, cy - 110 * s, 50 * s, 18 * s, "#111827", 9))

def gauge(cx, cy, r, col):
    return (f'<path d="M{cx-r} {cy} A{r} {r} 0 0 1 {cx+r} {cy}" fill="none" stroke="{col}" stroke-width="22" stroke-linecap="round"/>'
            + line(cx, cy, cx + int(r * 0.6), cy - int(r * 0.6), "#ef4444", 12) + circ(cx, cy, 16, "#111827"))

def globe(cx, cy, r, col):
    return (circ(cx, cy, r, col) + f'<ellipse cx="{cx}" cy="{cy}" rx="{r*0.45}" ry="{r}" fill="none" stroke="#ffffff" stroke-width="8"/>'
            + line(cx - r, cy, cx + r, cy, "#ffffff", 8)
            + path(f"M{cx-r*0.7} {cy-r*0.5} Q{cx} {cy-r*0.2} {cx+r*0.7} {cy-r*0.5}", "#ffffff"))

def wave(cx, cy, s, col):
    return (f'<path d="M{cx-200*s} {cy} Q{cx-100*s} {cy-90*s} {cx} {cy} T{cx+200*s} {cy}" '
            f'fill="none" stroke="{col}" stroke-width="14" stroke-linecap="round"/>'
            + f'<path d="M{cx-200*s} {cy+70*s} Q{cx-100*s} {cy-20*s} {cx} {cy+70*s} T{cx+200*s} {cy+70*s}" '
            f'fill="none" stroke="{col}" stroke-width="14" stroke-linecap="round" opacity="0.6"/>')

def bolt(cx, cy, s, col):
    return poly([(cx + 30 * s, cy - 140 * s), (cx - 60 * s, cy + 10 * s), (cx - 5 * s, cy + 10 * s),
                 (cx - 30 * s, cy + 140 * s), (cx + 60 * s, cy - 10 * s), (cx + 5 * s, cy - 10 * s)], col)

def gear(cx, cy, r, col):
    teeth = "".join(rect(cx - 14, cy - r - 22, 28, 44, col, 8) for _ in [0])
    import math
    parts = []
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        x, y = cx + int(r * 0.92 * math.cos(a)), cy + int(r * 0.92 * math.sin(a))
        parts.append(f'<rect x="{x-16}" y="{y-16}" width="32" height="32" rx="8" fill="{col}" transform="rotate({ang} {x} {y})"/>')
    return "".join(parts) + circ(cx, cy, r * 0.72, col) + circ(cx, cy, r * 0.3, "#ffffff")

def cake(cx, base, s, col):
    return (rect(cx - 140 * s, base - 110 * s, 280 * s, 110 * s, col, 14)
            + rect(cx - 100 * s, base - 170 * s, 200 * s, 70 * s, "#f472b6", 14)
            + "".join(line(cx - 90 * s + i * 60 * s, base - 210 * s, cx - 90 * s + i * 60 * s, base - 170 * s, "#f59e0b", 10) for i in range(4))
            + "".join(circ(cx - 90 * s + i * 60 * s, base - 220 * s, 12, "#f59e0b") for i in range(4)))

def paint_roller(cx, cy, s, col):
    return (rect(cx - 160 * s, cy - 60 * s, 220 * s, 90 * s, col, 16)
            + line(cx + 60 * s, cy - 15 * s, cx + 60 * s, cy + 90 * s, "#374151", 14)
            + line(cx + 60 * s, cy + 90 * s, cx + 160 * s, cy + 90 * s, "#374151", 14)
            + line(cx + 160 * s, cy + 90 * s, cx + 160 * s, cy + 150 * s, "#92400e", 18))

def brick_wall(cx, cy, s, col):
    rows = []
    for r in range(4):
        for i in range(3):
            x = cx - 180 * s + i * 125 * s + (60 * s if r % 2 else 0)
            rows.append(rect(x, cy - 140 * s + r * 72 * s, 115 * s, 60 * s, col if (i + r) % 2 == 0 else "#dc2626", 6))
    return "".join(rows)

def tile_grid(cx, cy, s, cols):
    out = []
    for r in range(3):
        for i in range(3):
            out.append(rect(cx - 150 * s + i * 105 * s, cy - 150 * s + r * 105 * s, 95 * s, 95 * s, cols[(r + i) % len(cols)], 10))
    return "".join(out)

def pot(cx, base, s, col):
    return (path(f"M{cx-150*s} {base-160*s} L{cx+150*s} {base-160*s} L{cx+120*s} {base} Q{cx+120*s} {base+20*s} {cx+100*s} {base+20*s} L{cx-100*s} {base+20*s} Q{cx-120*s} {base+20*s} {cx-120*s} {base} Z", col)
            + rect(cx - 170 * s, base - 170 * s, 40 * s, 30 * s, col, 10) + rect(cx + 130 * s, base - 170 * s, 40 * s, 30 * s, col, 10)
            + "".join(circ(cx - 60 * s + i * 60 * s, base - 220 * s, 14, "#ffffff", 0.9) for i in range(3)))

def book(cx, cy, s, col):
    return (rect(cx - 150 * s, cy - 110 * s, 300 * s, 220 * s, col, 14)
            + rect(cx - 10 * s, cy - 110 * s, 20 * s, 220 * s, "#ffffff", 4)
            + g(cx - 80 * s, cy + 20 * s, 72 * s, "A", "#ffffff") + g(cx + 80 * s, cy + 20 * s, 72 * s, "+", "#ffffff"))

def pickaxe(cx, cy, s, col):
    return (line(cx - 60 * s, cy - 60 * s, cx + 60 * s, cy + 140 * s, "#92400e", 18)
            + path(f"M{cx-140*s} {cy-80*s} Q{cx} {cy-170*s} {cx+140*s} {cy-80*s} Q{cx} {cy-110*s} {cx-140*s} {cy-80*s} Z", col))

def truck(cx, base, s, col):
    return (rect(cx - 200 * s, base - 140 * s, 260 * s, 140 * s, col, 12)
            + poly([(cx + 60 * s, base - 140 * s), (cx + 140 * s, base - 140 * s), (cx + 200 * s, base - 60 * s), (cx + 200 * s, base), (cx + 60 * s, base)], col)
            + rect(cx + 110 * s, base - 120 * s, 60 * s, 50 * s, "#dbeafe", 8)
            + circ(cx - 130 * s, base, 38 * s, "#111827") + circ(cx + 120 * s, base, 38 * s, "#111827"))

# --- Topic scenes: key -> (gradient dark, gradient light, bar, accent, scene) ---
# Each scene is drawn inside a white panel x70 y60 w660 h420, so the
# recognisable object sits in the centre band that survives card cropping.
T = {}
def add(key, c1, c2, bar, accent, scene):
    T[key] = (c1, c2, bar, accent, scene)

# Finance
add("mortgage", "#1d4ed8", "#60a5fa", "#2563eb", "#f59e0b",
    house(400, 430, 1.0, "#93c5fd", "#1d4ed8") + coin(620, 150, 46, "#f59e0b") + g(620, 168, 52, "$", "#ffffff"))
add("loan", "#0f172a", "#475569", "#0f172a", "#f59e0b",
    bank(400, 430, 1.0, "#1d4ed8") + coin(620, 130, 44, "#f59e0b"))
add("growth", "#059669", "#34d399", "#059669", "#f59e0b",
    tree(400, 430, 1.0, "#16a34a") + chart([(140, 380), (280, 330), (420, 350), (560, 270), (660, 290)], "#ffffff"))
add("savings", "#db2777", "#f472b6", "#db2777", "#f59e0b",
    piggy(400, 300, 1.0, "#f472b6") + coin(620, 150, 46, "#f59e0b"))
add("retirement", "#ea580c", "#fb923c", "#ea580c", "#f59e0b",
    sun(400, 230, 70, "#f59e0b") + rect(180, 380, 440, 50, "#16a34a", 25) + coin(560, 330, 40, "#ffffff", "$") + g(300, 360, 44, "65", "#ffffff"))
add("salary", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    briefcase(400, 280, 1.0, "#0e7490") + coin(620, 150, 44, "#f59e0b") + g(180, 170, 52, "$", "#ffffff"))
add("tax", "#7f1d1d", "#ef4444", "#7f1d1d", "#f59e0b",
    doc(400, 280, 1.0, "#b91c1c") + coin(620, 150, 44, "#f59e0b"))
add("tip", "#ea580c", "#fb923c", "#ea580c", "#16a34a",
    doc(330, 280, 0.9, "#ea580c") + tag(600, 380, 0.9, "#16a34a") + g(600, 398, 44, "%", "#ffffff"))
add("percent", "#7c3aed", "#c084fc", "#7c3aed", "#f59e0b",
    g(400, 330, 200, "%", "#7c3aed") + bars(140, 450, [50, 80, 110], ["#c084fc", "#a855f7", "#7c3aed"]))
add("invest", "#4338ca", "#818cf8", "#4338ca", "#16a34a",
    chart([(140, 380), (260, 300), (380, 340), (500, 240), (660, 280)], "#16a34a") + coin(400, 180, 58, "#f59e0b") + bars(140, 450, [60, 90, 70], ["#818cf8", "#6366f1", "#4338ca"]))
add("debt", "#991b1b", "#f87171", "#991b1b", "#f59e0b",
    rect(180, 150, 300, 180, "#dc2626", 18) + g(330, 270, 72, "$", "#ffffff") + line(520, 180, 660, 340, "#dc2626", 16) + line(660, 180, 520, 340, "#dc2626", 16) + g(590, 420, 44, "0", "#991b1b"))
# Math
add("percent-math", "#7c3aed", "#c084fc", "#7c3aed", "#f59e0b", g(400, 330, 200, "%", "#7c3aed") + circ(620, 150, 46, "#f59e0b") + g(620, 168, 52, "5", "#ffffff"))
add("fraction", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    g(400, 210, 110, "3", "#0e7490") + rect(220, 260, 360, 14, "#111827", 7) + g(400, 400, 110, "4", "#0e7490"))
add("scientific", "#111827", "#475569", "#111827", "#f59e0b",
    rect(240, 110, 320, 320, "#1e293b", 24) + rect(270, 140, 260, 70, "#dbeafe", 12) + g(400, 195, 48, "2+2", "#1e293b")
    + "".join(rect(270 + (i % 3) * 90, 240 + (i // 3) * 70, 70, 54, "#ffffff", 10) + g(305 + (i % 3) * 90, 278 + (i // 3) * 70, 32, d, "#1e293b") for i, d in enumerate(["7", "8", "9", "4", "5", "6"])))
add("circle", "#db2777", "#f472b6", "#db2777", "#f59e0b",
    circ(400, 270, 150, "#db2777") + circ(400, 270, 95, "#ffffff") + g(400, 300, 72, "π", "#db2777") + line(400, 270, 550, 270, "#111827", 8) + g(500, 250, 36, "r", "#111827"))
add("triangle", "#2563eb", "#60a5fa", "#2563eb", "#f59e0b",
    poly([(400, 120), (620, 420), (180, 420)], "#2563eb") + poly([(400, 190), (540, 390), (260, 390)], "#93c5fd") + g(400, 330, 56, "90°", "#ffffff"))
add("rectangle", "#059669", "#34d399", "#059669", "#f59e0b",
    rect(180, 150, 440, 260, "#059669", 16) + rect(230, 200, 340, 160, "#ffffff", 12) + g(400, 300, 64, "L×W", "#059669"))
add("shapes", "#d97706", "#fbbf24", "#d97706", "#2563eb",
    poly([(200, 130), (320, 380), (120, 380)], "#d97706") + circ(520, 230, 90, "#2563eb") + poly([(520, 360), (640, 450), (400, 450)], "#059669") + rect(150, 400, 120, 50, "#db2777", 10))
add("sphere", "#4338ca", "#818cf8", "#4338ca", "#f59e0b",
    circ(400, 270, 150, "#4338ca") + path("M280 180 Q400 120 520 180 Q400 240 280 180 Z", "#818cf8") + path("M280 360 Q400 300 520 360 Q400 420 280 360 Z", "#818cf8"))
add("cylinder", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    rect(280, 150, 240, 260, "#0e7490", 12) + f'<ellipse cx="400" cy="150" rx="120" ry="36" fill="#67e8f9"/>' + f'<ellipse cx="400" cy="410" rx="120" ry="36" fill="#155e75"/>')
add("cone-box", "#ea580c", "#fb923c", "#ea580c", "#2563eb",
    poly([(250, 140), (400, 420), (100, 420)], "#ea580c") + rect(480, 220, 180, 200, "#2563eb", 14) + rect(480, 220, 180, 50, "#60a5fa", 14))
add("geometry", "#7c3aed", "#c084fc", "#7c3aed", "#f59e0b",
    poly([(400, 130), (400, 420), (620, 420)], "#7c3aed") + line(400, 420, 620, 420, "#111827", 10) + line(400, 130, 400, 420, "#111827", 10) + g(480, 380, 48, "c", "#ffffff") + g(360, 300, 44, "a", "#ffffff"))
add("motion-math", "#0284c7", "#38bdf8", "#0284c7", "#f59e0b",
    car(400, 380, 1.0, "#0284c7") + g(400, 180, 72, "60", "#0284c7") + g(560, 180, 44, "km/h", "#0284c7"))
add("algebra", "#b45309", "#f59e0b", "#b45309", "#2563eb",
    g(400, 300, 110, "x²", "#b45309") + g(180, 180, 64, "2x", "#2563eb") + g(620, 420, 64, "= 9", "#059669"))
add("basic-ops", "#111827", "#475569", "#111827", "#f59e0b",
    g(230, 250, 110, "+", "#2563eb") + g(400, 250, 110, "−", "#dc2626") + g(570, 250, 110, "×", "#059669") + g(400, 400, 110, "÷", "#7c3aed"))
# Health
add("bmi", "#059669", "#34d399", "#059669", "#f59e0b",
    scale_body(400, 430, 1.0, "#059669") + g(620, 150, 52, "22", "#059669"))
add("calories", "#ea580c", "#fb923c", "#ea580c", "#f59e0b",
    circ(400, 270, 130, "#ea580c") + g(400, 300, 90, "kcal", "#ffffff") + path("M280 380 Q400 320 520 380", "#f59e0b"))
add("bodyfat", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    person(400, 430, 1.0, "#0e7490") + line(200, 300, 600, 300, "#f59e0b", 12) + g(400, 180, 56, "%", "#0e7490"))
add("heart", "#ef4444", "#f87171", "#ef4444", "#f59e0b",
    heart(400, 280, 1.1, "#ef4444") + '<polyline points="140,430 260,430 300,380 340,460 380,410 420,430 660,430" fill="none" stroke="#059669" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>')
add("water", "#0284c7", "#38bdf8", "#0284c7", "#f59e0b",
    drop(400, 280, 1.2, "#0284c7") + g(400, 300, 64, "2L", "#ffffff") + circ(620, 150, 40, "#38bdf8"))
add("sleep", "#312e81", "#6366f1", "#312e81", "#fbbf24",
    moon(400, 270, 110, "#e0e7ff") + circ(400, 270, 110, "#312e81", 0) + g(400, 430, 48, "8h", "#ffffff"))
add("exercise", "#dc2626", "#f87171", "#dc2626", "#f59e0b",
    dumbbell(400, 280, 1.0, "#dc2626") + person(620, 430, 0.6, "#059669"))
add("pregnancy", "#db2777", "#f472b6", "#db2777", "#f59e0b",
    heart(400, 270, 1.0, "#db2777") + calendar(400, 430, 0.55, "#db2777") + g(400, 180, 52, "40w", "#db2777"))
add("nutrition", "#65a30d", "#a3e635", "#65a30d", "#f59e0b",
    circ(330, 280, 90, "#f59e0b") + path("M330 210 q14 -26 34 -18", "#92400e") + rect(470, 180, 180, 60, "#65a30d", 12) + rect(470, 260, 180, 60, "#ea580c", 12) + rect(470, 340, 180, 60, "#2563eb", 12))
add("vitals", "#991b1b", "#f87171", "#991b1b", "#f59e0b",
    gauge(400, 320, 130, "#991b1b") + g(400, 200, 52, "120", "#991b1b") + heart(620, 150, 0.45, "#ef4444"))
# Construction
add("paint", "#d97706", "#fbbf24", "#d97706", "#2563eb",
    paint_roller(400, 280, 1.0, "#d97706") + rect(150, 400, 500, 40, "#2563eb", 12))
add("concrete", "#57534e", "#a8a29e", "#57534e", "#f59e0b",
    rect(220, 150, 160, 160, "#78716c", 10) + rect(420, 150, 160, 160, "#a8a29e", 10) + rect(220, 330, 160, 100, "#a8a29e", 10) + rect(420, 330, 160, 100, "#78716c", 10) + g(400, 480, 40, "kg", "#57534e"))
add("tile", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    tile_grid(400, 270, 1.0, ["#0e7490", "#67e8f9", "#ffffff", "#155e75"]))
add("roof", "#b45309", "#f59e0b", "#b45309", "#2563eb",
    house(400, 430, 1.0, "#f59e0b", "#b45309") + sun(620, 140, 44, "#f59e0b"))
add("brick", "#991b1b", "#f87171", "#991b1b", "#f59e0b", brick_wall(400, 270, 1.0, "#b91c1c"))
add("lumber", "#92400e", "#d97706", "#92400e", "#f59e0b",
    "".join(rect(150, 140 + i * 90, 500, 60, "#b45309" if i % 2 == 0 else "#d97706", 10) for i in range(4)) + g(400, 480, 40, "m", "#92400e"))
add("wall", "#4d7c0f", "#a3e635", "#4d7c0f", "#f59e0b",
    rect(180, 140, 440, 300, "#a3e635", 14) + rect(180, 140, 440, 40, "#4d7c0f", 14) + g(400, 320, 72, "m²", "#4d7c0f"))
add("fence", "#78350f", "#d97706", "#78350f", "#16a34a",
    "".join(rect(170 + i * 110, 150, 46, 280, "#b45309", 8) for i in range(5)) + rect(140, 200, 520, 26, "#78350f", 10) + rect(140, 340, 520, 26, "#78350f", 10) + rect(140, 440, 520, 40, "#16a34a", 12))
add("garden", "#16a34a", "#86efac", "#16a34a", "#f59e0b",
    tree(300, 430, 0.9, "#16a34a") + tree(550, 430, 0.7, "#22c55e") + rect(140, 430, 520, 40, "#92400e", 12))
add("gravel", "#78716c", "#d6d3d1", "#78716c", "#f59e0b",
    circ(300, 380, 90, "#a8a29e") + circ(450, 400, 110, "#78716c") + circ(580, 380, 70, "#d6d3d1") + g(400, 200, 64, "m³", "#57534e"))
add("window", "#0284c7", "#38bdf8", "#0284c7", "#f59e0b",
    rect(200, 130, 400, 300, "#0284c7", 16) + rect(230, 160, 170, 120, "#dbeafe", 10) + rect(400, 160, 170, 120, "#dbeafe", 10) + rect(230, 300, 170, 100, "#dbeafe", 10) + rect(400, 300, 170, 100, "#dbeafe", 10))
# Business
add("profit", "#059669", "#34d399", "#059669", "#f59e0b",
    chart([(140, 380), (280, 320), (420, 340), (560, 240), (660, 260)], "#059669") + coin(400, 170, 56, "#f59e0b") + bars(140, 450, [50, 80], ["#34d399", "#059669"]))
add("pricing", "#ea580c", "#fb923c", "#ea580c", "#16a34a",
    tag(400, 270, 1.2, "#ea580c") + g(400, 290, 64, "$", "#ffffff") + coin(620, 150, 40, "#f59e0b"))
add("tax-biz", "#7f1d1d", "#ef4444", "#7f1d1d", "#f59e0b",
    doc(400, 280, 1.0, "#991b1b") + g(620, 150, 56, "VAT", "#991b1b"))
add("payroll", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    person(300, 430, 0.9, "#0e7490") + person(520, 430, 0.9, "#155e75") + coin(620, 140, 40, "#f59e0b"))
add("invoice", "#4338ca", "#818cf8", "#4338ca", "#f59e0b",
    doc(400, 280, 1.0, "#4338ca") + coin(620, 150, 44, "#f59e0b"))
add("startup", "#7c3aed", "#c084fc", "#7c3aed", "#f59e0b",
    rocket(400, 300, 1.0, "#7c3aed") + circ(150, 150, 30, "#f59e0b") + circ(650, 180, 24, "#f59e0b"))
add("cashflow", "#2563eb", "#60a5fa", "#2563eb", "#16a34a",
    rect(180, 200, 240, 140, "#2563eb", 16) + g(300, 290, 56, "$", "#ffffff") + line(450, 270, 640, 270, "#16a34a", 14) + poly([(640, 240), (640, 300), (690, 270)], "#16a34a") + line(640, 380, 450, 380, "#dc2626", 14) + poly([(450, 350), (450, 410), (400, 380)], "#dc2626"))
add("inventory", "#b45309", "#f59e0b", "#b45309", "#2563eb",
    truck(400, 400, 1.0, "#b45309") + rect(150, 150, 120, 120, "#f59e0b", 12) + rect(300, 150, 120, 120, "#d97706", 12))
# Date and time
add("birthday", "#db2777", "#f472b6", "#db2777", "#f59e0b",
    cake(400, 430, 1.0, "#db2777") + g(400, 150, 52, "HBD", "#db2777"))
add("calendar", "#db2777", "#f472b6", "#db2777", "#f59e0b",
    calendar(400, 280, 1.0, "#db2777") + g(400, 450, 44, "365", "#db2777"))
add("adddays", "#059669", "#34d399", "#059669", "#f59e0b",
    calendar(350, 280, 0.9, "#059669") + g(620, 280, 110, "+", "#059669") + g(620, 400, 48, "7d", "#059669"))
add("clock", "#1d4ed8", "#60a5fa", "#1d4ed8", "#f59e0b",
    clock(400, 270, 140, "#1d4ed8") + g(400, 450, 44, "24h", "#1d4ed8"))
add("timezone", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    globe(400, 270, 140, "#0e7490") + clock(620, 150, 55, "#0e7490"))
# Units
add("length", "#4d7c0f", "#a3e635", "#4d7c0f", "#f59e0b",
    rect(120, 220, 560, 54, "#4d7c0f", 10) + "".join(rect(140 + i * 52, 220, 6, 34, "#ffffff") for i in range(11)) + g(400, 380, 72, "1m", "#4d7c0f"))
add("weight", "#65a30d", "#a3e635", "#65a30d", "#f59e0b",
    circ(300, 320, 90, "#65a30d") + circ(500, 320, 90, "#84cc16") + rect(180, 180, 440, 26, "#374151", 13) + g(400, 450, 52, "kg", "#65a30d"))
add("temp", "#dc2626", "#f87171", "#dc2626", "#0284c7",
    rect(370, 140, 60, 220, "#ffffff", 30) + rect(382, 220, 36, 110, "#ef4444", 18) + circ(400, 370, 52, "#ef4444") + g(560, 250, 72, "°C", "#dc2626"))
add("volume", "#0284c7", "#38bdf8", "#0284c7", "#f59e0b",
    flask(400, 280, 1.0, "#0284c7") + g(400, 450, 52, "1L", "#0284c7"))
add("area", "#d97706", "#fbbf24", "#d97706", "#2563eb",
    rect(200, 150, 400, 280, "#d97706", 16) + "".join(rect(200 + (i % 4) * 100, 150 + (i // 4) * 93, 100, 93, "#fbbf24" if (i % 2 == 0) else "#f59e0b", 4) for i in range(12)) + g(400, 480, 40, "m²", "#92400e"))
add("time-unit", "#7c3aed", "#c084fc", "#7c3aed", "#f59e0b",
    clock(400, 270, 140, "#7c3aed") + g(620, 150, 56, "60s", "#7c3aed"))
# Science
add("force", "#4338ca", "#818cf8", "#4338ca", "#f59e0b",
    line(180, 270, 560, 270, "#4338ca", 18) + poly([(560, 220), (560, 320), (650, 270)], "#4338ca") + rect(180, 200, 120, 140, "#818cf8", 14) + g(400, 420, 64, "F", "#4338ca"))
add("energy", "#f59e0b", "#fde68a", "#f59e0b", "#4338ca",
    bolt(400, 280, 1.1, "#f59e0b") + circ(620, 150, 44, "#4338ca") + g(620, 168, 48, "E", "#ffffff"))
add("density", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    flask(400, 280, 1.0, "#0e7490", "#f59e0b") + rect(200, 400, 400, 26, "#0e7490", 10))
add("motion-sci", "#0284c7", "#38bdf8", "#0284c7", "#f59e0b",
    car(400, 380, 1.0, "#0284c7") + wave(400, 180, 0.8, "#0284c7"))
add("work", "#b45309", "#f59e0b", "#b45309", "#2563eb",
    gear(400, 270, 110, "#b45309") + bolt(620, 150, 0.6, "#f59e0b"))
add("waves", "#7c3aed", "#c084fc", "#7c3aed", "#f59e0b",
    wave(400, 270, 1.0, "#7c3aed") + sun(620, 150, 44, "#f59e0b"))
# Everyday
add("discount", "#ea580c", "#fb923c", "#ea580c", "#16a34a",
    tag(400, 270, 1.2, "#ea580c") + g(400, 290, 64, "%", "#ffffff") + g(400, 430, 52, "20%", "#ea580c"))
add("cooking", "#92400e", "#d97706", "#92400e", "#f59e0b",
    pot(400, 380, 1.0, "#92400e") + g(400, 180, 64, "250ml", "#92400e"))
add("grade", "#2563eb", "#60a5fa", "#2563eb", "#f59e0b",
    book(400, 280, 1.0, "#2563eb") + circ(620, 150, 44, "#16a34a") + g(620, 168, 48, "A", "#ffffff"))
# Crypto
add("bitcoin", "#b45309", "#f59e0b", "#b45309", "#16a34a", coin(400, 270, 130, "#f59e0b", "₿") + chart([(140, 420), (300, 380), (460, 400), (620, 330)], "#16a34a"))
add("altcoin", "#4338ca", "#818cf8", "#4338ca", "#f59e0b",
    poly([(400, 130), (520, 270), (400, 410), (280, 270)], "#4338ca") + g(400, 290, 72, "Ξ", "#ffffff") + coin(620, 150, 40, "#f59e0b", "◊"))
add("mining", "#57534e", "#a8a29e", "#57534e", "#f59e0b",
    pickaxe(400, 280, 1.0, "#57534e") + coin(400, 420, 44, "#f59e0b", "₿"))
add("cryptoroi", "#059669", "#34d399", "#059669", "#f59e0b",
    chart([(140, 380), (280, 300), (420, 340), (560, 240), (660, 270)], "#059669") + coin(400, 170, 54, "#f59e0b", "₿"))
# Travel
add("fuel-travel", "#0284c7", "#38bdf8", "#0284c7", "#f59e0b",
    pump(350, 420, 1.0, "#0284c7") + car(620, 430, 0.55, "#f59e0b"))
add("flight", "#0284c7", "#38bdf8", "#0284c7", "#f59e0b",
    plane(400, 280, 1.1, "#0284c7") + circ(150, 150, 26, "#f59e0b") + circ(650, 400, 26, "#ef4444") + line(150, 150, 650, 400, "#94a3b8", 6))
add("triptime", "#0e7490", "#22d3ee", "#0e7490", "#f59e0b",
    clock(330, 270, 120, "#0e7490") + plane(600, 300, 0.7, "#0e7490"))
add("distance-travel", "#2563eb", "#60a5fa", "#2563eb", "#f59e0b",
    rect(140, 380, 520, 40, "#374151", 12) + "".join(rect(160 + i * 60, 380, 30, 40, "#ffffff", 4) for i in range(9)) + car(400, 360, 0.9, "#2563eb") + g(400, 180, 64, "120km", "#2563eb"))

def build(key, c1, c2, bar_col, accent, scene):
    gid = "g" + key.replace("-", "")
    spots = [(60, 40, 18), (740, 50, 24), (40, 520, 20), (760, 480, 16), (400, 30, 12)]
    body = (f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600">'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
            f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>'
            f'</linearGradient></defs><rect width="800" height="600" fill="url(#{gid})"/>'
            + "".join(circ(x, y, r, "#ffffff", 0.25) for x, y, r in spots)
            + '<rect x="70" y="60" width="660" height="420" rx="28" fill="#ffffff" opacity="0.96"/>'
            + scene
            + f'<rect x="0" y="520" width="800" height="80" fill="{bar_col}"/>'
            + circ(330, 560, 14, "#ffffff") + circ(400, 560, 14, accent) + circ(470, 560, 14, "#ffffff", 0.7)
            + "</svg>")
    return body

def main():
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for key, (c1, c2, bar_col, accent, scene) in T.items():
        path = os.path.join(OUT, f"{key}.svg")
        with open(path, "w") as f:
            f.write(build(key, c1, c2, bar_col, accent, scene))
        total += os.path.getsize(path)
        print(key, os.path.getsize(path))
    print("topics", len(T), "total bytes", total)

if __name__ == "__main__":
    main()
