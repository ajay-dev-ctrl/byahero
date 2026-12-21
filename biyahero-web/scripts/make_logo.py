"""Build the website's logo files from the source artwork.

Input : brand/logo-source.jpg (logo on a plain white background)
Output: public/logo.png, favicon.ico, favicon-32.png, icon-192.png, icon-512.png,
        apple-touch-icon.png, og-image.png

Only the white *around* the pin becomes transparent; the white disc inside the
pin stays white. Run:  python scripts/make_logo.py
"""
import os
from collections import deque
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
SRC = os.path.join(ROOT, 'brand', 'logo-source.jpg')
PUB = os.path.join(ROOT, 'public')

GREEN = (14, 124, 102)
INK = (15, 23, 42)
MUTED = (71, 85, 105)


def cut_out(img):
    """Flood-fill the near-white background from the edges and make it transparent,
    with soft alpha on the anti-aliased border so the edge has no white halo."""
    img = img.convert('RGB')
    w, h = img.size
    px = img.load()
    bg = bytearray(w * h)          # 1 = background
    near_white = lambda p: min(p) >= 235
    q = deque()
    for x in range(w):
        q.append((x, 0)); q.append((x, h - 1))
    for y in range(h):
        q.append((0, y)); q.append((w - 1, y))
    while q:
        x, y = q.popleft()
        i = y * w + x
        if bg[i] or not near_white(px[x, y]):
            continue
        bg[i] = 1
        if x > 0: q.append((x - 1, y))
        if x < w - 1: q.append((x + 1, y))
        if y > 0: q.append((x, y - 1))
        if y < h - 1: q.append((x, y + 1))

    out = Image.new('RGBA', (w, h))
    op = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b = px[x, y]
            if bg[y * w + x]:
                op[x, y] = (255, 255, 255, 0)
                continue
            # pixels touching the background are edge pixels: unmix them from white
            edge = any(0 <= nx < w and 0 <= ny < h and bg[ny * w + nx]
                       for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1),
                                      (x - 2, y), (x + 2, y), (x, y - 2), (x, y + 2)))
            if edge:
                a = max(0.0, min(1.0, (255 - min(r, g, b)) / 220.0))
                if a <= 0.02:
                    op[x, y] = (255, 255, 255, 0)
                    continue
                un = lambda c: int(max(0, min(255, (c - (1 - a) * 255) / a)))
                op[x, y] = (un(r), un(g), un(b), int(a * 255))
            else:
                op[x, y] = (r, g, b, 255)
    return out


def square(img, pad_ratio=0.06):
    box = img.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    img = img.crop(box)
    side = int(max(img.size) * (1 + 2 * pad_ratio))
    canvas = Image.new('RGBA', (side, side), (255, 255, 255, 0))
    canvas.paste(img, ((side - img.width) // 2, (side - img.height) // 2), img)
    return canvas


def on_bg(img, size, bg, scale=0.82):
    """Logo centred on a solid background (for icons that can't be transparent)."""
    c = Image.new('RGBA', (size, size), bg + (255,))
    s = int(size * scale)
    logo = img.resize((s, s), Image.LANCZOS)
    c.paste(logo, ((size - s) // 2, (size - s) // 2), logo)
    return c.convert('RGB')


def font(size, bold=True):
    names = ['segoeuib.ttf', 'arialbd.ttf'] if bold else ['segoeui.ttf', 'arial.ttf']
    for n in names:
        for d in ('C:/Windows/Fonts', '/usr/share/fonts/truetype/dejavu', '/Library/Fonts'):
            p = os.path.join(d, n)
            if os.path.exists(p):
                return ImageFont.truetype(p, size)
    return ImageFont.truetype('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf', size)


def og_image(logo):
    W, H = 1200, 630
    im = Image.new('RGB', (W, H), (248, 250, 252))
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - 14, W, H], fill=GREEN)
    d.rectangle([0, H - 14, W // 3, H], fill=(245, 165, 36))
    L = logo.resize((400, 400), Image.LANCZOS)
    im.paste(L, (90, (H - 400) // 2 - 6), L)
    x = 540
    f1 = font(108)
    d.text((x, 150), 'bya', font=f1, fill=INK)
    d.text((x + d.textlength('bya', font=f1), 150), 'HERO', font=f1, fill=GREEN)
    f2 = font(40)
    d.text((x, 300), 'Fair tricycle rides in', font=f2, fill=INK)
    d.text((x, 350), 'Tuguegarao City', font=f2, fill=INK)
    f3 = font(28, bold=False)
    d.text((x, 432), 'Book by app, at a sari-sari store, or by SMS.', font=f3, fill=MUTED)
    return im


def main():
    logo = square(cut_out(Image.open(SRC)))
    big = logo.resize((1024, 1024), Image.LANCZOS)

    big.resize((256, 256), Image.LANCZOS).save(os.path.join(PUB, 'logo.png'), optimize=True)
    big.resize((32, 32), Image.LANCZOS).save(os.path.join(PUB, 'favicon-32.png'), optimize=True)
    big.save(os.path.join(PUB, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])
    on_bg(big, 192, (255, 255, 255)).save(os.path.join(PUB, 'icon-192.png'), optimize=True)
    on_bg(big, 512, (255, 255, 255)).save(os.path.join(PUB, 'icon-512.png'), optimize=True)
    on_bg(big, 180, (255, 255, 255)).save(os.path.join(PUB, 'apple-touch-icon.png'), optimize=True)
    og_image(big).save(os.path.join(PUB, 'og-image.png'), optimize=True)
    for n in ('logo.png', 'favicon.ico', 'favicon-32.png', 'icon-192.png', 'icon-512.png', 'apple-touch-icon.png', 'og-image.png'):
        print('%-22s %6.1f KB' % (n, os.path.getsize(os.path.join(PUB, n)) / 1024))


if __name__ == '__main__':
    main()
