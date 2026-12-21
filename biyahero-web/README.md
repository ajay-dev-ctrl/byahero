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

The site is live at https://byahero-app.vercel.app (Vercel project `byahero-app`, Root Directory `biyahero-web`).

**Automatic deploys (not enabled yet):** once it is committed and the secrets below are set, the GitHub Actions workflow in [`.github/workflows/deploy.yml`](../.github/workflows/deploy.yml) deploys every push to `main` to production, then checks that the live site responds. Each pull request gets a preview deployment, and the workflow posts the preview link as a comment on the PR. You can also start a deploy by hand from the repo's **Actions** tab (**Deploy to Vercel → Run workflow**).

Until then, deploy manually with the CLI as described below.

The workflow needs three repository secrets (**Settings → Secrets and variables → Actions**):

| Secret | Value |
|---|---|
| `VERCEL_TOKEN` | A token from https://vercel.com/account/tokens |
| `VERCEL_ORG_ID` | `orgId` from `.vercel/project.json` |
| `VERCEL_PROJECT_ID` | `projectId` from `.vercel/project.json` |

**Manual deploys with the CLI:** run these commands from the **repository root**, not from this folder, because the project's Root Directory is `biyahero-web`:

```
npm i -g vercel
vercel login
vercel link     # once, choose the byahero-app project
vercel          # preview deployment
vercel --prod   # production
```

## Updating the screens

After you change the UI kit:

```
python ../biyahero-ui/build_ui.py
python scripts/sync_screens.py
```

The sync script adds a sans-serif font fallback to each SVG. Browsers can't load web fonts inside SVGs shown as `<img>`, so without the fallback the text would render in a serif font.

## Before going public

Names, fares and counts on the screens are sample data, and so are the amounts in the fare demo (`FARE`, `MIN` and `CAP` near the bottom of `public/main.js`). Replace them with official TRU values once they're available.
