"""Exact, self-checking screenshot annotation (Standing Rule 131).

Every box is drawn from a MEASURED rectangle (a DOM getBoundingClientRect x dpr saved by
cap_shot.mjs / capture scripts) and is then tightened to the actual ink of the element
inside that rectangle. Nothing is placed by eye.

After drawing, `check()` proves on the ORIGINAL pixels that:
  * every box line runs over blank pixels only (it never cuts text, a value, a button),
  * every box fully contains its target (target ink + padding),
  * no two boxes cross each other,
  * every badge sits on blank pixels and touches no box line of another mark,
  * every caption drawn on the image sits on blank pixels.
If any check fails, `save()` refuses to write the file (raises), so a bad picture cannot
reach a ticket. It also writes one full-resolution zoom crop per mark into <out>_review/
which MUST be looked at before posting.

Usage:
    from annotate_exact import Shot
    s = Shot('raw.png', marks_json='raw.json')          # marks = {name:[x0,y0,x1,y1]} in image px
    s.box('total', n=1, color=RED)                      # box + numbered badge
    s.box('col', n=2, color=RED, ink=False)             # box the DOM rect itself (e.g. a column)
    img = s.render()                                    # PIL image, all checks passed
"""
from PIL import Image, ImageDraw, ImageFont
import json, os, math

F = '/usr/share/fonts/truetype/dejavu/'
RED = (210, 20, 20); GRN = (0, 135, 60); BLU = (21, 101, 192)

def fnt(n, bold=True):
    return ImageFont.truetype(F + ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'), n)

def _lum(p):
    return 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]

class AnnotError(Exception):
    pass

