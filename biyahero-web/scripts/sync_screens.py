"""Copy the UI kit SVGs into the website, adding a sans-serif font fallback.

The SVGs from ../biyahero-ui name only the Inter font. When a browser shows an SVG
as an <img>, it cannot load web fonts, so without a fallback the text would render
in a serif font. This script adds a system sans-serif stack.

Run after regenerating the UI kit:
    python ../biyahero-ui/build_ui.py
    python scripts/sync_screens.py
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.normpath(os.path.join(HERE, '..', '..', 'biyahero-ui', 'svg'))
DST = os.path.normpath(os.path.join(HERE, '..', 'public', 'screens'))
STACK = "Inter, 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, 'Helvetica Neue', Arial, sans-serif"

os.makedirs(DST, exist_ok=True)
count = 0
for name in sorted(os.listdir(SRC)):
    if not name.endswith('.svg'):
        continue
    with open(os.path.join(SRC, name), encoding='utf8') as f:
        svg = f.read()
    svg = re.sub(r'font-family="Inter"', 'font-family="%s"' % STACK, svg)
    with open(os.path.join(DST, name), 'w', encoding='utf8') as f:
        f.write(svg)
    count += 1
print('copied %d screens to %s' % (count, DST))
