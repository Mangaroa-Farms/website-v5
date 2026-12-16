# Mangaroa Farms website, wireframe v5

A clickable mock-up of the new Mangaroa Farms site, built from the v5 wireframes in Figma. It's a draft, not the real site: every page carries a `noindex` tag and a small "Wireframe mock-up" label.

**Live preview:** https://mangaroa-farms.github.io/website-v5/

- **Figma source:** file `vPpOxjfJ3aXY3UyBN9IMuV`, page "Website wireframes". Page frame ids are listed in `CLAUDE.md`.
- **Stack:** plain HTML, CSS and vanilla JS. One small Python script builds the pages.

## Pages

| Nav | Page | File |
|---|---|---|
| Home | Homepage | `index.html` |
| Purpose | About us, people, impact, Biome Trust, Ma Earth | `purpose.html` |
| Farm | Market garden, PYO, meat, reforestation, Predator Free, MRV, water | `farm.html` |
| Learn | Earth School, education workshops, blog, Worldschool | `learn.html` |
| Life | Life in the valley, network, things to do | `life.html` |
| Explore ▾ | Visit us | `visit-us.html` |
| Explore ▾ | Stay with us | `stay.html` |
| Explore ▾ | Book your event | `book-your-event.html` |
| Explore ▾ | Volunteer | `volunteer.html` |
| Explore ▾ | Order meat online | `order-meat.html` |
| Explore ▾ | Stories | `stories.html` |
| Footer | Contact | `contact.html` |

## How to edit

All the copy, images and links for the inner pages live in one file: `build/build.py`. Don't edit the `.html` files for those pages by hand, because the next build overwrites them.

1. Open `build/build.py` and find the page under `BUILD["farm"]`, `BUILD["learn"]` and so on. Each section is one line: a hero, a split (image left `"L"` or right `"R"`), a card row, and so on. Change the words inside the quotes.
2. To change where a button goes, find its label in the `LINKS` list near the top and change the URL. A label that isn't listed goes to `#`.
3. The nav, Explore dropdown and footer columns are also in `build/build.py` (`EXPLORE` and `FOOTER_COLS`). Change them once and every page updates.
4. To swap a photo, add a JPG to `images/p/` and put its file name (without `.jpg`) in place of the old one.
5. Run the build from the repo root:

   ```
   python3 build/build.py
   ```

6. Check it locally (below), then commit and push. GitHub Pages updates the live preview in about a minute.

The homepage (`index.html`) is mostly hand-written. The build only swaps in its nav, footer, "Drop in any day" cards and photo banner, so edit the rest of the homepage directly in `index.html`.

Styles are in `styles.css`. If you change `styles.css` or `main.js`, bump the `?v=` number on them in `build/build.py` and `index.html` so phones don't keep the old version.

[Square brackets] mark copy that's still to come. Search for `[` to find them all.

## Run it locally

```
python3 -m http.server 4377
```

Then open http://localhost:4377.

## Deploy

GitHub Pages serves the `main` branch. Every push to `main` goes live at the preview link above.