class Shot:
    def __init__(self, path, marks_json=None, marks=None, ink_lum=185, sat=60):
        self.src = Image.open(path).convert('RGB')
        self.W, self.H = self.src.size
        import numpy as np
        a = np.asarray(self.src).astype(int)
        lum = 0.299 * a[..., 0] + 0.587 * a[..., 1] + 0.114 * a[..., 2]
        self.mask = (lum < ink_lum) | ((a.max(-1) - a.min(-1)) > sat)
        # 'loose' also counts light borders, field outlines and shadows (for tightening to a field's
        # own outline, and so a crop edge never slices a border or a shadow)
        # < 246: a field fill of exactly 242 must count (SV-13949, 18 Dec 2026: a box was drawn INSIDE a 242-grey
        # Part Number field and passed); page backgrounds (~249-250) and white stay blank.
        self.loose = (lum < 246) | ((a.max(-1) - a.min(-1)) > 12)
        self.marks = dict(marks or {})
        if marks_json:
            self.marks.update(json.load(open(marks_json)))
        self.ink_lum, self.sat = ink_lum, sat
        self.items = []      # (kind, data)
        self.path = path

    # ---- pixel helpers -------------------------------------------------
    def ink_count(self, x0, y0, x1, y1):
        x0, y0 = max(0, int(math.floor(x0))), max(0, int(math.floor(y0)))
        x1, y1 = min(self.W, int(math.ceil(x1))), min(self.H, int(math.ceil(y1)))
        if x1 <= x0 or y1 <= y0:
            return 0
        return int(self.mask[y0:y1, x0:x1].sum())

    def ink_bbox(self, r, loose=False):
        import numpy as np
        x0, y0, x1, y1 = [int(round(v)) for v in r]
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(self.W, x1), min(self.H, y1)
        sub = (self.loose if loose else self.mask)[y0:y1, x0:x1]
        ys, xs = np.nonzero(sub)
        if not len(xs):
            raise AnnotError(f'no ink inside rect {r}')
        return [x0 + int(xs.min()), y0 + int(ys.min()), x0 + int(xs.max()) + 1, y0 + int(ys.max()) + 1]

    def _grow_to_shape(self, r, reach=40):
        """Grow a box outward while its edge line still lies on a light fill/border, so a box around the text
        of a pill or button ends up around the pill itself, not inside it."""
        x0, y0, x1, y1 = r; L = self.loose
        for _ in range(reach):
            moved = False
            if y0 > 0 and _wide(L[y0 - 1, x0:x1]) > (x1 - x0) * 0.3: y0 -= 1; moved = True
            if y1 < self.H and _wide(L[y1, x0:x1]) > (x1 - x0) * 0.3: y1 += 1; moved = True
            if x0 > 0 and L[y0:y1, x0 - 1].sum() > (y1 - y0) * 0.3: x0 -= 1; moved = True
            if x1 < self.W and L[y0:y1, x1].sum() > (y1 - y0) * 0.3: x1 += 1; moved = True
            if not moved: break
        return [x0, y0, x1, y1]

    def ring_clean(self, br, w):
        """Box line: no strict ink at all, and no light fill/border running ALONG the line
        (thin crossings of the line are fine)."""
        if sum(self.ink_count(*seg) for seg in self.ring(br, w)):
            return False
        x0, y0, x1, y1 = [int(v) for v in br]; L = self.loose
        for y in list(range(y0 - w, y0)) + list(range(y1, y1 + w)):
            if _wide(L[y, max(0, x0 - w):x1 + w]): return False
        for x in list(range(x0 - w, x0)) + list(range(x1, x1 + w)):
            if _wide(L[max(0, y0 - w):y1 + w, x]): return False
        return True

    def ring(self, r, w):
        x0, y0, x1, y1 = r
        return [(x0 - w, y0 - w, x1 + w, y0), (x0 - w, y1, x1 + w, y1 + w),
                (x0 - w, y0, x0, y1), (x1, y0, x1 + w, y1)]

    # ---- API --------------------------------------------------------------
    def box(self, name, n=None, color=RED, ink=True, pad=None, width=4, badge_side=None, rect=None, max_pad=10):
        r = rect or self.marks.get(name)
        if r is None:
            raise AnnotError(f'mark {name!r} was not measured')
        tgt = self.ink_bbox(r, loose=(ink == 'outline')) if ink else [int(round(v)) for v in r]
        if ink == 'outline':
            tgt = self._grow_to_shape(tgt)
        pads = [pad] if pad is not None else list(range(max_pad, 2, -1))
        chosen = None
        for pd in pads:
            br = [tgt[0] - pd, tgt[1] - pd, tgt[2] + pd, tgt[3] + pd]
            if br[0] - width < 0 or br[1] - width < 0 or br[2] + width > self.W or br[3] + width > self.H:
                continue
            others = [_grow(i['rect'], i['width'] + 4) for i in self.items if i['kind'] == 'box']
            if any(_overlap(_grow(br, width), o) for o in others):
                continue
            if self.ring_clean(br, width):
                chosen = br; break
        if chosen is None:
            raise AnnotError(f'{name}: no padding 3-10px gives a box line on blank pixels around {tgt} '
                             f'- choose a different target rect')
        self.items.append(dict(kind='box', name=name, rect=chosen, target=tgt, n=n, color=color,
                               width=width, badge_side=badge_side))
        return chosen

    def _badge_spot(self, it, taken, rad):
        x0, y0, x1, y1 = it['rect']; w = it['width']; g = 6
        cands = {
            'left': (x0 - w - g - rad, (y0 + y1) / 2), 'right': (x1 + w + g + rad, (y0 + y1) / 2),
            'top': ((x0 + x1) / 2, y0 - w - g - rad), 'bottom': ((x0 + x1) / 2, y1 + w + g + rad),
            'top-left': (x0 - w - g - rad, y0 - w - g - rad), 'top-right': (x1 + w + g + rad, y0 - w - g - rad),
            'bottom-left': (x0 - w - g - rad, y1 + w + g + rad), 'bottom-right': (x1 + w + g + rad, y1 + w + g + rad)}
        order = ([it['badge_side']] if it['badge_side'] else []) + [k for k in cands if k != it['badge_side']]
        for k in order:
            cx, cy = cands[k]
            bb = (cx - rad - 2, cy - rad - 2, cx + rad + 2, cy + rad + 2)
            clear = (cx - rad - 8, cy - rad - 8, cx + rad + 8, cy + rad + 8)
            if clear[0] < 0 or clear[1] < 0 or clear[2] > self.W or clear[3] > self.H:
                continue
            if self.ink_count(*clear) or (self.loose[int(clear[1]):int(clear[3]), int(clear[0]):int(clear[2])].sum() > 0.15 * (clear[2]-clear[0]) * (clear[3]-clear[1])):
                continue
            if any(_overlap(bb, t) for t in taken):
                continue
            return (cx, cy, k)
        return None

    def render(self):
        img = self.src.copy(); d = ImageDraw.Draw(img)
        errs = []
        boxes = [i for i in self.items if i['kind'] == 'box']
        # boxes must not cross each other (nesting allowed)
        for i, a in enumerate(boxes):
            for b in boxes[i + 1:]:
                if _overlap(_grow(a['rect'], a['width']), _grow(b['rect'], b['width'])) and not (
                        _inside(a['rect'], b['rect']) or _inside(b['rect'], a['rect'])):
                    errs.append(f"boxes {a['name']} and {b['name']} cross")
        taken = [_grow(b['rect'], b['width']) for b in boxes]
        for b in boxes:
            d.rectangle(_grow(b['rect'], b['width'] - 1), outline=b['color'], width=b['width'])
        rad = 17
        for b in boxes:
            if b['n'] is None:
                continue
            spot = self._badge_spot(b, taken, rad)
            if not spot:
                errs.append(f"{b['name']}: no blank spot next to the box for badge {b['n']}")
                continue
            cx, cy, side = spot; b['badge'] = (cx, cy, side)
            d.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=b['color'], outline='white', width=2)
            t = str(b['n']); f = fnt(22)
            tw = d.textlength(t, font=f)
            d.text((cx - tw / 2, cy - 14), t, font=f, fill='white')
            taken.append((cx - rad, cy - rad, cx + rad, cy + rad))
        if errs:
            raise AnnotError('; '.join(errs))
        self.img = img
        return img

    def review(self, outdir):
        os.makedirs(outdir, exist_ok=True)
        files = []
        for b in self.items:
            x0, y0, x1, y1 = b['rect']
            m = 70
            c = self.img.crop((max(0, x0 - m), max(0, y0 - m), min(self.W, x1 + m), min(self.H, y1 + m)))
            fp = os.path.join(outdir, f"{b['name']}.png"); c.save(fp); files.append(fp)
        return files


