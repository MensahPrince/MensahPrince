"""Builds the README's artwork, in a dark and a light version each:

    header-{dark,light}.svg   name, tagline and an animated stack of four layers
    strata-{dark,light}.svg   the stack as a borehole log: surface -> services -> systems -> core

Edit the text or colours here and run:  python3 assets/make_svgs.py
GitHub shows SVGs as images: no web fonts and no links inside them, so text uses system font
stacks and every link lives in the README itself.
"""
import math
from pathlib import Path

HERE = Path(__file__).parent
MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg="#0d1117", text="#e6edf3", muted="#8b949e", faint="#30363d",
                 layers=["#ecebe6", "#c8c6c0", "#a3a19b", "#7f7d78"]),   # matte white, then deeper shades
    "light": dict(bg="#ffffff", text="#1f2328", muted="#59636e", faint="#d1d9e0",
                  layers=["#2e2d2a", "#4f4d49", "#706e69", "#918f8a"]),   # warm greys, lighter with depth
}

NAME = "Mensah Nana Prince"
HANDLE = "codemesh"
TAGLINE = "Simple on the surface. Layered underneath."
SUBLINE = "systems · services · the interfaces on top"

# (name, role, tools, where it shows up)
LAYERS = [
    ("SURFACE", "interfaces", "React · Next.js", "Stuffus store"),
    ("SERVICES", "backends", "Go · Rust · REST · gRPC · auth", "fileserver · miniauth · UrlShort"),
    ("SYSTEMS", "tools", "Rust · CLIs · version control", "FileSearch · GMV · Harbor · Saltr"),
    ("CORE", "metal", "Rust · OS development", "Velora_OS"),
]


def mix(a, b, t):
    """Colour a blended toward b by t (0 = a, 1 = b)."""
    pa = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    pb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(pa, pb))


def header(th):
    W, H = 1200, 300
    cx, hw, hh, t = 930, 130, 65, 12          # stack centre x, half width/height of a slab, thickness
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           f'role="img" aria-label="{NAME}: {TAGLINE}">',
           f'<rect width="{W}" height="{H}" rx="16" fill="{th["bg"]}"/>',
           # faint grid, like a survey sheet
           '<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
           f'<path d="M24 0H0V24" fill="none" stroke="{th["faint"]}" stroke-width="1" opacity=".5"/>'
           '</pattern>'
           f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{th["bg"]}"/>'
           f'<stop offset=".45" stop-color="{th["bg"]}"/><stop offset="1" stop-color="{th["bg"]}" stop-opacity="0"/>'
           '</linearGradient></defs>',
           f'<rect width="{W}" height="{H}" rx="16" fill="url(#grid)"/>',
           f'<rect width="{W}" height="{H}" rx="16" fill="url(#fade)"/>']
    # left: text
    out += [f'<text x="64" y="92" font-family="{MONO}" font-size="17" fill="{th["muted"]}">'
            f'~/{HANDLE} <tspan fill="{th["layers"][0]}">$</tspan> whoami'
            f'<tspan fill="{th["layers"][0]}" font-weight="700">_<animate attributeName="fill-opacity" '
            'values="1;1;0;0" keyTimes="0;.5;.5;1" dur="1.1s" repeatCount="indefinite"/></tspan></text>',
            f'<text x="62" y="158" font-family="{SANS}" font-size="54" font-weight="700" '
            f'letter-spacing="-1" fill="{th["text"]}">{NAME}</text>',
            f'<text x="64" y="202" font-family="{SANS}" font-size="23" fill="{th["text"]}" '
            f'opacity=".9">{TAGLINE}</text>',
            f'<text x="64" y="240" font-family="{MONO}" font-size="15" fill="{th["muted"]}" '
            f'letter-spacing=".5">{SUBLINE}</text>']
    # right: the stack, drawn bottom slab first so the upper ones cover it
    for i in reversed(range(4)):
        c = th["layers"][i]
        cy = 92 + i * 38
        top = f"{cx},{cy - hh} {cx + hw},{cy} {cx},{cy + hh} {cx - hw},{cy}"
        left = f"{cx - hw},{cy} {cx},{cy + hh} {cx},{cy + hh + t} {cx - hw},{cy + t}"
        right = f"{cx},{cy + hh} {cx + hw},{cy} {cx + hw},{cy + t} {cx},{cy + hh + t}"
        lift = (3 - i) * 7                      # top slab rises most: the stack opens and closes
        out += [f'<g><animateTransform attributeName="transform" type="translate" '
                f'values="0 0;0 -{lift};0 0" keyTimes="0;.5;1" calcMode="spline" '
                f'keySplines=".45 0 .55 1;.45 0 .55 1" dur="7s" repeatCount="indefinite"/>',
                f'<polygon points="{left}" fill="{mix(c, th["bg"], .55)}"/>',
                f'<polygon points="{right}" fill="{mix(c, th["bg"], .35)}"/>',
                f'<polygon points="{top}" fill="{mix(c, th["bg"], .82)}" stroke="{c}" stroke-width="1.5"/>',
                f'<line x1="{cx + hw + 8}" y1="{cy + 6}" x2="{cx + hw + 28}" y2="{cy + 6}" '
                f'stroke="{c}" stroke-width="1.5"/>',
                f'<text x="{cx + hw + 34}" y="{cy + 11}" font-family="{MONO}" font-size="13" '
                f'fill="{c}" letter-spacing="1">{LAYERS[i][0].lower()}</text>',
                '</g>']
    # a probe dropping through the stack
    out += [f'<circle r="3.5" cx="{cx}" fill="{th["layers"][3]}">'
            f'<animate attributeName="cy" values="8;{92 + 3 * 38 + hh};{92 + 3 * 38 + hh}" '
            'keyTimes="0;.8;1" dur="5s" repeatCount="indefinite"/>'
            '<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.1;.7;.8;1" dur="5s" '
            'repeatCount="indefinite"/></circle>',
            '</svg>']
    return "\n".join(out)


