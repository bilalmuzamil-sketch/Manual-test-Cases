#!/usr/bin/env python3
"""Build ONE annotated evidence image for a Jira ticket from one or more screenshots.

Exists because this was re-written by hand for almost every ticket in Sep-Oct 2026 (learnings L0046-L0049).
Enforces the QA lead's image rules: every line wraps, nothing is cut off, no blurry upscaling.

  python3 build/testing-tools/make_evidence_image.py spec.json out.png
  python3 build/testing-tools/make_evidence_image.py --selftest

spec.json:
{ "title": "What is wrong, in one sentence",
  "panels": [ {"label": "1) Board View: ...", "src": "shot.png",
               "crop": [left, top, right, bottom],          # optional, source pixels
               "boxes": [[x0, y0, x1, y1], ...]} ],         # optional, source pixels, red
  "notes":  [ ["red", "Observed: ..."], ["green", "Expected: ..."], ["blue", "Steps: ..."] ],
  "footer": "Staging, build ..., date, who captured it" }

Refuses (exit 1) when a panel would be enlarged more than 1.25x: recapture at retina instead
(QA_DSF=2 with qa-branch-boot.mjs). ALWAYS open the finished PNG and look at it before uploading.
"""
import json, os, sys, tempfile
try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit('STOP: Pillow is not installed. Run:  python3 -m pip install pillow')

W, M = 1200, 24
INNER = W - 2 * M
COL = {'red': (205, 30, 30), 'green': (22, 128, 50), 'blue': (25, 85, 175)}
MAX_UPSCALE = 1.25


def font(size, bold=False):
    for d in ('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if bold else ''),
              '/usr/share/fonts/truetype/liberation/LiberationSans-%s.ttf' % ('Bold' if bold else 'Regular')):
        if os.path.exists(d):
            return ImageFont.truetype(d, size)
    sys.exit('STOP: no DejaVu or Liberation font found; captions cannot be measured.')


_probe = ImageDraw.Draw(Image.new('RGB', (4, 4)))


def wrap(text, f, width):
    """Wrap to width; a single word wider than the line is split, never cut off."""
    out, cur = [], ''
    for word in text.split():
        trial = (cur + ' ' + word).strip()
        if _probe.textlength(trial, font=f) <= width:
            cur = trial
            continue
        if cur:
            out.append(cur)
        while _probe.textlength(word, font=f) > width:
            n = len(word)
            while _probe.textlength(word[:n], font=f) > width:
                n -= 1
            out.append(word[:n]); word = word[n:]
        cur = word
    return out + [cur]


def build(spec, dst):
    ft, fl, fn, ff = font(26, True), font(19, True), font(19), font(16)
    rows = [('text', l, ft, (17, 17, 17), 0, 34) for l in wrap(spec['title'], ft, INNER)] + [('gap', 10)]
    for p in spec['panels']:
        im = Image.open(p['src']).convert('RGB')
        l, t, r, b = p.get('crop') or (0, 0, im.width, im.height)
        im = im.crop((l, t, min(r, im.width), min(b, im.height)))
        sc = min(INNER / im.width, MAX_UPSCALE if p.get('enlarge') else 1.0)
        if p.get('enlarge') and p['enlarge'] > MAX_UPSCALE:
            sys.exit('REFUSED: panel "%s" asks for %.2fx enlargement; that is blurry. Recapture at retina '
                     '(QA_DSF=2).' % (p.get('label', ''), p['enlarge']))
        if sc != 1.0:
            im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        for x0, y0, x1, y1 in p.get('boxes', []):
            d.rectangle([(x0 - l) * sc, (y0 - t) * sc, (x1 - l) * sc, (y1 - t) * sc], outline=COL['red'], width=4)
        if p.get('label'):
            rows += [('text', s, fl, COL['blue'], 0, 25) for s in wrap(p['label'], fl, INNER)] + [('gap', 6)]
        rows += [('img', im), ('gap', 18)]
    for colour, text in spec.get('notes', []):
        for i, s in enumerate(wrap(text, fn, INNER - 24)):
            rows.append(('note' if i == 0 else 'text', s, fn, COL[colour], 24, 26))
        rows.append(('gap', 10))
    if spec.get('footer'):
        rows += [('text', s, ff, (100, 100, 100), 0, 22) for s in wrap(spec['footer'], ff, INNER)]
    h = 2 * M + sum(r[1] if r[0] == 'gap' else r[1].height if r[0] == 'img' else r[5] for r in rows)
    out = Image.new('RGB', (W, h), 'white'); d = ImageDraw.Draw(out); y = M; widest = 0
    for r in rows:
        if r[0] == 'gap':
            y += r[1]
        elif r[0] == 'img':
            out.paste(r[1], (M, y)); d.rectangle([M, y, M + r[1].width - 1, y + r[1].height - 1], outline=(180, 180, 180))
            y += r[1].height
        else:
            _, s, f, c, ind, lh = r
            if r[0] == 'note':
                d.rectangle([M, y + 5, M + 14, y + 19], fill=c)
            d.text((M + ind, y), s, font=f, fill=c); widest = max(widest, ind + d.textlength(s, font=f)); y += lh
    if widest > INNER:
        sys.exit('REFUSED: a text line is %d px wide, the frame allows %d.' % (widest, INNER))
    out.save(dst)
    print('written %s  %dx%d  widest text %d of %d px. Now OPEN it and look.' % (dst, W, h, widest, INNER))
    return W, h


def selftest():
    d = tempfile.mkdtemp(); src = os.path.join(d, 's.png'); Image.new('RGB', (900, 200), (240, 240, 240)).save(src)
    spec = {'title': 'A long title ' * 14, 'panels': [{'label': 'Panel ' * 40, 'src': src, 'boxes': [[10, 10, 90, 60]]}],
            'notes': [['red', 'x' * 400], ['green', 'Expected ' * 40]], 'footer': 'f'}
    w, _ = build(spec, os.path.join(d, 'o.png')); assert w == W
    spec['panels'][0]['enlarge'] = 3
    try:
        build(spec, os.path.join(d, 'o2.png')); raise AssertionError('3x enlargement was accepted')
    except SystemExit as e:
        assert 'REFUSED' in str(e)
    print('SELFTEST PASSED: long title, unbroken 400-character word and labels all wrap; blurry enlargement refused')


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        selftest()
    elif len(sys.argv) == 3:
        build(json.load(open(sys.argv[1], encoding='utf-8')), sys.argv[2])
    else:
        sys.exit(__doc__)
