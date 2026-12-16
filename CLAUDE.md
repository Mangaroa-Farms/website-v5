# CLAUDE.md · mangaroa-website-v5

## What this is
A static, clickable mock-up of the Mangaroa Farms site (wireframe v5): the homepage plus 11 linked pages. It's for reviewing layout and behaviour, not the production site. Keep `<meta name="robots" content="noindex">` and the "Wireframe mock-up" tag in place.

## Figma source (read only, never edit)
- File key `vPpOxjfJ3aXY3UyBN9IMuV`, page "Website wireframes".
- Desktop frame `531:2` (1440 wide). Mobile frame `531:406` is an older layout, only a loose guide.
- Hidden layers are old versions. Skip anything with `visible=false`.
- Section order and node ids: 531:3 top bar, 531:27 hero, 553:2 featured logos, 531:332 What we do, 538:2 community split, 540:2 Drop in any day, 540:26 events marquee, 540:101 Connecting people split, 544:2 impact, 544:11 themes ticker, 531:61 purpose quote, 548:2 native forest split, 550:2 village, 552:2 stories, 557:8 FAQ, 531:282 newsletter, 560:2 footer.
- 550:31 is an alternate village section. It's left out on purpose.
- Behaviour notes sit as text layers beside the frame (540:172, 544:64, 550:60, 552:129).

## Pages (Dec 2026)
- Main nav: Purpose (`purpose.html`), Farm (`farm.html`), Learn (`learn.html`), Life (`life.html`), Explore dropdown.
- Explore dropdown: Visit us (`visit-us.html`), Stay with us (`stay.html`), Book your event (`book-your-event.html`), Volunteer (`volunteer.html`), Order meat online (`order-meat.html`), Stories (`stories.html`). Plus `contact.html`.
- Figma frames: Purpose 577:2, Farm 577:354, Learn 577:645, Life 577:1078, Visit us 577:1434, Stay 585:2, Book your event 582:230, Volunteer 585:249, Order meat 585:576, Stories 585:804, Contact 582:2. Nav dropdown state 586:1005.
- `build/build.py` writes every page except the body of `index.html`, and swaps the shared header, footer, Drop in cards and banner into `index.html`. Edit copy there, then run `python3 build/build.py`. Don't hand-edit the generated pages.
- Page photos live in `images/p/<first 10 chars of the Figma image hash>.jpg`.

## Files
- `index.html` holds all copy, taken word for word from Figma. Don't write new copy.
- `styles.css` holds the design tokens at the top. Headings use one variable, `--font-heading` (Tiro Devanagari Marathi now; G may switch it to Helvetica Neue).
- `main.js` runs the marquees (loop right to left, pause on hover, drag or swipe), the impact count-up, the FAQ accordion and the phone menu. All motion stops under `prefers-reduced-motion`.
- `images/` are exported from Figma image fills, resized with `sips` and kept under about 400 KB each.

## Links
URLs come from Figma prototype reactions. Anything without one is `#`.

## Deploy
- Live on GitHub Pages from `main`: https://mangaroa-farms.github.io/website-v5/ . `vercel.json` is kept for a later Vercel link.
- The Vercel project should sit in the same Vercel team as the other Mangaroa-Farms repos (stories, events), linked to this GitHub repo so a push to `main` deploys.
- No custom domain. The repo homepage points at the `*.vercel.app` URL.

## Gotchas
- Fonts load from Google Fonts: Tiro Devanagari Marathi (headings), Inter (body), Jost (eyebrows), Source Serif 4 italic (purpose quote).
- Marquee tracks are cloned in JS for the loop. Clones are `aria-hidden` and their links are taken out of the tab order.
- Gold buttons are `#C9A24B` with dark green text `#1F3A2A` (G's update, 16 Dec 2026).