def wave(y, x0, x1, amp, phase, n=60):
    pts = []
    for k in range(n + 1):
        x = x0 + (x1 - x0) * k / n
        pts.append((x, y + amp * math.sin(x / 70 + phase) + amp * .5 * math.sin(x / 23 + 2 * phase)))
    return pts


def strata(th):
    W, top, band, x0 = 1200, 46, 104, 96
    H = top + band * 4 + 20
    cols = (x0 + 34, 400, 790)
    pats = [  # one geology-legend texture per layer
        '<circle cx="5" cy="5" r="1.3"/>',
        '<path d="M0 10L10 0" stroke-width="1.2" stroke="currentColor"/>',
        '<path d="M0 5H6M5 0V3" stroke-width="1.2" stroke="currentColor"/>',
        '<path d="M5 2L8 8H2Z"/>',
    ]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           'role="img" aria-label="Cross-section of the stack: surface, services, systems, core">',
           f'<rect width="{W}" height="{H}" rx="16" fill="{th["bg"]}"/>', '<defs>']
    for i, p in enumerate(pats):
        c = th["layers"][i]
        out.append(f'<pattern id="p{i}" width="12" height="12" patternUnits="userSpaceOnUse" '
                   f'color="{c}" fill="{c}"><g opacity=".22">{p}</g></pattern>')
    out.append('</defs>')
    # column heads
    for x, h in zip((24,) + cols, ("DEPTH", "LAYER", "TOOLS", "WHERE IT SHOWS UP")):
        out.append(f'<text x="{x}" y="30" font-family="{MONO}" font-size="12" letter-spacing="2" '
                   f'fill="{th["muted"]}">{h}</text>')
    # bands between wavy contacts
    edges = [[(x, top) for x in (x0, W - 24)]] + \
            [wave(top + band * k, x0, W - 24, 5, k * 1.7) for k in (1, 2, 3)] + \
            [[(x, top + band * 4) for x in (x0, W - 24)]]
    for i, (name, role, tools, where) in enumerate(LAYERS):
        c = th["layers"][i]
        upper, lower = edges[i], edges[i + 1]
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in upper + lower[::-1])
        out += [f'<polygon points="{poly}" fill="{mix(c, th["bg"], .92)}"/>',
                f'<polygon points="{poly}" fill="url(#p{i})"/>']
        if i:
            out.append(f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in upper)}" '
                       f'fill="none" stroke="{mix(c, th["bg"], .4)}" stroke-width="1.5"/>')
        y = top + band * i + band / 2
        out += [f'<rect x="{x0}" y="{top + band * i + 14}" width="4" height="{band - 28}" rx="2" fill="{c}"/>',
                f'<text x="{cols[0]}" y="{y - 2}" font-family="{SANS}" font-size="22" font-weight="700" '
                f'letter-spacing="1.5" fill="{c}">{name}</text>',
                f'<text x="{cols[0]}" y="{y + 22}" font-family="{MONO}" font-size="14" '
                f'fill="{th["muted"]}">{role}</text>',
                f'<text x="{cols[1]}" y="{y + 6}" font-family="{MONO}" font-size="16" '
                f'fill="{th["text"]}">{tools}</text>',
                f'<text x="{cols[2]}" y="{y + 6}" font-family="{SANS}" font-size="17" '
                f'fill="{th["text"]}">{where}</text>']
    # depth scale with a slow probe
    y0, y1 = top, top + band * 4
    out.append(f'<line x1="60" y1="{y0}" x2="60" y2="{y1}" stroke="{th["faint"]}" stroke-width="2"/>')
    for k in range(5):
        y = top + band * k
        out += [f'<line x1="52" y1="{y}" x2="68" y2="{y}" stroke="{th["muted"]}" stroke-width="1.5"/>',
                f'<text x="44" y="{y + 4}" text-anchor="end" font-family="{MONO}" font-size="11" '
                f'fill="{th["muted"]}">{-k if k else 0}</text>']
        if k < 4:
            out.append(f'<line x1="56" y1="{y + band / 2}" x2="64" y2="{y + band / 2}" '
                       f'stroke="{th["muted"]}" stroke-width="1"/>')
    out += [f'<circle cx="60" r="5" fill="{th["layers"][3]}">'
            f'<animate attributeName="cy" values="{y0};{y1};{y0}" keyTimes="0;.5;1" calcMode="spline" '
            f'keySplines=".45 0 .55 1;.45 0 .55 1" dur="12s" repeatCount="indefinite"/></circle>',
            '</svg>']
    return "\n".join(out)


if __name__ == "__main__":
    for name, th in THEMES.items():
        (HERE / f"header-{name}.svg").write_text(header(th) + "\n")
        (HERE / f"strata-{name}.svg").write_text(strata(th) + "\n")
        print(f"wrote header-{name}.svg, strata-{name}.svg")