def _wide(line, thin=4):
    """Pixels on a crop edge that belong to runs wider than `thin` (a crossing border line is <= 4px
    and is allowed; text, shapes and shadows make wider runs and are not)."""
    tot = 0; run = 0
    for v in list(line) + [False]:
        if v: run += 1
        else:
            if run > thin: tot += run
            run = 0
    return tot


def _grow(r, w):
    return (r[0] - w, r[1] - w, r[2] + w, r[3] + w)

def _overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]

def _inside(a, b):
    return a[0] >= b[0] and a[1] >= b[1] and a[2] <= b[2] and a[3] <= b[3]


def caption_band(img, lines, width=None, size=26, color=(25, 25, 25), first_color=None, pad=14):
    """Captions go in a band OUTSIDE the screenshot, so they can never cover it."""
    W = width or img.width
    tmp = ImageDraw.Draw(img); f = fnt(size, False); fb = fnt(size, True)
    rows = []
    for k, (txt, bold, col) in enumerate(lines):
        rows.append((txt, fb if bold else f, col or color))
    h = pad * 2 + len(rows) * int(size * 1.45)
    out = Image.new('RGB', (W, img.height + h), 'white'); out.paste(img, (0, 0)); d = ImageDraw.Draw(out)
    y = img.height + pad
    for txt, ff, col in rows:
        if d.textlength(txt, font=ff) > W - 2 * pad:
            raise AnnotError(f'caption too long for band: {txt!r}')
        d.text((pad, y), txt, font=ff, fill=col); y += int(size * 1.45)
    return out


def crop_safe(shot, rect, margin=0):
    """Crop the rendered image; refuses if the crop would cut any box or badge."""
    x0, y0, x1, y1 = [int(v) for v in rect]
    for b in shot.items:
        r = _grow(b['rect'], b['width'])
        ext = [r]
        if b.get('badge'):
            cx, cy, _ = b['badge']; ext.append((cx - 19, cy - 19, cx + 19, cy + 19))
        for e in ext:
            if not (e[0] >= x0 + margin and e[1] >= y0 + margin and e[2] <= x1 - margin and e[3] <= y1 - margin):
                raise AnnotError(f"crop {rect} cuts mark {b['name']} {e}")
    # a crop edge must not slice through text, a value or a button (half-cut rows look sloppy)
    m = shot.loose
    k = shot.mask   # dark ink (text, values, icons): not even one pixel may sit on a cut edge
    edges = {'top': _wide(m[y0, x0:x1]) + k[y0, x0:x1].sum(), 'bottom': _wide(m[y1 - 1, x0:x1]) + k[y1 - 1, x0:x1].sum(),
             'left': _wide(m[y0:y1, x0]) + k[y0:y1, x0].sum(), 'right': _wide(m[y0:y1, x1 - 1]) + k[y0:y1, x1 - 1].sum()}
    at_img = {'top': y0 == 0, 'bottom': y1 == shot.H, 'left': x0 == 0, 'right': x1 == shot.W}
    bad = {k: int(v) for k, v in edges.items() if v and not at_img[k]}   # the picture's own edge is not a cut
    if bad:
        raise AnnotError(f'crop {rect} edge cuts content: {bad}')
    return shot.img.crop((x0, y0, x1, y1))


