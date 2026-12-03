#!/usr/bin/env python3
"""Generate rich distinct SVG illustrations for EasyCalc categories + hero.
Each image is 800x600, gradient background, decorative dots, a large white
panel holding a multi object scene, and a bottom accent bar. No category
name text inside the image (the page already shows the name, and text at
the bottom was cropped by object cover). Only symbol glyphs ($ % pi heart
bitcoin) and the number 290 appear as text, never punctuation.
Run: python3 scripts/gen_images.py
"""
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "images")

def svg_open(c1, c2, gid):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="800" height="600" viewBox="0 0 800 600">'
        f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/>'
        f'</linearGradient></defs>'
        f'<rect width="800" height="600" fill="url(#{gid})"/>'
    )

def dots(col, spots):
    return "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity="0.25"/>'
        for x, y, r in spots
    )

def panel():
    return (
        '<rect x="70" y="60" width="660" height="420" rx="28" fill="#ffffff" opacity="0.96"/>'
        '<rect x="70" y="60" width="660" height="420" rx="28" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.6"/>'
    )

def bar(col, accent):
    return (
        f'<rect x="0" y="520" width="800" height="80" fill="{col}"/>'
        f'<circle cx="330" cy="560" r="14" fill="#ffffff"/>'
        f'<circle cx="400" cy="560" r="14" fill="{accent}"/>'
        f'<circle cx="470" cy="560" r="14" fill="#ffffff" opacity="0.7"/>'
    )

def glyph(x, y, size, txt, col):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="bold" '
            f'text-anchor="middle" fill="{col}" font-family="Arial,sans-serif">{txt}</text>')

