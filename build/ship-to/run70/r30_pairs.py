"""r30_pairs.py — second whole Staging run (28 Dec 2026): before/now pictures of the release-day tests (tonight's picture beside the one kept from before Ship To), into /tmp/claude-0/shipto/rd/c30/."""
import os, time
from PIL import Image, ImageDraw, ImageFont
D = '/tmp/claude-0/shipto/rd/'; os.makedirs(D + 'c30', exist_ok=True); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
def pair(a, b, out, w=1600, h=1000):
    o = Image.new('RGB', (2 * w + 20, h + 50), 'white'); d = ImageDraw.Draw(o)
    for x, p, t in ((0, a, 'BEFORE SHIP TO (picture kept from before)'), (w + 20, b, time.strftime('NOW (Staging, %-d %b %Y)', time.gmtime(os.path.getmtime(D + b))))):
        m = Image.open(D + p).convert('RGB'); m = m.resize((w, int(m.height * w / m.width))).crop((0, 0, w, h)); o.paste(m, (x, 50)); d.text((x + 10, 10), t, fill='#111', font=F)
    o.save(f'{D}c30/{out}.png')
if __name__ == '__main__':
    for c, k in (('10005776', '2'), ('10005786', '2'), ('10005787', '2'), ('10005789', '3'), ('10005797', '4')): pair(f'before/{c}-{k}.png', f'after/{c}-{k}.png', c)
    for n in ('before', 'after'):
        os.system(f'pdftoppm -r 130 -png -f 1 -l 1 {D}{n}/10005790.pdf {D}c30/90-{n}')
    f = lambda n: 'c30/' + sorted(x for x in os.listdir(D + 'c30') if x.startswith('90-' + n))[0]
    pair(f('before'), f('after'), 'pair-90', 1075, 1450)
    for k in ('modern', 'legacy'):   # 10005785: the printed invoice in both layouts, before Ship To beside tonight's
        for n in ('before', 'after'): os.system(f'pdftoppm -r 130 -png -f 1 -l 1 {D}{n}/10005785-{k}.pdf {D}c30/85-{k}-{n}')
        g = lambda n: 'c30/' + sorted(x for x in os.listdir(D + 'c30') if x.startswith(f'85-{k}-{n}'))[0]
        pair(g('before'), g('after'), f'pair-85-{k}', 1075, 1450)
