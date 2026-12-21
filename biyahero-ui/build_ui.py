"""byaHERO UI kit generator.

Writes one SVG per screen plus a full board into ./svg. Every shape and text line
is its own element, and every group has an id, which Figma uses as the layer name.
Edit the TOKENS below to restyle all screens at once, then run:  python build_ui.py
"""
import os
from xml.sax.saxutils import escape

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svg')
os.makedirs(OUT, exist_ok=True)

# ------------------------------------------------------------------ tokens
T = {
    'primary': '#0E7C66', 'primary_dark': '#0A5C4C', 'primary_soft': '#E3F4EF',
    'accent': '#F5A524', 'accent_soft': '#FEF3DC',
    'ink': '#0F172A', 'muted': '#64748B', 'line': '#E2E8F0',
    'bg': '#F8FAFC', 'white': '#FFFFFF',
    'danger': '#DC2626', 'danger_soft': '#FDECEC',
    'info': '#2563EB', 'info_soft': '#E8EFFD',
    'map_land': '#EEF2EA', 'map_road': '#FFFFFF', 'map_major': '#FCE7B2', 'map_water': '#CFE6F3',
    'font': 'Inter',
}
PHONE_W, PHONE_H = 360, 780
_uid = [0]


def uid(name):
    _uid[0] += 1
    return '%s' % name if name else 'el-%d' % _uid[0]


# ------------------------------------------------------------------ primitives
def G(id_, *kids, tx=0, ty=0):
    tr = ' transform="translate(%g %g)"' % (tx, ty) if (tx or ty) else ''
    return '<g id="%s"%s>%s</g>' % (escape(id_), tr, ''.join(kids))


def R(x, y, w, h, fill, r=0, stroke=None, sw=1, id_=None, op=None):
    a = '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s"' % (x, y, w, h, r, fill)
    if stroke:
        a += ' stroke="%s" stroke-width="%g"' % (stroke, sw)
    if op is not None:
        a += ' opacity="%g"' % op
    if id_:
        a += ' id="%s"' % escape(id_)
    return a + '/>'


def C(cx, cy, r, fill, stroke=None, sw=1, id_=None):
    a = '<circle cx="%g" cy="%g" r="%g" fill="%s"' % (cx, cy, r, fill)
    if stroke:
        a += ' stroke="%s" stroke-width="%g"' % (stroke, sw)
    if id_:
        a += ' id="%s"' % escape(id_)
    return a + '/>'


