# byaHERO website

A static marketing and explainer site for byaHERO. It uses no framework and has no build step, so Vercel serves the `public/` folder as-is.

```
biyahero-web/
  public/            what gets deployed
    index.html       the page
    styles.css       styles (colour tokens match biyahero-ui/build_ui.py)
    main.js          tabs, step navigation, fare demo, lightbox
    404.html
    favicon.svg
    screens/         SVG screens copied from ../biyahero-ui/svg
  scripts/
    sync_screens.py  re-copies the screens after you regenerate the UI kit
  vercel.json        output dir, clean URLs, cache and security headers
```

## Preview locally

```
cd public
python -m http.server 8000
```

Then open http://localhost:8000.

## Deploy to Vercel

**Option A: Vercel CLI**

```
npm i -g vercel
vercel login
vercel          # preview deployment
vercel --prod   # production
```

Run these commands from the `biyahero-web` folder. When the CLI asks about settings, accept the defaults, because `vercel.json` already sets them.

**Option B: from GitHub**

1. Push `biyahero-web` to a GitHub repository.
2. At vercel.com, select **Add New → Project** and import the repository.
3. If the repository contains more than this folder, set **Root Directory** to `biyahero-web`.
4. Set **Framework Preset** to **Other**, then select **Deploy**.

## Updating the screens

After you change the UI kit:

```
python ../biyahero-ui/build_ui.py
python scripts/sync_screens.py
```

The sync script adds a sans-serif font fallback to each SVG. Browsers can't load web fonts inside SVGs shown as `<img>`, so without the fallback the text would render in a serif font.

## Before going public

Names, fares and counts on the screens are sample data, and so are the amounts in the fare demo (`FARE`, `MIN` and `CAP` near the bottom of `public/main.js`). Replace them with official TRU values once they're available.
