# CLAUDE.md · mangaroa-website-v5

## What this is
A static, clickable mock-up of the Mangaroa Farms homepage (wireframe v5). It's for reviewing layout and behaviour, not the production site. Keep `<meta name="robots" content="noindex">` and the "Wireframe mock-up" tag in place.

## Figma source (read only, never edit)
- File key `vPpOxjfJ3aXY3UyBN9IMuV`, page "Website wireframes".
- Desktop frame `531:2` (1440 wide). Mobile frame `531:406` is an older layout, only a loose guide.
- Hidden layers are old versions. Skip anything with `visible=false`.
- Section order and node ids: 531:3 top bar, 531:27 hero, 553:2 featured logos, 531:332 What we do, 538:2 community split, 540:2 Drop in any day, 540:26 events marquee, 540:101 Connecting people split, 544:2 impact, 544:11 themes ticker, 531:61 purpose quote, 548:2 native forest split, 550:2 village, 552:2 stories, 557:8 FAQ, 531:282 newsletter, 560:2 footer.
- 550:31 is an alternate village section. It's left out on purpose.
- Behaviour notes sit as text layers beside the frame (540:172, 544:64, 550:60, 552:129).

## Files
- `index.html` holds all copy, taken word for word from Figma. Don't write new copy.
- `styles.css` holds the design tokens at the top. Headings use one variable, `--font-heading` (Tiro Devanagari Marathi now; G may switch it to Helvetica Neue).
- `main.js` runs the marquees (loop right to left, pause on hover, drag or swipe), the impact count-up, the FAQ accordion and the phone menu. All motion stops under `prefers-reduced-motion`.
- `images/` are exported from Figma image fills, resized with `sips` and kept under about 400 KB each.

## Links
URLs come from Figma prototype reactions. Anything without one is `#`.

## Deploy
- Static site on Vercel, no build command, output is the repo root. `vercel.json` adds a `noindex` header.
- The Vercel project should sit in the same Vercel team as the other Mangaroa-Farms repos (stories, events), linked to this GitHub repo so a push to `main` deploys.
- No custom domain. The repo homepage points at the `*.vercel.app` URL.

## Gotchas
- Fonts load from Google Fonts: Tiro Devanagari Marathi (headings), Inter (body), Jost (eyebrows), Source Serif 4 italic (purpose quote).
- Marquee tracks are cloned in JS for the loop. Clones are `aria-hidden` and their links are taken out of the tab order.
- Gold buttons are `#C9A24B` with dark green text `#1F3A2A` (G's update, 16 Dec 2026).