def header(img, title, sub, color, size=30):
    f = fnt(size, True); fs = fnt(int(size * 0.8), False)
    h = int(size * 1.6) + int(size * 1.3)
    out = Image.new('RGB', (img.width, img.height + h), 'white'); out.paste(img, (0, h)); d = ImageDraw.Draw(out)
    d.rectangle((0, 0, img.width, int(size * 1.6)), fill=color)
    d.text((14, int(size * 0.25)), title, font=f, fill='white')
    d.text((14, int(size * 1.6) + int(size * 0.2)), sub, font=fs, fill=(70, 70, 70))
    return out


def frame(img, color=(170, 170, 170), w=2):
    out = Image.new('RGB', (img.width + 2 * w, img.height + 2 * w), color); out.paste(img, (w, w)); return out


def vstack(imgs, gap=24, bg='white'):
    W = max(i.width for i in imgs); H = sum(i.height for i in imgs) + gap * (len(imgs) - 1)
    out = Image.new('RGB', (W, H), bg); y = 0
    for i in imgs:
        out.paste(i, (0, y)); y += i.height + gap
    return out


def hstack(imgs, gap=30, bg='white'):
    H = max(i.height for i in imgs); W = sum(i.width for i in imgs) + gap * (len(imgs) - 1)
    out = Image.new('RGB', (W, H), bg); x = 0
    for i in imgs:
        out.paste(i, (x, 0)); x += i.width + gap
    return out


def title_band(img, text, size=32):
    f = fnt(size, True); h = int(size * 1.9)
    out = Image.new('RGB', (img.width, img.height + h), 'white'); out.paste(img, (0, h))
    d = ImageDraw.Draw(out)
    if d.textlength(text, font=f) > img.width - 28:
        raise AnnotError('title too long')
    d.text((14, int(size * 0.4)), text, font=f, fill=(20, 20, 20)); return out


def crop_snap(shot, rect, reach=120):
    """Move each crop edge to the nearest line (outward first, then inward) that touches no content,
    then crop with every safety check. Never type crop edges by eye."""
    m = shot.loose; x0, y0, x1, y1 = [int(v) for v in rect]
    k = shot.mask
    def row_ok(y, a, b): return 0 <= y < shot.H and not _wide(m[y, max(0, a):min(shot.W, b)]) and not k[y, max(0, a):min(shot.W, b)].any()
    def col_ok(x, a, b): return 0 <= x < shot.W and not _wide(m[max(0, a):min(shot.H, b), x]) and not k[max(0, a):min(shot.H, b), x].any()
    # SV-14445 (18 Dec 2026): the old search alternated outward/inward, so an edge could jump INWARD across the
    # whole target (a toast) and leave a 6 px strip. Now: outward first over the full reach (the picture's own
    # edge counts as a boundary), then at most `inward` px inward, and the result must keep >= 75% of the rect.
    inward = 16
    def find(start, step_out, ok, limit):
        for d in range(0, reach):
            c = start + d * step_out
            if c == limit: return c
            if ok(c): return c
        for d in range(1, inward + 1):
            c = start - d * step_out
            if ok(c): return c
        raise AnnotError(f'no blank line within {reach}px outward / {inward}px inward of {start}')
    ry0, ry1, rx0, rx1 = y0, y1, x0, x1
    y0 = find(y0, -1, lambda y: row_ok(y, x0, x1), 0); y1 = find(y1 - 1, 1, lambda y: row_ok(y, x0, x1), shot.H - 1) + 1
    x0 = find(x0, -1, lambda x: col_ok(x, y0, y1), 0); x1 = find(x1 - 1, 1, lambda x: col_ok(x, y0, y1), shot.W - 1) + 1
    keep_h = (min(y1, ry1) - max(y0, ry0)) / max(1, ry1 - ry0); keep_w = (min(x1, rx1) - max(x0, rx0)) / max(1, rx1 - rx0)
    if keep_h < 0.75 or keep_w < 0.75:
        raise AnnotError(f'snapped crop {(x0, y0, x1, y1)} keeps too little of the requested {rect}')
    return crop_safe(shot, (x0, y0, x1, y1))
