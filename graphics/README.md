# The graphics

Every image on this profile is an SVG drawn by the code in this folder. That keeps them sharp at any size and means they can be rebuilt when the numbers change rather than redrawn by hand. The banner follows GitHub's light and dark mode; each card keeps its case study's own colour in both.

From the top of the repo, with Python 3 and nothing to install:

```
python3 graphics/build.py
```

It rewrites everything in `assets/`.

| File | What it is |
|---|---|
| `kit.py` | The shared drawing kit: colors, type, the header card, the stat strip. The same file in every case study. |
| `build.py` | This repo's graphics: the banner and the six cards. |
| `hanken-latin.woff2` | The typeface, Hanken Grotesk, embedded in each SVG so it renders the same everywhere. |
| `OFL.txt` | The typeface's license, the SIL Open Font License. |
