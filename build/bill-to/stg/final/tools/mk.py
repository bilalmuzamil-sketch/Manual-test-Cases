# builds annotated pictures for the 19 Dec final-pass part 3 drafts
import json, os, subprocess, sys, tempfile
A = '/home/user/Manual-test-Cases/build/testing-tools/annotate_v2.py'
OUT = '/tmp/claude-0/final-p3-post'
nb = lambda t: t.replace('\u00a0', ' ').strip()
def pdfpic(pdf, items, page, crop_pt, out, title, marks):
    it = [i for i in json.load(open(items)) if i['page'] == page]
    H = 841.89
    tmp = tempfile.mkdtemp()
    subprocess.run(['pdftoppm', '-r', '144', '-f', str(page), '-l', str(page), '-png', '-singlefile', pdf, tmp + '/p'], check=True)
    from PIL import Image
    im = Image.open(tmp + '/p.png'); im = im.crop((0, 0, im.width, int(crop_pt * 2))); im.save(tmp + '/c.png')
    args = ['/usr/bin/python3', A, tmp + '/c.png', out, '--title', title, '--scale', '1', '--gutter', '360']
    for needles, kind, label in marks:
        if isinstance(needles, tuple):  # raw box in points (x0, top0, x1, top1)
            x0, y0, x1, y1 = needles
        else:
            bx = []
            for nd in needles.split('+'):
                nd = nb(nd); hits = [i for i in it if nd in nb(i['str'])]
                if not hits: sys.exit(f'NOT FOUND {nd} in {pdf}')
                h = hits[0]; bx.append((h['x'], H - h['y'] - 9, h['x'] + max(h.get('w') or 0, 8), H - h['y'] + 3))
            x0, y0, x1, y1 = min(b[0] for b in bx) - 4, min(b[1] for b in bx) - 4, max(b[2] for b in bx) + 4, max(b[3] for b in bx) + 4
        args += ['--mark', '%d,%d,%d,%d:%s:%s' % (x0 * 2, y0 * 2, (x1 - x0) * 2, (y1 - y0) * 2, kind, label.replace(':', ' -'))]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
def shot(src, out, title, marks):
    args = ['/usr/bin/python3', A, src, out, '--title', title, '--scale', '2']
    for b, kind, label in marks:
        args += ['--mark', '%d,%d,%d,%d:%s:%s' % (*b, kind, label.replace(':', ' -'))]
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode: sys.exit(r.stderr)
def build(item, pics):
    d = f'{OUT}/{item}'; os.makedirs(d, exist_ok=True); paths = []
    for k, p in enumerate(pics, 1):
        out = f'{d}/Screenshot-{k}.png'; title = f"Screenshot {k} · {p['step']} – {p['shows']}"
        if p.get('pdf'): pdfpic(p['pdf'], p['items'], p.get('page', 1), p.get('crop', 330), out, title, p['marks'])
        else: shot(p['src'], out, title, p['marks'])
        paths.append(out)
    open(f'/home/user/Manual-test-Cases/build/bill-to/stg/final/p3-results/{item}.pics', 'w').write('\n'.join(paths) + '\n')
    print(item, len(paths))