def L(x1, y1, x2, y2, stroke, sw=1, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%g" y1="%g" x2="%g" y2="%g" stroke="%s" stroke-width="%g" stroke-linecap="round"%s/>' % (x1, y1, x2, y2, stroke, sw, d)


def P(d, fill='none', stroke=None, sw=1, id_=None):
    a = '<path d="%s" fill="%s"' % (d, fill)
    if stroke:
        a += ' stroke="%s" stroke-width="%g" stroke-linecap="round" stroke-linejoin="round"' % (stroke, sw)
    if id_:
        a += ' id="%s"' % escape(id_)
    return a + '/>'


def X(x, y, s, size=14, weight=400, fill=None, anchor='start', id_=None):
    fill = fill or T['ink']
    a = '<text x="%g" y="%g" font-family="%s" font-size="%g" font-weight="%d" fill="%s"' % (
        x, y, T['font'], size, weight, fill)
    if anchor != 'start':
        a += ' text-anchor="%s"' % anchor
    if id_:
        a += ' id="%s"' % escape(id_)
    return a + '>%s</text>' % escape(s)


def tw(s, size):
    """Rough text width for Inter."""
    return len(s) * size * 0.56


def wrap(x, y, s, width, size=13, weight=400, fill=None, lh=None):
    lh = lh or size * 1.45
    words, lines, cur = s.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if tw(t, size) > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return ''.join(X(x, y + i * lh, ln, size, weight, fill) for i, ln in enumerate(lines)), len(lines) * lh


# ------------------------------------------------------------------ icons (simple, editable)
def ic_pin(x, y, color, s=1.0):
    return G('Icon / Pin', P('M%g %g c-6 0 -10 4.5 -10 10 c0 7.5 10 18 10 18 s10 -10.5 10 -18 c0 -5.5 -4 -10 -10 -10z' % (x, y - 14 * s),
                             fill=color), C(x, y - 4 * s, 3.6 * s, T['white']))


def ic_dot(x, y, color):
    return G('Icon / Dot', C(x, y, 7, T['white'], color, 3))


def ic_back(x, y, color=None):
    return G('Icon / Back', P('M%g %g l-7 7 l7 7' % (x + 4, y - 7), stroke=color or T['ink'], sw=2.2))


def ic_bell(x, y, color):
    return G('Icon / Bell', P('M%g %g c0-5 3-8 7-8 s7 3 7 8 v5 l2 3 h-18 l2 -3z' % (x - 7, y + 2), stroke=color, sw=1.8),
             L(x - 2, y + 13, x + 2, y + 13, color, 1.8))


def ic_chat(x, y, color):
    return G('Icon / Chat', P('M%g %g h18 a3 3 0 0 1 3 3 v9 a3 3 0 0 1 -3 3 h-10 l-5 4 v-4 h-3 a3 3 0 0 1 -3 -3 v-9 a3 3 0 0 1 3 -3z' % (x - 9, y - 9),
                              stroke=color, sw=1.8))


def ic_shield(x, y, color):
    return G('Icon / Shield', P('M%g %g l8 3 v6 c0 5 -4 8 -8 10 c-4 -2 -8 -5 -8 -10 v-6z' % (x, y - 10), stroke=color, sw=1.8))


def ic_trike(x, y, color):
    """Tiny tricycle glyph."""
    return G('Icon / Tricycle',
             R(x - 12, y - 9, 15, 10, color, 2),
             R(x + 3, y - 5, 9, 6, color, 2),
             C(x - 8, y + 4, 3.2, T['ink']), C(x + 9, y + 4, 3.2, T['ink']))


def ic_store(x, y, color):
    return G('Icon / Store', R(x - 10, y - 4, 20, 12, 'none', 1, color, 1.8),
             P('M%g %g h24 l-2 -6 h-20z' % (x - 12, y - 4), stroke=color, sw=1.8),
             R(x - 3, y + 1, 6, 7, color, 1))


def ic_sms(x, y, color):
    return G('Icon / SMS', R(x - 10, y - 7, 20, 14, 'none', 2, color, 1.8), P('M%g %g l10 7 l10 -7' % (x - 10, y - 6), stroke=color, sw=1.8))


def ic_wifi_off(x, y, color):
    return G('Icon / Offline', P('M%g %g q9 -8 18 0' % (x - 9, y - 2), stroke=color, sw=1.8),
             P('M%g %g q5 -4 10 0' % (x - 5, y + 2), stroke=color, sw=1.8),
             C(x, y + 6, 1.6, color), L(x - 9, y - 7, x + 9, y + 9, color, 1.8))


# ------------------------------------------------------------------ logo
# The official logo (logo.png next to this script) is embedded as a data URI so
# every SVG stays self-contained: it shows in browsers and imports into Figma.
import base64
_LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logo.png')
_LOGO_URI = 'data:image/png;base64,' + base64.b64encode(open(_LOGO, 'rb').read()).decode('ascii')


def logo(x, y, size, badge=None):
    """Official byaHERO logo with its top-left corner at (x, y). badge: fill colour
    of a circle drawn behind it, for backgrounds the green pin would blend into."""
    kids = [C(x + size / 2, y + size / 2, size / 2, badge)] if badge else []
    inset = size * 0.1 if badge else 0
    s = size - 2 * inset
    kids.append('<image x="%g" y="%g" width="%g" height="%g" preserveAspectRatio="xMidYMid meet" '
                'xlink:href="%s"/>' % (x + inset, y + inset, s, s, _LOGO_URI))
    return G('Logo / byaHERO', *kids)


# ------------------------------------------------------------------ components
def status_bar(w=PHONE_W, dark=False):
    c = T['white'] if dark else T['ink']
    return G('Status bar', X(20, 22, '9:41', 13, 600, c),
             R(w - 60, 13, 20, 10, 'none', 2, c, 1.3), R(w - 58, 15, 13, 6, c, 1),
             C(w - 74, 18, 2, c), C(w - 82, 18, 2, c), C(w - 90, 18, 2, c))


def app_bar(title, back=True, right=None):
    kids = [R(0, 32, PHONE_W, 52, T['white'], id_='App bar / bg'), L(0, 84, PHONE_W, 84, T['line'])]
    if back:
        kids.append(ic_back(20, 58))
    kids.append(X(52 if back else 20, 64, title, 18, 700))
    if right:
        kids.append(right)
    return G('App bar', *kids)


def button(x, y, w, label, kind='primary', h=48, id_=None):
    fills = {'primary': (T['primary'], T['white'], None), 'accent': (T['accent'], T['ink'], None),
             'ghost': (T['white'], T['primary'], T['primary']), 'danger': (T['danger'], T['white'], None),
             'soft': (T['primary_soft'], T['primary_dark'], None)}
    bg, fg, st = fills[kind]
    return G(id_ or 'Button / %s / %s' % (kind.title(), label),
             R(x, y, w, h, bg, 12, st, 1.5), X(x + w / 2, y + h / 2 + 5, label, 15, 600, fg, 'middle'))


def chip(x, y, label, bg, fg, id_=None, h=26, icon=None):
    w = tw(label, 12) + 22 + (16 if icon else 0)
    kids = [R(x, y, w, h, bg, h / 2)]
    tx = x + 11
    if icon:
        kids.append(icon(x + 16, y + h / 2, fg))
        tx += 18
    kids.append(X(tx, y + h / 2 + 4, label, 12, 600, fg))
    return G(id_ or 'Chip / %s' % label, *kids), w


def field(x, y, w, label, value, placeholder=False, h=48, lead=None):
    kids = [X(x, y, label, 12, 600, T['muted']),
            R(x, y + 8, w, h, T['white'], 10, T['line'], 1.2)]
    tx = x + 14
    if lead:
        kids.append(lead(x + 20, y + 8 + h / 2, T['primary']))
        tx += 22
    kids.append(X(tx, y + 8 + h / 2 + 5, value, 15, 400, T['muted'] if placeholder else T['ink']))
    return G('Field / %s' % label, *kids)


def card(x, y, w, h, id_='Card', fill=None, stroke=True):
    return R(x, y, w, h, fill or T['white'], 14, T['line'] if stroke else None, 1, id_=id_)


def row_kv(x, y, w, k, v, bold=False, vcolor=None):
    return G('Row / %s' % k, X(x, y, k, 13, 400, T['muted']),
             X(x + w, y, v, 14 if bold else 13, 700 if bold else 500, vcolor or T['ink'], 'end'))


def bottom_nav(active):
    items = [('Home', 'home'), ('Trips', 'trips'), ('Assist', 'assist'), ('Profile', 'profile')]
    kids = [R(0, PHONE_H - 68, PHONE_W, 68, T['white'], id_='Bottom nav / bg'), L(0, PHONE_H - 68, PHONE_W, PHONE_H - 68, T['line'])]
    step = PHONE_W / len(items)
    for i, (lab, key) in enumerate(items):
        cx = step * i + step / 2
        on = key == active
        col = T['primary'] if on else T['muted']
        kids.append(G('Tab / %s' % lab, R(cx - 11, PHONE_H - 52, 22, 18, col if on else 'none', 6, None if on else col, 1.6),
                      X(cx, PHONE_H - 18, lab, 11, 600 if on else 500, col, 'middle')))
    return G('Bottom nav', *kids)


def home_indicator(dark=False):
    return R(PHONE_W / 2 - 60, PHONE_H - 10, 120, 4, T['white'] if dark else T['ink'], 2, id_='Home indicator')


def map_block(x, y, w, h, route=True, id_='Map'):
    """Stylised map of a few city blocks with a river and a route."""
    k = [R(x, y, w, h, T['map_land'], id_='Map / land'),
         P('M%g %g C %g %g %g %g %g %g L %g %g L %g %g Z' % (x + w * 0.72, y, x + w * 0.8, y + h * 0.35, x + w * 0.65, y + h * 0.6,
                                                            x + w * 0.82, y + h, x + w, y + h, x + w, y), fill=T['map_water'], id_='Map / river')]
    for i in range(1, 6):
        k.append(L(x, y + h * i / 6, x + w * 0.74, y + h * i / 6 + 8, T['map_road'], 6))
    for i in range(1, 5):
        k.append(L(x + w * i / 5 - 10, y, x + w * i / 5 + 6, y + h, T['map_road'], 6))
    k.append(L(x, y + h * 0.5, x + w * 0.74, y + h * 0.46, T['map_major'], 10))
    k.append(L(x + w * 0.38, y, x + w * 0.42, y + h, T['map_major'], 10))
    if route:
        k.append(P('M%g %g L %g %g L %g %g L %g %g' % (x + w * 0.18, y + h * 0.78, x + w * 0.22, y + h * 0.5,
                                                      x + w * 0.41, y + h * 0.48, x + w * 0.44, y + h * 0.2),
                   stroke=T['primary'], sw=5, id_='Map / route'))
        k.append(ic_dot(x + w * 0.18, y + h * 0.78, T['primary']))
        k.append(ic_pin(x + w * 0.44, y + h * 0.2 + 4, T['accent']))
    return G(id_, *k)


def phone(name, *kids, bg=None):
    """A phone frame: everything inside is clipped to 360x780."""
    cid = 'clip-' + name.replace(' ', '-').replace('/', '').lower()
    return ('<g id="%s"><defs><clipPath id="%s"><rect width="%d" height="%d" rx="28"/></clipPath></defs>'
            '<g clip-path="url(#%s)">%s%s</g>%s</g>') % (
        escape(name), cid, PHONE_W, PHONE_H, cid, R(0, 0, PHONE_W, PHONE_H, bg or T['bg'], id_='Background'),
        ''.join(kids), R(0.5, 0.5, PHONE_W - 1, PHONE_H - 1, 'none', 28, T['line'], 1, id_='Frame outline'))


# ================================================================== SCREENS
SAMPLE = 'Sample data'
screens = []   # (group, role, name, svg_markup, width, height)


def add(role, name, markup, w=PHONE_W, h=PHONE_H):
    screens.append((role, name, markup, w, h))


# ---------- C1 Welcome / login
def c1():
    k = [R(0, 0, PHONE_W, 430, T['primary'], id_='Hero bg'),
         status_bar(dark=True),
         logo(PHONE_W / 2 - 66, 90, 132, badge=T['white']),
         X(PHONE_W / 2, 270, 'byaHERO', 34, 800, T['white'], 'middle', id_='App name'),
         X(PHONE_W / 2, 300, 'Fair tricycle rides in Tuguegarao City', 14, 500, '#CDEDE5', 'middle', id_='Tagline'),
         X(PHONE_W / 2, 360, 'Fares follow the City Fare Matrix', 13, 400, '#CDEDE5', 'middle'),
         R(0, 400, PHONE_W, 400, T['bg'], 28, id_='Sheet'),
         X(24, 450, 'Sign in', 22, 700),
         X(24, 474, 'We will send a one-time code by SMS.', 13, 400, T['muted']),
         field(24, 505, 312, 'Mobile number', '+63  9XX XXX XXXX', placeholder=True),
         button(24, 585, 312, 'Send code', id_='Button / Send code'),
         X(PHONE_W / 2, 664, 'No smartphone? Book at any partner sari-sari store.', 12, 500, T['muted'], 'middle'),
         G('Link / Find a store', X(PHONE_W / 2, 688, 'Find a partner store', 13, 700, T['primary'], 'middle')),
         home_indicator()]
    add('Commuter app', 'C1 Welcome and sign in', phone('C1 Welcome and sign in', *k))


# ---------- C2 Home
def c2():
    ch, _ = chip(20, 98, 'Offline: bookings sync when online', T['accent_soft'], '#9A6200', icon=ic_wifi_off)
    k = [status_bar(),
         G('Header', X(20, 62, 'Good evening, Ana', 20, 700), X(20, 82, 'Brgy. Ugac Sur, Tuguegarao', 12, 500, T['muted']),
           ic_bell(PHONE_W - 32, 58, T['ink'])),
         ch,
         map_block(0, 134, PHONE_W, 300, route=False),
         ic_pin(PHONE_W / 2, 290, T['primary']),
         G('Where to card', card(16, 404, 328, 156),
           X(32, 434, 'Where are you going?', 16, 700),
           field(32, 450, 296, '', 'Search barangay or landmark', placeholder=True, h=44, lead=ic_pin),
           G('Recent', chip(32, 514, 'Centro 10', T['primary_soft'], T['primary_dark'])[0],
             chip(118, 514, 'Carig Sur', T['primary_soft'], T['primary_dark'])[0],
             chip(202, 514, 'Caggay', T['primary_soft'], T['primary_dark'])[0])),
         G('Quick actions',
           G('Action / Fare check', card(16, 576, 104, 92), C(68, 606, 16, T['primary_soft']), X(68, 611, 'P', 14, 800, T['primary'], 'middle'),
             X(68, 646, 'Fare check', 12, 600, T['ink'], 'middle')),
           G('Action / Assist', card(128, 576, 104, 92), C(180, 606, 16, T['info_soft']), ic_chat(180, 606, T['info']),
             X(180, 646, 'Ask Assist', 12, 600, T['ink'], 'middle')),
           G('Action / Emergency', card(240, 576, 104, 92), C(292, 606, 16, T['danger_soft']), ic_shield(292, 606, T['danger']),
             X(292, 646, 'Emergency', 12, 600, T['ink'], 'middle'))),
         bottom_nav('home'), home_indicator()]
    add('Commuter app', 'C2 Home', phone('C2 Home', *k))


# ---------- C3 Fare and booking options
def c3():
    k = [status_bar(), app_bar('Confirm your ride'),
         map_block(0, 85, PHONE_W, 190),
         G('Trip card', card(16, 262, 328, 104),
           ic_dot(36, 290, T['primary']), X(54, 286, 'Pickup', 11, 500, T['muted']), X(54, 302, 'Ugac Sur Elementary School', 14, 600),
           L(36, 300, 36, 334, T['line'], 2, '3 4'),
           ic_pin(36, 346, T['accent'], 0.8), X(54, 336, 'Drop-off', 11, 500, T['muted']), X(54, 352, 'Centro 10 (Mall area)', 14, 600),
           X(328, 302, '3.4 km', 13, 600, T['muted'], 'end')),
         X(16, 394, 'Ride type', 14, 700),
         G('Option / Regular (selected)', R(16, 404, 328, 58, T['primary_soft'], 12, T['primary'], 1.6),
           C(38, 433, 8, T['white'], T['primary'], 2), C(38, 433, 4, T['primary']),
           X(56, 428, 'Regular (shared)', 14, 700), X(56, 446, 'Per passenger, from the fare matrix', 12, 400, T['muted']),
           X(328, 438, 'P 33', 16, 800, T['primary_dark'], 'end')),
         G('Option / Full capacity', R(16, 470, 328, 58, T['white'], 12, T['line'], 1.2),
           C(38, 499, 8, T['white'], T['muted'], 1.6),
           X(56, 494, 'Full capacity (5 seats)', 14, 700), X(56, 512, '5 x P 33, no other passengers', 12, 400, T['muted']),
           X(328, 504, 'P 165', 16, 800, T['ink'], 'end')),
         G('Option / Special trip', R(16, 536, 328, 58, T['white'], 12, T['line'], 1.2),
           C(38, 565, 8, T['white'], T['muted'], 1.6),
           X(56, 560, 'Special trip', 14, 700), X(56, 578, 'Negotiate within the allowed range', 12, 400, T['muted']),
           X(328, 570, 'P 100-165', 15, 800, T['ink'], 'end')),
         G('Fare note', R(16, 604, 328, 40, T['info_soft'], 10),
           X(30, 629, 'Bounded fare: drivers cannot charge above the cap.', 12, 500, T['info'])),
         X(16, 664, SAMPLE + ': amounts are placeholders.', 11, 500, T['muted']),
         button(16, 686, 328, 'Request tricycle', id_='Button / Request tricycle'),
         home_indicator()]
    add('Commuter app', 'C3 Fare and ride type', phone('C3 Fare and ride type', *k))


# ---------- C4 Fare negotiation (special trip)
def c4():
    k = [status_bar(), app_bar('Special trip offer'),
         X(20, 118, 'Agree on a fare before pickup', 18, 700),
         wrap(20, 142, 'Your offer must stay between the minimum and maximum set by the City Fare Matrix.', 320, 13, 400, T['muted'])[0],
         G('Range card', card(16, 186, 328, 170),
           X(32, 214, 'Allowed range', 12, 600, T['muted']),
           X(PHONE_W / 2, 262, 'P 120', 40, 800, T['ink'], 'middle', id_='Offer amount'),
           R(40, 288, 280, 8, T['line'], 4, id_='Slider / track'), R(40, 288, 112, 8, T['primary'], 4, id_='Slider / fill'),
           C(152, 292, 12, T['white'], T['primary'], 3, id_='Slider / thumb'),
           X(40, 322, 'P 100 min', 12, 600, T['muted']), X(320, 322, 'P 165 max', 12, 600, T['muted'], 'end'),
           X(PHONE_W / 2, 344, SAMPLE, 11, 500, T['muted'], 'middle')),
         X(20, 388, 'Driver responses', 14, 700),
         G('Response / Driver 1', card(16, 400, 328, 72), C(46, 436, 16, T['accent_soft']), ic_trike(46, 436, T['accent']),
           X(72, 430, 'Mang Rodel  -  Body No. 1043', 13, 700), X(72, 448, 'Counter-offer: P 140', 12, 500, T['muted']),
           G('Mini button / Accept', R(272, 422, 60, 30, T['primary'], 8), X(302, 442, 'Accept', 12, 700, T['white'], 'middle'))),
         G('Response / Driver 2', card(16, 480, 328, 72), C(46, 516, 16, T['accent_soft']), ic_trike(46, 516, T['accent']),
           X(72, 510, 'Kuya Jun  -  Body No. 0877', 13, 700), X(72, 528, 'Accepted your P 120', 12, 600, T['primary']),
           G('Mini button / Book', R(272, 502, 60, 30, T['primary'], 8), X(302, 522, 'Book', 12, 700, T['white'], 'middle'))),
         button(16, 686, 156, 'Cancel', 'ghost', id_='Button / Cancel'),
         button(188, 686, 156, 'Send offer', id_='Button / Send offer'),
         home_indicator()]
    add('Commuter app', 'C4 Fare negotiation', phone('C4 Fare negotiation', *k))


# ---------- C5 Ride in progress
def c5():
    k = [map_block(0, 0, PHONE_W, 440), status_bar(),
         G('Back button', C(36, 64, 18, T['white']), ic_back(32, 64)),
         G('Driver sheet', R(0, 400, PHONE_W, 380, T['white'], 24, id_='Sheet'),
           R(PHONE_W / 2 - 20, 410, 40, 4, T['line'], 2),
           chip(20, 428, 'Driver on the way  -  4 min', T['primary_soft'], T['primary_dark'])[0],
           C(48, 494, 24, T['accent_soft']), ic_trike(48, 494, T['accent']),
           X(84, 488, 'Rodel Dela Cruz', 16, 700), X(84, 508, 'Body No. 1043  -  TRU registered', 12, 500, T['muted']),
           L(20, 536, 340, 536, T['line']),
           row_kv(20, 562, 320, 'Ride type', 'Regular (shared)'),
           row_kv(20, 588, 320, 'Agreed fare', 'P 33', bold=True, vcolor=T['primary_dark']),
           row_kv(20, 614, 320, 'Trip code', 'BH-24-0917'),
           button(20, 640, 152, 'Message', 'soft', id_='Button / Message'),
           button(188, 640, 152, 'Emergency', 'danger', id_='Button / Emergency'),
           X(PHONE_W / 2, 722, 'Share trip code with family for safety', 12, 500, T['muted'], 'middle')),
         home_indicator()]
    add('Commuter app', 'C5 Ride in progress', phone('C5 Ride in progress', *k))


# ---------- C6 Assist chatbot
def c6():
    def bubble(x, y, w, lines, me=False):
        h = 16 + 19 * len(lines)
        bg, fg = (T['primary'], T['white']) if me else (T['white'], T['ink'])
        kids = [R(x, y, w, h, bg, 14, None if me else T['line'], 1)]
        for i, ln in enumerate(lines):
            kids.append(X(x + 14, y + 24 + i * 19, ln, 13, 400, fg))
        return G('Bubble / %s' % ('User' if me else 'Assist'), *kids), h

    k = [status_bar(), app_bar('byaHERO Assist', right=chip(250, 46, 'Works offline', T['primary_soft'], T['primary_dark'])[0])]
    y = 104
    for lines, me, w in [(['How much from Ugac Sur to Centro 10?'], True, 260),
                         (['Regular fare is P 33 per passenger', '(3.4 km, City Fare Matrix).', 'Full capacity: P 165.'], False, 250),
                         (['What if the driver asks for more?'], True, 236),
                         (['Fares above the cap are not allowed.', 'You can report the Body No. to the', 'Tricycle Regulation Unit (TRU).'], False, 270),
                         (['Emergency hotlines'], True, 150)]:
        b, h = bubble(PHONE_W - 16 - w if me else 16, y, w, lines, me)
        k.append(b)
        y += h + 12
    k.append(G('Hotline card', card(16, y, 270, 124),
               X(32, y + 26, 'Emergency contacts', 13, 700),
               row_kv(32, y + 52, 238, 'PNP Tuguegarao', '[ number ]'),
               row_kv(32, y + 76, 238, 'BFP Fire Station', '[ number ]'),
               row_kv(32, y + 100, 238, 'TRU Hotline', '[ number ]')))
    k += [G('Composer', R(0, PHONE_H - 84, PHONE_W, 84, T['white']), L(0, PHONE_H - 84, PHONE_W, PHONE_H - 84, T['line']),
            R(16, PHONE_H - 70, 276, 44, T['bg'], 22, T['line'], 1), X(34, PHONE_H - 43, 'Ask about fares or safety...', 13, 400, T['muted']),
            C(320, PHONE_H - 48, 22, T['primary']), P('M%g %g l10 6 l-10 6 z' % (316, PHONE_H - 54), fill=T['white'])),
          home_indicator()]
    add('Commuter app', 'C6 Assist chatbot', phone('C6 Assist chatbot', *k))


# ---------- C7 Trip history
def c7():
    k = [status_bar(), app_bar('My trips', back=False)]
    trips = [('Today, 6:42 PM', 'Ugac Sur  >  Centro 10', 'P 33', 'Regular'),
             ('Yesterday, 7:15 AM', 'Carig Sur  >  Caggay', 'P 165', 'Full capacity'),
             ('Dec 18, 5:30 PM', 'Centro 10  >  Ugac Sur', 'P 120', 'Special trip'),
             ('Dec 16, 8:05 AM', 'Ugac Sur  >  Centro 2', 'P 33', 'Regular (store booking)')]
    y = 100
    for i, (d, r, f, t) in enumerate(trips):
        k.append(G('Trip item %d' % (i + 1), card(16, y, 328, 86),
                   X(32, y + 26, d, 12, 500, T['muted']), X(32, y + 48, r, 15, 700),
                   X(32, y + 70, t, 12, 500, T['primary'] if 'store' not in t else T['info']),
                   X(328, y + 48, f, 16, 800, T['ink'], 'end')))
        y += 98
    k += [X(PHONE_W / 2, y + 16, SAMPLE, 11, 500, T['muted'], 'middle'), bottom_nav('trips'), home_indicator()]
    add('Commuter app', 'C7 Trip history', phone('C7 Trip history', *k))


# ---------- S1 Store terminal: book for walk-in
def s1():
    k = [R(0, 0, PHONE_W, 150, T['info'], id_='Header bg'), status_bar(dark=True),
         G('Header', ic_store(36, 70, T['white']), X(58, 74, 'Aling Nena Store', 18, 700, T['white']),
           X(20, 106, 'Partner booking terminal  -  Brgy. Ugac Sur', 12, 500, '#DCE7FD'),
           chip(20, 116, 'Online', '#DCFCE7', '#166534')[0]),
         R(0, 140, PHONE_W, 640, T['bg'], 20),
         X(20, 178, 'Book for a walk-in commuter', 17, 700),
         field(20, 198, 320, 'Commuter name (optional)', 'Lola Remy'),
         field(20, 272, 320, 'Destination', 'Centro 10 (Mall area)', lead=ic_pin),
         G('Passengers', X(20, 346, 'Passengers', 12, 600, T['muted']),
           R(20, 354, 156, 48, T['white'], 10, T['line'], 1.2),
           X(44, 384, '-', 20, 700, T['primary'], 'middle'), X(98, 384, '2', 16, 700, T['ink'], 'middle'), X(152, 384, '+', 20, 700, T['primary'], 'middle')),
         G('Computed fare', X(192, 346, 'Fare (2 x P 33)', 12, 600, T['muted']),
           R(192, 354, 148, 48, T['primary_soft'], 10), X(266, 384, 'P 66', 18, 800, T['primary_dark'], 'middle')),
         X(20, 434, 'Drivers on this store\'s roster', 14, 700)]
    y = 446
    for i, (n, b, st, col) in enumerate([('Rodel Dela Cruz', '1043', 'Available  -  keypad phone', T['primary']),
                                          ('Jun Bautista', '0877', 'Available  -  smartphone', T['primary']),
                                          ('Ben Soriano', '1210', 'On a trip', T['muted'])]):
        sel = i == 0
        k.append(G('Roster / %s' % n, R(20, y, 320, 56, T['primary_soft'] if sel else T['white'], 12, T['primary'] if sel else T['line'], 1.4 if sel else 1),
                   C(44, y + 28, 8, T['white'], T['primary'] if sel else T['muted'], 2), C(44, y + 28, 4, T['primary']) if sel else '',
                   X(62, y + 24, '%s  -  #%s' % (n, b), 13, 700), X(62, y + 42, st, 12, 500, col)))
        y += 64
    k += [button(20, 690, 320, 'Send booking by SMS', id_='Button / Send booking by SMS'), home_indicator()]
    add('Store terminal', 'S1 Book for walk-in', phone('S1 Book for walk-in', *k))


# ---------- S2 Store trip log (offline queue)
def s2():
    ch, _ = chip(20, 98, 'Offline: 2 trips waiting to sync', T['accent_soft'], '#9A6200', icon=ic_wifi_off)
    k = [status_bar(), app_bar('Store trip log', back=False), ch]
    rows = [('6:50 PM', 'Lola Remy (2 pax)', 'Centro 10', 'Rodel #1043', 'Queued', T['accent'], T['accent_soft']),
            ('6:31 PM', 'Walk-in (1 pax)', 'Carig Sur', 'Jun #0877', 'Queued', T['accent'], T['accent_soft']),
            ('5:12 PM', 'Mario S. (1 pax)', 'Caggay', 'Rodel #1043', 'Completed', T['primary'], T['primary_soft']),
            ('4:40 PM', 'Walk-in (3 pax)', 'Centro 2', 'Ben #1210', 'Completed', T['primary'], T['primary_soft'])]
    y = 138
    for i, (t, who, dest, drv, st, fg, bg) in enumerate(rows):
        c, _ = chip(0, 0, st, bg, fg)
        k.append(G('Log item %d' % (i + 1), card(16, y, 328, 92), X(32, y + 26, t, 12, 500, T['muted']),
                   X(32, y + 48, '%s  >  %s' % (who, dest), 14, 700), X(32, y + 70, 'Driver: ' + drv, 12, 500, T['muted']),
                   '<g transform="translate(%g %g)">%s</g>' % (248, y + 14, c)))
        y += 102
    k += [G('Summary', card(16, y + 4, 328, 64, fill=T['primary_soft'], stroke=False),
            X(32, y + 32, 'Bookings today', 12, 600, T['primary_dark']), X(32, y + 54, '14 trips', 16, 800, T['primary_dark']),
            X(328, y + 54, SAMPLE, 11, 500, T['primary_dark'], 'end')),
          home_indicator()]
    add('Store terminal', 'S2 Store trip log', phone('S2 Store trip log', *k))


# ---------- D1 Driver keypad SMS
def d1():
    W, H = 260, 520
    k = [R(0, 0, W, H, '#1F2937', 36, id_='Keypad phone / body'),
         R(28, 40, W - 56, 210, '#C7D7C0', 6, id_='Keypad phone / screen'),
         X(40, 62, 'Message  1/1', 11, 700, '#1F2937'),
         L(40, 70, W - 40, 70, '#1F2937', 1)]
    sms = ['BYAHERO BOOKING', 'Pickup: Aling Nena Store,', 'Ugac Sur. 2 pax', 'To: Centro 10', 'Fare: P66 (2 x P33)',
           'Code: BH-24-0921', 'Reply 1 ACCEPT', 'Reply 2 DECLINE']
    for i, s in enumerate(sms):
        k.append(X(40, 90 + i * 19, s, 12, 700 if i == 0 else 500, '#1F2937'))
    keys = [['1', '2', '3'], ['4', '5', '6'], ['7', '8', '9'], ['*', '0', '#']]
    k.append(G('Keypad / nav', R(W / 2 - 32, 268, 64, 40, '#374151', 14), R(40, 272, 48, 32, '#374151', 10), R(W - 88, 272, 48, 32, '#374151', 10)))
    for r, row in enumerate(keys):
        for c, key in enumerate(row):
            x, y = 44 + c * 62, 326 + r * 46
            k.append(G('Key %s' % key, R(x, y, 50, 36, '#374151', 10), X(x + 25, y + 24, key, 15, 700, '#F3F4F6', 'middle')))
    add('Driver (keypad phone)', 'D1 Driver booking SMS', '<g id="D1 Driver booking SMS">%s</g>' % ''.join(k), W, H)


# ---------- A1 TRU admin dashboard (desktop)
def a1():
    W, H = 1280, 800
    nav = ['Dashboard', 'Trips', 'Drivers', 'Partner stores', 'Fare matrix', 'Reports', 'Complaints']
    k = [R(0, 0, W, H, T['bg'], id_='Background'),
         G('Sidebar', R(0, 0, 240, H, T['ink']),
           G('Logo', logo(18, 22, 46), X(68, 51, 'byaHERO  TRU', 17, 800, T['white'])),
           *[G('Nav / %s' % n, R(16, 96 + i * 44, 208, 36, T['primary'] if i == 0 else 'none', 8),
               X(32, 119 + i * 44, n, 14, 600 if i == 0 else 500, T['white'] if i == 0 else '#94A3B8')) for i, n in enumerate(nav)]),
         G('Top bar', R(240, 0, W - 240, 72, T['white']), L(240, 72, W, 72, T['line']),
           X(272, 44, 'Dashboard', 22, 700), X(W - 32, 44, 'Tricycle Regulation Unit  -  Admin', 13, 500, T['muted'], 'end')),
         X(272, 104, SAMPLE + ' for layout only.', 12, 500, T['muted'])]
    kpis = [('Trips today', '128', T['primary']), ('Active drivers', '46', T['info']),
            ('Partner stores', '12', T['accent']), ('Fare complaints', '3', T['danger'])]
    for i, (lab, val, col) in enumerate(kpis):
        x = 272 + i * 244
        k.append(G('KPI / %s' % lab, card(x, 120, 228, 104), R(x, 120, 6, 104, col, 3),
                   X(x + 24, 156, lab, 13, 600, T['muted']), X(x + 24, 200, val, 32, 800)))
    # trips table
    k.append(card(272, 244, 620, 520, 'Recent trips / card'))
    k.append(X(296, 280, 'Recent trips', 16, 700))
    cols = [('Code', 296), ('Route', 410), ('Driver', 590), ('Fare', 730), ('Source', 800)]
    k.append(G('Table header', R(288, 296, 588, 36, T['bg'], 6), *[X(x, 319, c, 12, 700, T['muted']) for c, x in cols]))
    data = [('BH-0921', 'Ugac Sur > Centro 10', '#1043 Rodel', 'P 66', 'Store'),
            ('BH-0920', 'Carig Sur > Caggay', '#0877 Jun', 'P 165', 'App'),
            ('BH-0919', 'Centro 10 > Ugac Sur', '#1043 Rodel', 'P 120', 'App'),
            ('BH-0918', 'Pengue-Ruyu > Centro 2', '#1210 Ben', 'P 33', 'Store'),
            ('BH-0917', 'Ugac Sur > Centro 10', '#1043 Rodel', 'P 33', 'App'),
            ('BH-0916', 'Annafunan > Carig Norte', '#0532 Lito', 'P 33', 'App'),
            ('BH-0915', 'Caggay > Centro 5', '#0877 Jun', 'P 66', 'Store'),
            ('BH-0914', 'Centro 1 > Ugac Norte', '#0711 Rey', 'P 33', 'App'),
            ('BH-0913', 'Carig Sur > Centro 10', '#1210 Ben', 'P 33', 'Store'),
            ('BH-0912', 'Ugac Sur > Linao', '#0532 Lito', 'P 120', 'App')]
    for r, row in enumerate(data):
        y = 360 + r * 40
        cells = [X(cols[i][1], y, v, 13, 500) for i, v in enumerate(row[:4])]
        src = row[4]
        cells.append(chip(cols[4][1], y - 17, src, T['info_soft'] if src == 'Store' else T['primary_soft'],
                          T['info'] if src == 'Store' else T['primary_dark'])[0])
        k.append(G('Table row %d' % (r + 1), *cells, L(288, y + 14, 876, y + 14, T['line'])))
    # fare matrix card
    k.append(G('Fare matrix card', card(912, 244, 336, 300),
               X(936, 280, 'Fare matrix', 16, 700), X(1224, 280, 'Edit', 13, 700, T['primary'], 'end'),
               *[G('Fare row / %s' % a, X(936, 316 + i * 34, a, 13, 500), X(1224, 316 + i * 34, b, 13, 700, T['ink'], 'end'),
                   L(936, 326 + i * 34, 1224, 326 + i * 34, T['line']))
                 for i, (a, b) in enumerate([('Within barangay', 'P [ ]'), ('Up to 4 km', 'P 33'), ('Each added km', 'P [ ]'),
                                             ('Full capacity', '5 x fare'), ('Special trip cap', 'P [ ]'), ('Night differential', '[ ]')])],
               X(936, 528, 'Values to be supplied by TRU.', 11, 500, T['muted'])))
    k.append(G('Store coverage card', card(912, 560, 336, 204),
               X(936, 594, 'Partner store coverage', 16, 700),
               map_block(928, 606, 304, 142, route=False, id_='Coverage map'),
               *[ic_pin(x, y, T['info']) for x, y in [(980, 660), (1040, 700), (1110, 650), (1160, 720), (1010, 735)]]))
    add('TRU admin (web)', 'A1 TRU admin dashboard', '<g id="A1 TRU admin dashboard">%s</g>' % ''.join(k), W, H)


# ---------- Style guide
def style_guide():
    W, H = 760, 520
    k = [R(0, 0, W, H, T['white'], 20, T['line'], 1, id_='Background'),
         X(32, 52, 'byaHERO style guide', 24, 800), X(32, 76, 'Colours, type and components used on every screen.', 13, 500, T['muted']),
         logo(W - 96, 16, 72)]
    sw = [('Primary', 'primary'), ('Primary dark', 'primary_dark'), ('Accent', 'accent'), ('Ink', 'ink'),
          ('Muted', 'muted'), ('Info', 'info'), ('Danger', 'danger'), ('Background', 'bg')]
    for i, (n, key) in enumerate(sw):
        x = 32 + i * 88
        k.append(G('Swatch / %s' % n, R(x, 100, 76, 60, T[key], 10, T['line'], 1), X(x, 178, n, 11, 700), X(x, 194, T[key], 11, 500, T['muted'])))
    k += [G('Type scale', X(32, 240, 'Heading 22 / Bold', 22, 700), X(32, 270, 'Title 16 / Bold', 16, 700),
            X(32, 294, 'Body 14 / Regular', 14, 400), X(32, 316, 'Caption 12 / Medium', 12, 500, T['muted']),
            X(32, 338, 'Font: ' + T['font'], 12, 500, T['muted'])),
          button(300, 220, 200, 'Primary'), button(520, 220, 200, 'Secondary', 'ghost'),
          button(300, 280, 200, 'Emergency', 'danger'), button(520, 280, 200, 'Soft', 'soft'),
          G('Chips', chip(300, 350, 'Offline', T['accent_soft'], '#9A6200', icon=ic_wifi_off)[0],
            chip(400, 350, 'Online', '#DCFCE7', '#166534')[0], chip(480, 350, 'Store', T['info_soft'], T['info'])[0],
            chip(550, 350, 'App', T['primary_soft'], T['primary_dark'])[0]),
          field(32, 380, 240, 'Input label', 'Placeholder', placeholder=True),
          G('Icons', ic_pin(320, 440, T['primary']), ic_trike(370, 434, T['accent']), ic_store(420, 434, T['info']),
            ic_chat(470, 434, T['info']), ic_shield(520, 436, T['danger']), ic_sms(570, 434, T['ink']), ic_wifi_off(620, 434, T['muted']))]
    add('Style guide', 'Style guide', '<g id="Style guide">%s</g>' % ''.join(k), W, H)


for f in (c1, c2, c3, c4, c5, c6, c7, s1, s2, d1, a1, style_guide):
    f()


# ================================================================== write files
def svg_doc(w, h, body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="%d" height="%d" viewBox="0 0 %d %d">%s</svg>' % (w, h, w, h, body))


for role, name, markup, w, h in screens:
    fn = name.replace(' ', '_').replace('/', '-') + '.svg'
    open(os.path.join(OUT, fn), 'w', encoding='utf8').write(svg_doc(w, h, markup))

# full board: one row per role, with a flow caption
rows_order = ['Commuter app', 'Store terminal', 'Driver (keypad phone)', 'TRU admin (web)', 'Style guide']
flows = {'Commuter app': 'Sign in > Home > Fare and ride type > (Special trip: negotiate) > Ride in progress > Assist / Trip history',
         'Store terminal': 'Storekeeper books for a commuter without a smartphone > SMS goes to a roster driver > trip saved offline, syncs later',
         'Driver (keypad phone)': 'Driver receives the booking by SMS and replies 1 to accept or 2 to decline',
         'TRU admin (web)': 'TRU monitors trips, drivers, partner stores, the fare matrix and complaints',
         'Style guide': 'Shared colours, type and components'}
pad, gap, x0 = 80, 48, 80
board, y = [], 140
board_w = 0
row_two = []
for role in rows_order:
    items = [s for s in screens if s[0] == role]
    if role in ('Driver (keypad phone)', 'TRU admin (web)'):
        row_two.append((role, items))
        continue
    if role == 'Style guide':
        row_two.append((role, items))
        continue
    board.append(G('Label / %s' % role, X(x0, y, role, 28, 800), X(x0, y + 30, flows[role], 15, 500, T['muted'])))
    x = x0
    hmax = 0
    for _, name, markup, w, h in items:
        board.append(G('Caption / %s' % name, X(x, y + 76, name, 14, 700, T['muted'])))
        board.append('<g transform="translate(%g %g)">%s</g>' % (x, y + 92, markup))
        x += w + gap
        hmax = max(hmax, h)
    board_w = max(board_w, x)
    y += 92 + hmax + 110
# last row: driver, admin, style guide side by side
x = x0
for role, items in row_two:
    for _, name, markup, w, h in items:
        board.append(G('Label / %s' % role, X(x, y, role, 28, 800)))
        wrapped, _ = wrap(x, y + 30, flows[role], max(w, 260), 15, 500, T['muted'])
        board.append(G('Flow / %s' % role, wrapped))
        board.append(G('Caption / %s' % name, X(x, y + 96, name, 14, 700, T['muted'])))
        board.append('<g transform="translate(%g %g)">%s</g>' % (x, y + 112, markup))
        x += w + gap * 2
board_w = max(board_w, x) + pad
board_h = y + 112 + 800 + pad
header = G('Board header', X(x0, 72, 'byaHERO  -  UI screens (proposal draft)', 36, 800),
           X(x0, 104, 'Offline-first, store-based tricycle booking for Tuguegarao City. All names, fares and counts are sample data.', 16, 500, T['muted']))
open(os.path.join(OUT, '00_BiyaHero_full_board.svg'), 'w', encoding='utf8').write(
    svg_doc(board_w, board_h, R(0, 0, board_w, board_h, '#F1F5F9', id_='Board background') + header + ''.join(board)))

print('wrote %d screens + board to %s' % (len(screens), OUT))
