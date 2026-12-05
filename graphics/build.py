"""Profile README graphics: the banner, and one card per case study.

Each card is drawn in its case study's own colour, the colour of its card on ryanjoconnor.com,
so it looks the same in GitHub's light and dark mode. The banner follows the viewer's theme."""
import pathlib
import sys
from kit import *  # noqa: F403

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "assets")
NIGHT = "#101822"
YELLOW = "#ffd603"

# repo, numeral, label, name, subtitle, two numbers, card colour, accent, text colour
STUDIES = [
    dict(repo="front-desk", n="01", label="CUSTOMERS", name="Front Desk",
         sub=["Answers customer email, then does", "what the reply promised."],
         stats=[("406", "inbox threads handled"), ("361", "tests, each naming a failure")],
         card="#262625", accent=RED, fg=PAPER),
    dict(repo="name-tag", n="02", label="CONTACTS", name="Name Tag",
         sub=["Turns a personal email address", "into a professional profile."],
         stats=[("185", "contacts handled"), ("68%", "matched after a name check")],
         card=TONE_RED, accent=PAPER, fg=PAPER),
    dict(repo="ad-shop", n="03", label="PAID ADS", name="Ad Shop",
         sub=["An ad agency run by agents,", "with me as the client."],
         stats=[("21", "ad texts approved"), ("292", "tests before every merge")],
         card=NAVY, accent=RED, fg=PAPER),
    dict(repo="command-center", n="04", label="FAMILY", name="Command Center", full="O’Connor Command Center",
         sub=["Turns a household inbox into", "what needs me, and by when."],
         stats=[("39", "commits on day one"), ("0", "emails sent or filed")],
         card=FOREST, accent=PAPER, fg=PAPER),
    dict(repo="custom-connectors", n="05", label="PLUMBING", name="Custom Connectors",
         sub=["Eight connectors I built so my", "agents can do the actual work."],
         stats=[("101", "tools in 8 connectors"), ("0", "keys in Git")],
         card=PAPER, accent=RED, fg=INK),
    dict(repo="abenaki", n="06", label="SKI CLUB", name="Abenaki",
         sub=["A real ski club runs on it.", "I built it with coding agents."],
         stats=[("43", "days to the live site"), ("780", "pull requests")],
         card=NIGHT, accent=YELLOW, fg=PAPER),
]


def arrow(x, y, *, fill, opacity):
    """A small right arrow ending at x, centred on y (the font has no arrow glyph)."""
    return (f"<path d='M{x-16} {y} H{x-1} M{x-7} {y-6} L{x-1} {y} L{x-7} {y+6}' fill='none' stroke='{fill}' "
            f"stroke-opacity='{opacity}' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/>")


def card(s, W=1200, H=330):
    p, name_size = s["fg"], s.get("name_size", 80)
    b = [f"<defs>{grain(opacity=.09)}<clipPath id='c'><rect width='{W}' height='{H}' rx='24'/></clipPath></defs>",
         f"<g clip-path='url(#c)'><rect width='{W}' height='{H}' fill='{s['card']}'/><rect width='{W}' height='{H}' filter='url(#grain)'/></g>",
         f"<rect x='.5' y='.5' width='{W-1}' height='{H-1}' rx='24' fill='none' stroke='{p}' stroke-opacity='.10'/>",
         text(56, 68, s["n"], size=20, weight=700, fill=s["accent"], ls=2.4),
         text(100, 68, s["label"], size=20, weight=700, fill=p, ls=2.6, opacity=.82),
         text(W - 84, 68, "READ THE CASE STUDY", size=16, weight=700, fill=p, ls=2.2, opacity=.6, anchor="end"),
         arrow(W - 56, 62, fill=p, opacity=.6),
         f"<line x1='56' y1='92' x2='{W-56}' y2='92' stroke='{p}' stroke-opacity='.22'/>",
         text(52, 180, s["name"], size=name_size, weight=600, fill=p, ls=-3),
         lines(56, 240, s["sub"], size=34, lh=46, weight=400, fill=p, opacity=.74),
         f"<line x1='800' y1='124' x2='800' y2='292' stroke='{p}' stroke-opacity='.22'/>"]
    for i, (big, label) in enumerate(s["stats"]):
        y = 172 + i * 92
        b.append(text(832, y, big, size=60, weight=600, fill=p, ls=-2))
        b.append(text(834, y + 32, label, size=22, weight=500, fill=p, opacity=.74))
    stats = ". ".join(f"{big} {label}" for big, label in s["stats"])
    name = s.get("full", s["name"])
    return svg(W, H, "\n".join(b), title=f"{s['n']} {name}",
               desc=f"{name}: {' '.join(s['sub'])} {stats}. Read the case study.")


def banner(th, W=1200, H=430):
    dark = th == "dark"
    bg, ink = (INK, PAPER) if dark else (PAPER, INK)
    b = [f"<defs>{grain(opacity=.09)}<clipPath id='c'><rect width='{W}' height='{H}' rx='28'/></clipPath></defs>",
         f"<g clip-path='url(#c)'><rect width='{W}' height='{H}' fill='{bg}'/><rect width='{W}' height='{H}' filter='url(#grain)'/></g>",
         f"<rect x='.5' y='.5' width='{W-1}' height='{H-1}' rx='28' fill='none' stroke='{ink}' stroke-opacity='.10'/>",
         text(72, 80, "SELLER, OPERATOR, BUILDER", size=17, weight=700, fill=RED, ls=2.6),
         f"<line x1='72' y1='104' x2='{W-72}' y2='104' stroke='{ink}' stroke-opacity='.2'/>",
         text(66, 228, "Ryan O’Connor", size=104, weight=600, fill=ink, ls=-3.5),
         text(72, 296, "You either build it or you sell it.", size=36, weight=400, fill=ink, opacity=.74),
         text(72, 344, "I build what I sell.", size=36, weight=600, fill=ink),
         text(72, 396, "ryanjoconnor.com", size=17, weight=500, fill=ink, opacity=.5)]
    # the six case studies below, as tiles in their own colours
    tw, gap, x0, y0 = 88, 14, W - 72 - 3 * 88 - 2 * 14, 140
    for i, s in enumerate(STUDIES):
        x, y = x0 + (i % 3) * (tw + gap), y0 + (i // 3) * (tw + gap)
        b.append(f"<rect x='{x}' y='{y}' width='{tw}' height='{tw}' rx='14' fill='{s['card']}' stroke='{ink}' stroke-opacity='.14'/>")
        b.append(f"<circle cx='{x+20}' cy='{y+20}' r='5' fill='{s['accent']}'/>")
        b.append(text(x + 14, y + tw - 16, s["n"], size=30, weight=700, fill=s["fg"], ls=-1))
    b.append(text(x0, y0 + 2 * tw + gap + 42, "SIX CASE STUDIES, BELOW", size=13.5, weight=700, fill=ink, ls=2.2, opacity=.55))
    return svg(W, H, "\n".join(b), title="Ryan O’Connor",
               desc="Ryan O’Connor. Seller, operator, builder. You either build it or you sell it. I build what I sell. "
                    "Six tiles, one for each case study below.")


if __name__ == "__main__":
    write_themed(OUT / "banner.svg", banner)
    for s in STUDIES:
        write(OUT / f"{s['repo']}.svg", card(s))
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
