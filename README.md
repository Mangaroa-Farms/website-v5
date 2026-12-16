# Mangaroa Farms homepage, wireframe v5

A clickable mock-up of the new Mangaroa Farms homepage, built from the v5 desktop wireframe in Figma. It's a draft, not the real site: every page carries a `noindex` tag and a small "Wireframe mock-up" label.

- **Figma source:** file `vPpOxjfJ3aXY3UyBN9IMuV`, page "Website wireframes", desktop frame `531:2` ("01 Homepage, desktop v5 · reference 16 Dec").
- **Stack:** plain HTML, CSS and vanilla JS. No build step.

## Run it locally

```
python3 -m http.server 4377
```

Then open http://localhost:4377.

## Deploy

The site is static, so Vercel serves the repo root as is. Pushing to `main` deploys once the repo is linked to a Vercel project. See `CLAUDE.md` for details.
