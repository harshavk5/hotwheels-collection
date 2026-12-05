# The 1:64 Museum

Live: https://the-164-museum.harsha-kandikonda.workers.dev (Cloudflare Workers static assets, auto-deploys from main)

A personal Hot Wheels collection, presented as a museum exhibition site.

- **View it:** open `index.html` in a browser, or serve the folder with `python3 -m http.server` and visit http://localhost:8000.
- **Photos:** the images in `img/` come from the Hot Wheels Wiki ([hotwheels.fandom.com](https://hotwheels.fandom.com)), licensed CC BY-SA. `img/manifest.json` records which wiki page each photo came from.
- **Missing photos:** `python3 tools/fetch_photos.py img` re-fetches any that are missing (it keeps the ones already downloaded).
- **Files:** Collection data lives in collection.js; the page layout is index.html.
- **History:** Earlier designs are tagged in git: v2 to v9 (git checkout v7 -- index.html to see one).
