# byaHERO

Offline-first, store-based tricycle booking for Tuguegarao City. Fares follow the City Fare Matrix. Commuters book in the app or at a partner sari-sari store, and drivers accept by SMS on a keypad phone.

**Live site:** https://byahero-app.vercel.app

| Folder | What it is |
|---|---|
| [`biyahero-web/`](biyahero-web/) | The public website (static HTML/CSS/JS, deployed on Vercel). See its README for how to preview it locally and deploy. |
| [`biyahero-ui/`](biyahero-ui/) | UI kit generator. `python build_ui.py` writes every app screen as an editable SVG for Figma. |

To update the website's screens after you change the UI kit:

```
python biyahero-ui/build_ui.py
python biyahero-web/scripts/sync_screens.py
```

Names, fares and counts in the screens are sample data.