def coin(cx, cy, r, fill, txt="$"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r-8}" fill="none" stroke="#ffffff" stroke-width="4" opacity="0.8"/>'
            + glyph(cx, cy + r // 2, int(r * 0.9), txt, "#ffffff"))

def chart(x0, y0, pts, col):
    p = " ".join(f"{x},{y}" for x, y in pts)
    dots_s = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{col}"/>' for x, y in pts)
    return (f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="9" '
            f'stroke-linecap="round" stroke-linejoin="round"/>{dots_s}')

def bars(x0, base, widths, heights, cols):
    out = []
    x = x0
    for w, h, c in zip(widths, heights, cols):
        out.append(f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" rx="8" fill="{c}"/>')
        x += w + 18
    return "".join(out)

SCENES = {}

# Finance: wallet + coins + rising chart + bars
SCENES["finance"] = (
    '<rect x="130" y="130" width="240" height="150" rx="20" fill="#1d4ed8"/>'
    '<rect x="130" y="130" width="240" height="56" rx="20" fill="#1e40af"/>'
    '<circle cx="320" cy="205" r="26" fill="#f59e0b"/>' + glyph(320, 222, 34, "$", "#ffffff")
    + coin(520, 150, 52, "#f59e0b") + coin(620, 210, 38, "#fbbf24")
    + chart(130, 0, [(140, 350), (260, 300), (380, 330), (500, 250), (640, 280)], "#16a34a")
    + bars(140, 450, [56, 56, 56, 56], [60, 90, 70, 110], ["#93c5fd", "#60a5fa", "#2563eb", "#1d4ed8"])
    + '<rect x="520" y="380" width="130" height="70" rx="14" fill="#dcfce7"/>'
    + glyph(585, 428, 36, "+12%", "#16a34a")
)

# Math: triangle + circle + ruler + pi + numbers
SCENES["math"] = (
    '<polygon points="200,130 320,380 120,380" fill="#7c3aed"/>'
    '<polygon points="200,180 280,360 140,360" fill="#a78bfa"/>'
    '<circle cx="520" cy="220" r="90" fill="#db2777"/>'
    '<circle cx="520" cy="220" r="58" fill="#ffffff"/>'
    + glyph(520, 250, 64, "π", "#7c3aed")
    + '<rect x="120" y="410" width="480" height="36" rx="10" fill="#f59e0b"/>'
    + "".join(f'<rect x="{150+i*46}" y="410" width="5" height="18" fill="#ffffff"/>' for i in range(10))
    + glyph(660, 180, 52, "123", "#1d4ed8")
    + '<circle cx="640" cy="330" r="34" fill="#059669"/>' + glyph(640, 346, 36, "÷", "#ffffff")
)

# Health: heart + pulse + dumbbell + apple
SCENES["health"] = (
    '<path d="M280 200 C240 150 160 180 170 250 C180 310 260 360 280 380 C300 360 380 310 390 250 C400 180 320 150 280 200 Z" fill="#ef4444"/>'
    '<polyline points="120,430 220,430 260,380 300,460 340,410 380,430 660,430" fill="none" stroke="#059669" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
    '<rect x="430" y="150" width="180" height="26" rx="13" fill="#374151"/>'
    '<circle cx="430" cy="163" r="42" fill="#059669"/><circle cx="610" cy="163" r="42" fill="#059669"/>'
    '<circle cx="560" cy="330" r="52" fill="#f59e0b"/>'
    '<path d="M560 290 q14 -26 34 -18" fill="none" stroke="#92400e" stroke-width="7" stroke-linecap="round"/>'
    '<ellipse cx="600" cy="292" rx="22" ry="12" fill="#16a34a" transform="rotate(-30 600 292)"/>'
)

# Construction: house + hammer + paint + bricks
SCENES["construction"] = (
    '<polygon points="400,110 620,260 180,260" fill="#b45309"/>'
    '<rect x="210" y="260" width="380" height="180" rx="12" fill="#f59e0b"/>'
    '<rect x="360" y="330" width="80" height="110" rx="8" fill="#7c2d12"/>'
    '<rect x="240" y="290" width="70" height="60" rx="8" fill="#dbeafe"/>'
    '<rect x="490" y="290" width="70" height="60" rx="8" fill="#dbeafe"/>'
    '<rect x="130" y="150" width="34" height="130" rx="10" fill="#92400e" transform="rotate(35 147 215)"/>'
    '<rect x="120" y="110" width="90" height="52" rx="10" fill="#374151" transform="rotate(35 165 136)"/>'
    + "".join(f'<rect x="{140+i*52}" y="460" width="46" height="20" rx="4" fill="#dc2626" opacity="{0.9 if i%2==0 else 0.6}"/>' for i in range(5))
)

# Business: briefcase + chart + coin stack + storefront
SCENES["business"] = (
    '<rect x="150" y="180" width="260" height="180" rx="18" fill="#0e7490"/>'
    '<rect x="150" y="180" width="260" height="60" rx="18" fill="#155e75"/>'
    '<rect x="240" y="150" width="80" height="36" rx="12" fill="none" stroke="#0e7490" stroke-width="10"/>'
    '<rect x="260" y="255" width="40" height="40" rx="8" fill="#f59e0b"/>'
    + bars(470, 360, [44, 44, 44], [70, 110, 150], ["#67e8f9", "#22d3ee", "#0e7490"])
    + coin(560, 150, 46, "#f59e0b") + coin(650, 200, 34, "#fbbf24")
    + '<rect x="150" y="400" width="500" height="50" rx="12" fill="#cffafe"/>'
    + glyph(400, 436, 32, "ROI", "#0e7490")
)

# Date and Time: calendar + clock + hourglass
SCENES["date-time"] = (
    '<rect x="130" y="130" width="280" height="260" rx="18" fill="#db2777"/>'
    '<rect x="130" y="130" width="280" height="60" rx="18" fill="#9d174d"/>'
    + "".join(f'<rect x="{160+i*62}" y="{230 if (i%2==0) else 300}" width="42" height="42" rx="8" fill="#ffffff" opacity="0.95"/>' for i in range(4))
    + "".join(f'<rect x="{160+i*62}" y="{300 if (i%2==0) else 230}" width="42" height="42" rx="8" fill="#fbcfe8"/>' for i in range(4))
    + '<circle cx="560" cy="230" r="95" fill="#ffffff"/>'
    '<circle cx="560" cy="230" r="78" fill="none" stroke="#db2777" stroke-width="8"/>'
    '<line x1="560" y1="230" x2="560" y2="170" stroke="#111827" stroke-width="9" stroke-linecap="round"/>'
    '<line x1="560" y1="230" x2="610" y2="250" stroke="#111827" stroke-width="9" stroke-linecap="round"/>'
    '<circle cx="560" cy="230" r="10" fill="#db2777"/>'
    '<path d="M480 380 L560 430 L640 380 L640 470 L480 470 Z" fill="#f59e0b"/>'
    '<circle cx="560" cy="425" r="12" fill="#ffffff"/>'
)

# Unit Converters: ruler + scale + thermometer + arrows
SCENES["units"] = (
    '<rect x="120" y="140" width="420" height="54" rx="10" fill="#4d7c0f"/>'
    + "".join(f'<rect x="{140+i*40}" y="140" width="5" height="26" fill="#ffffff"/>' for i in range(10))
    + '<rect x="120" y="240" width="200" height="26" rx="13" fill="#374151"/>'
    '<circle cx="130" cy="300" r="48" fill="#65a30d"/><circle cx="310" cy="300" r="48" fill="#84cc16"/>'
    + glyph(220, 320, 36, "kg", "#ffffff")
    + '<rect x="420" y="230" width="46" height="170" rx="23" fill="#ffffff" stroke="#4d7c0f" stroke-width="6"/>'
    '<rect x="432" y="300" width="22" height="70" rx="11" fill="#ef4444"/>'
    '<circle cx="443" cy="380" r="28" fill="#ef4444"/>'
    + '<path d="M560 240 L640 280 L560 320 Z" fill="#0284c7"/>'
    + '<path d="M640 360 L560 400 L640 440 Z" fill="#0284c7"/>'
    + glyph(600, 180, 44, "m", "#4d7c0f")
)

# Science: flask + atom + magnet + bulb
SCENES["science"] = (
    '<path d="M300 130 L300 230 L210 380 Q200 410 240 410 L360 410 Q400 410 390 380 L300 230 Z" fill="#4338ca"/>'
    '<path d="M240 330 L360 330 L340 390 L260 390 Z" fill="#22d3ee"/>'
    '<circle cx="560" cy="200" r="18" fill="#f59e0b"/>'
    '<ellipse cx="560" cy="200" rx="90" ry="34" fill="none" stroke="#4338ca" stroke-width="6"/>'
    '<ellipse cx="560" cy="200" rx="90" ry="34" fill="none" stroke="#db2777" stroke-width="6" transform="rotate(60 560 200)"/>'
    '<ellipse cx="560" cy="200" rx="90" ry="34" fill="none" stroke="#059669" stroke-width="6" transform="rotate(120 560 200)"/>'
    '<path d="M150 430 h90 a40 40 0 0 1 80 0 h90" fill="none" stroke="#ef4444" stroke-width="22" stroke-linecap="round"/>'
    '<circle cx="560" cy="380" r="46" fill="#fbbf24"/>'
    '<rect x="545" y="420" width="30" height="26" rx="6" fill="#92400e"/>'
)

# Everyday Life: shopping bag + coffee + tip + home
SCENES["everyday"] = (
    '<path d="M200 180 L400 180 L420 430 Q420 450 400 450 L180 450 Q160 450 160 430 Z" fill="#ea580c"/>'
    '<path d="M240 180 q0 -70 70 -70 q70 0 70 70" fill="none" stroke="#ea580c" stroke-width="12"/>'
    '<circle cx="520" cy="240" r="70" fill="#ffffff"/>'
    + glyph(520, 268, 64, "%", "#ea580c")
    + '<rect x="460" y="360" width="130" height="80" rx="12" fill="#0e7490"/>'
    '<rect x="590" y="390" width="40" height="50" rx="10" fill="#0e7490"/>'
    + '<path d="M180 130 q20 -30 40 0 q20 -30 40 0" fill="none" stroke="#92400e" stroke-width="6" stroke-linecap="round"/>'
    '<circle cx="640" cy="140" r="30" fill="#f59e0b"/>'
)

# Crypto: big coin + chain + small coins + chart
SCENES["crypto"] = (
    coin(300, 240, 110, "#f59e0b", "₿")
    + '<circle cx="560" cy="160" r="52" fill="#ffffff"/>'
    + glyph(560, 180, 52, "Ξ", "#b45309")
    + '<circle cx="620" cy="300" r="44" fill="#ffffff"/>'
    + glyph(620, 318, 44, "◊", "#b45309")
    + chart(130, 0, [(140, 420), (280, 380), (400, 400), (540, 330), (660, 350)], "#16a34a")
    + '<rect x="470" y="400" width="200" height="50" rx="12" fill="#fef3c7"/>'
    + glyph(570, 436, 30, "+24%", "#16a34a")
)

# Travel: plane + map + suitcase + pin
SCENES["travel"] = (
    '<rect x="130" y="150" width="360" height="220" rx="18" fill="#e0f2fe"/>'
    '<path d="M170 330 L450 330 L450 300 L170 300 Z" fill="#0284c7" opacity="0.4"/>'
    '<path d="M200 220 L300 260 L200 300 Z" fill="#0284c7"/>'
    '<circle cx="420" cy="220" r="26" fill="#ef4444"/>'
    '<path d="M520 150 L660 250 L520 350 L520 150" fill="#0284c7" opacity="0.9"/>'
    '<path d="M540 260 L600 330 L560 330 L620 420 L580 420 L540 340 Z" fill="#0369a1"/>'
    '<rect x="180" y="400" width="180" height="60" rx="14" fill="#f59e0b"/>'
    '<rect x="240" y="380" width="60" height="26" rx="10" fill="none" stroke="#92400e" stroke-width="8"/>'
    '<path d="M560 380 q40 -70 80 0 q-40 50 -80 0" fill="#ef4444"/>'
    '<circle cx="600" cy="400" r="16" fill="#ffffff"/>'
)

# Hero: big calculator + floating category chips + 290 badge
HERO = (
    '<rect x="230" y="90" width="340" height="360" rx="30" fill="#1e3a8a"/>'
    '<rect x="260" y="120" width="280" height="84" rx="16" fill="#dbeafe"/>'
    + glyph(400, 182, 56, "290", "#1e3a8a")
    + "".join(
        f'<rect x="{260 + (i % 3) * 100}" y="{232 + (i // 3) * 68}" width="80" height="56" rx="12" fill="#ffffff"/>'
        f'<text x="{300 + (i % 3) * 100}" y="{270 + (i // 3) * 68}" font-size="30" font-weight="bold" text-anchor="middle" fill="#1e3a8a" font-family="Arial,sans-serif">{d}</text>'
        for i, d in enumerate(["7", "8", "9", "4", "5", "6"])
    )
    + coin(140, 150, 48, "#f59e0b")
    + '<circle cx="660" cy="150" r="46" fill="#ef4444"/>' + glyph(660, 168, 48, "♥", "#ffffff")
    + '<circle cx="140" cy="400" r="48" fill="#7c3aed"/>' + glyph(140, 418, 44, "π", "#ffffff")
    + '<circle cx="660" cy="400" r="48" fill="#059669"/>' + glyph(660, 418, 40, "%", "#ffffff")
    + '<circle cx="660" cy="140" r="30" fill="#ffffff" opacity="0.9"/>'
    + '<circle cx="140" cy="260" r="22" fill="#fbbf24"/>'
)

PALETTES = {
    "finance": ("#1d4ed8", "#60a5fa", "#2563eb", "#f59e0b"),
    "math": ("#7c3aed", "#c084fc", "#7c3aed", "#f59e0b"),
    "health": ("#059669", "#34d399", "#059669", "#f59e0b"),
    "construction": ("#d97706", "#fbbf24", "#92400e", "#2563eb"),
    "business": ("#0e7490", "#22d3ee", "#0e7490", "#f59e0b"),
    "date-time": ("#db2777", "#f472b6", "#9d174d", "#f59e0b"),
    "units": ("#4d7c0f", "#a3e635", "#4d7c0f", "#0284c7"),
    "science": ("#4338ca", "#818cf8", "#4338ca", "#f59e0b"),
    "everyday": ("#ea580c", "#fb923c", "#ea580c", "#0e7490"),
    "crypto": ("#b45309", "#f59e0b", "#92400e", "#16a34a"),
    "travel": ("#0284c7", "#38bdf8", "#0284c7", "#f59e0b"),
}

def build(name, scene, c1, c2, bar_col, accent):
    gid = f"g{name.replace('-', '')}"
    spots = [(60, 40, 18), (740, 50, 24), (40, 520, 20), (760, 480, 16), (400, 30, 12), (700, 560, 0)]
    spots = [s for s in spots if s[2] > 0]
    body = svg_open(c1, c2, gid) + dots("#ffffff", spots) + panel() + scene + bar(bar_col, accent) + "</svg>"
    return body

def main():
    os.makedirs(OUT, exist_ok=True)
    for name, scene in SCENES.items():
        c1, c2, bar_col, accent = PALETTES[name]
        path = os.path.join(OUT, f"{name}.svg")
        with open(path, "w") as f:
            f.write(build(name, scene, c1, c2, bar_col, accent))
        print(name, os.path.getsize(path))
    hero = (
        svg_open("#1e40af", "#3b82f6", "ghero")
        + dots("#ffffff", [(60, 40, 18), (740, 50, 24), (40, 520, 20), (760, 480, 16), (400, 30, 12)])
        + '<rect x="70" y="50" width="660" height="430" rx="28" fill="#ffffff" opacity="0.95"/>'
        + HERO
        + bar("#1e40af", "#f59e0b")
        + "</svg>"
    )
    path = os.path.join(OUT, "hero.svg")
    with open(path, "w") as f:
        f.write(hero)
    print("hero", os.path.getsize(path))

if __name__ == "__main__":
    main()
