# Cozy Crochet Club free pattern library

Static pages for https://cozycrochet.club/free-crochet-patterns, built to rank for
"free crochet patterns" and the long-tail "free crochet [thing] pattern" searches.

Do not merge this folder into `main` of this repo: `main` is served on riside.com, and these
pages belong on cozycrochet.club only. This branch is the source of truth for the generator and
the hand-off point for deploys.

## What is in it

- `public/` is the deploy snapshot. Its contents go into `public/` of the live site repo
  (chloemn07/stitch-together-haven, branch `main`), so `public/free-crochet-patterns/x/index.html`
  is served at `/free-crochet-patterns/x`.
  - 1 hub, 13 category roundups and 17 original patterns (31 pages).
  - `img/`: pattern heroes (`<slug>.webp`, 1280x720), card thumbs (`<slug>-sm.webp`), social
    images (`<slug>.jpg`, `cat-<slug>.jpg`) and hub tiles (`tile-<slug>.webp`).
  - `sitemap-patterns.xml`, which the live `robots.txt` already lists.
- `src/lib`: the generator.
  - `theme.py`: the live site's look (colours, Inter and Instrument Serif, header, footer, app CTA).
  - `pats_a.py` to `pats_d.py`: the 17 original patterns.
  - `cats.py`: the categories, hub copy and FAQs.
  - `build.py`: page templates and JSON-LD.
  - `svg.py`: the drawings.
  - `make.py`: writes everything.
  - `verify.py`: re-derives every stitch count and runs the house-style checks.
  - `render.js` and `convert.py`: make the images.
- `src/data`: the app's own data.
  - `curated.json`: 336 free patterns by independent designers, from the app's public
    `curated_patterns_public` view.
  - `app_patterns.json`: the 16 club patterns already live at `/patterns/<slug>`.

## Rebuild

```
cd src
python3 lib/make.py            # pages + sitemap -> out/public, art list -> out/render.json
python3 lib/verify.py          # must say 0 failures
node lib/render.js out/render.json out/public/free-crochet-patterns/img   # needs playwright
python3 lib/convert.py out/public/free-crochet-patterns/img              # needs pillow, numpy
```

Then copy `src/out/public/` over `public/` here.

## Rules the pages follow

- Original patterns are written from scratch and checked by `verify.py`.
- Third-party patterns get their title, a short description, the designer's credit and a link
  to their own page. Their patterns are never copied.
- No em dashes. Titles are 65 characters or less, and descriptions are 70 to 175 characters.
- Lowercase UI copy, matching the live site.
