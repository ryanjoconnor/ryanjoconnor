"""Profile README graphics: the banner, and one card per case study.

Each card is drawn in its case study's own colour, the colour of its card on ryanjoconnor.com,
so it looks the same in GitHub's light and dark mode. The banner follows the viewer's theme."""
import pathlib
import sys
from kit import *  # noqa: F403

OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "assets")
NIGHT = "#101822"
YELLOW = "#ffd603"

# repo, numeral, label, name, subtitle, card colour, accent, text colour. Shipping AI Code leads (Ryan, 5 Dec 2026:
# "That's what people are going to want to know and understand first"); Command Center came off the profile the same day.
STUDIES = [
    dict(repo="shipping-ai-code", n="01", label="ENGINEERING", name="Shipping AI Code",
         sub=["How every system below gets planned, tracked", "and checked before anything ships."],
         card=LILAC, accent=PAPER, fg=PAPER),
    dict(repo="front-desk", n="02", label="CUSTOMER OPERATIONS", name="Front Desk",
         sub=["Moves people in our training platform, bills", "in Stripe, updates HubSpot, replies in Gmail."],
         card="#262625", accent=RED, fg=PAPER),
    dict(repo="name-tag", n="03", label="CONTACTS", name="Name Tag",
         sub=["Turns a personal email into a professional", "HubSpot profile via Clay, for ICP analysis."],
         card=TONE_RED, accent=PAPER, fg=PAPER),
    dict(repo="ad-shop", n="04", label="PAID ADS", name="Ad Shop",
         sub=["An ad agency run by agents for my company,", "across LinkedIn, HubSpot and Google Analytics."],
         card=NAVY, accent=RED, fg=PAPER),
    dict(repo="abenaki", n="05", label="SKI CLUB", name="Abenaki Ski Team",
         sub=["A custom website and CMS for the ski club", "my boys love, on Next.js, Stripe and Vercel."],
         card=NIGHT, accent=YELLOW, fg=PAPER),
    dict(repo="custom-connectors", n="06", label="PLUMBING", name="Custom Connectors",
         sub=["Connectors I built so my agents can work in", "Gmail, Calendar, HubSpot and LinkedIn Ads."],
         card=PAPER, accent=RED, fg=INK),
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
         text(56, 68, s["label"], size=20, weight=700, fill=s["accent"], ls=2.6),
         text(W - 84, 68, "READ THE CASE STUDY", size=16, weight=700, fill=p, ls=2.2, opacity=.6, anchor="end"),
         arrow(W - 56, 62, fill=p, opacity=.6),
         f"<line x1='56' y1='92' x2='{W-56}' y2='92' stroke='{p}' stroke-opacity='.22'/>",
         text(52, 180, s["name"], size=name_size, weight=600, fill=p, ls=-3),
         lines(56, 240, s["sub"], size=34, lh=46, weight=400, fill=p, opacity=.74),
         text(W - 50, 296, s["n"], size=176, weight=700, fill=p, ls=-7, anchor="end")]
    name = s.get("full", s["name"])
    return svg(W, H, "\n".join(b), title=f"{s['n']} {name}",
               desc=f"{name}: {' '.join(s['sub'])} Read the case study.")


# The Jim Henson line that opens ryanjoconnor.com (Ryan, 5 Dec 2026: no squares, the quote instead).
QUOTE = ["There’s no word yet", "for good friends", "who’ve just met.”"]

# Seller, Operator, Builder in the site's role colours (globals.css, .role-*): Seller in the text
# colour, Operator green, Builder red (Ryan, 5 Dec 2026). The site's green, #5fb48e, sits on dark
# only; on the light paper it falls to 2.2:1, so light mode takes a deeper shade of it, at the
# same contrast as the red (3.6:1). The commas stay quiet so the colour is on the words.
OPERATOR = {"light": "#3a8c69", "dark": "#5fb48e"}


def roles(x, y, th, *, size, ink):
    words = [("Seller", ink), ("Operator", OPERATOR[th]), ("Builder", RED)]
    parts = []
    for i, (word, colour) in enumerate(words):
        parts.append(f"<tspan fill='{colour}'>{word}</tspan>")
        if i < len(words) - 1:
            parts.append(f"<tspan fill='{ink}' fill-opacity='.4'>, </tspan>")
    return f"<text x='{x}' y='{y}' font-size='{size}' font-weight='500'>{''.join(parts)}</text>"


def banner(th, W=1200, H=344):
    """Name on the left, the Henson quote on the right, held together by three shared lines:
    the quote's first capitals start level with the name's, its last line sits on the subtitle's
    baseline, and the attribution sits on the address's. Its longest line ends 72 from the right
    edge, the same margin as the left, and its opening mark hangs outside so the words line up."""
    dark = th == "dark"
    bg, ink = (INK, PAPER) if dark else (PAPER, INK)
    qx, qy, qlh, base = 790, 101, 54.5, 268
    b = [f"<defs>{grain(opacity=.09)}<clipPath id='c'><rect width='{W}' height='{H}' rx='28'/></clipPath></defs>",
         f"<g clip-path='url(#c)'><rect width='{W}' height='{H}' fill='{bg}'/><rect width='{W}' height='{H}' filter='url(#grain)'/></g>",
         f"<rect x='.5' y='.5' width='{W-1}' height='{H-1}' rx='28' fill='none' stroke='{ink}' stroke-opacity='.10'/>",
         text(66, 140, "Ryan O’Connor", size=96, weight=600, fill=ink, ls=-3.5),
         roles(72, qy + 2 * qlh, th, size=36, ink=ink),
         text(72, base, "ryanjoconnor.com", size=19, weight=500, fill=ink, opacity=.5),
         text(qx - 1, qy, "“", size=40, weight=500, fill=ink, anchor="end"),
         lines(qx, qy, QUOTE, size=40, lh=qlh, weight=500, fill=ink, ls=-1),
         # plain, like the address it shares a line with: the colour stays on the three roles
         text(qx + 1, base, "JIM HENSON", size=16, weight=700, fill=ink, ls=2.4, opacity=.5)]
    return svg(W, H, "\n".join(b), title="Ryan O’Connor",
               desc="Ryan O’Connor. Seller, operator, builder. "
                    "“There’s no word yet for good friends who’ve just met.” Jim Henson.")


if __name__ == "__main__":
    write_themed(OUT / "banner.svg", banner)
    for s in STUDIES:
        write(OUT / f"{s['repo']}.svg", card(s))
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("*.svg"))))
