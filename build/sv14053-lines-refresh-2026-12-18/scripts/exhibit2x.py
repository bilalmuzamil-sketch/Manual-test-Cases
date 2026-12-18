import sys; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
from PIL import Image, ImageDraw, ImageFont
E = '/home/user/Manual-test-Cases/build/sv14053-lines-refresh-2026-12-18/ev2/'
MONO = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 30)
def req_panel(W, lines, col):
    h = 40 + 46 * len(lines); im = Image.new('RGB', (W, h), 'white'); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W - 1, h - 1), outline=col, width=4); y = 20
    for t, c, bold in lines:
        d.text((24, y), t, font=fnt(30, True) if bold else MONO, fill=c); y += 46
    return im
def shot(path, marks):
    s = Shot(E + path + '.png', E + path + '.json')
    for k, n, ink, side in marks: s.box(k, n=n, color=RED, ink=ink, badge_side=side)
    s.render(); s.review(E + 'review/' + path.replace('/', '_')); return s
# ---------- exhibit 1: before / after
secs = []
for env, title, sub, col, wo, reqs in [
    ('prod', 'BEFORE - Production', 'build v26.50.3-108db2b, 18 Dec 2026, work order S-2054', RED, 'S-2054',
     [('Requests captured in this run, after step 1:', (20, 20, 20), True),
      ('  status change           -> 201 (done)', (20, 20, 20), False),
      ('  lines refresh for S-2054 -> sent with the work order id', (0, 110, 50), False),
      ('X GET /api/work-orders/lines/  (no work order id) -> 404', RED, False),
      ('1 failed request with no work order id (the Sentry error)', RED, True)]),
    ('staging', 'AFTER - Staging', 'build v26.50.3-4c1633a, 18 Dec 2026, work order S-45931', GRN, 'S-45931',
     [('Requests captured in this run, after step 1:', (20, 20, 20), True),
      ('  status change            -> 201 (done)', (20, 20, 20), False),
      ('  lines refresh for S-45931 -> sent with the work order id', (0, 110, 50), False),
      ('  no request without a work order id', (0, 110, 50), False),
      ('0 failed requests', GRN, True)])]:
    a = shot(f'{env}-board-natural/01-wo-lines', [('btn', 1, 'outline', 'bottom')])
    la = crop_snap(a, (0, 0, a.W, a.marks['line'][3] + 20))
    b = shot(f'{env}-board-natural/03-board-after', [('nav', 2, 'outline', 'bottom')])
    lb = crop_snap(b, (0, 0, b.W, 620))
    body = vstack([frame(la), frame(lb)], gap=16)
    body = caption_band(body, [(f'1  On the Lines page of {wo}, click "Mark Reviewed"', False, None),
                               ('2  Straight away, click "Work Orders" in the top menu: the Work Orders board opens', False, None)], size=30)
    body = vstack([body, req_panel(body.width, reqs, col)], gap=10)
    secs.append(header(body, title, sub, col, size=34))
ex = vstack(secs, gap=50)
ex = title_band(ex, 'SV-14053 - Mark Reviewed on a work order\'s Lines page, then straight to the Work Orders board (normal speed)', size=36)
ex.save(E + '../ev/SV-14053_before-after.png'); print('exhibit 1', ex.size)
# ---------- exhibit 2: other checks on staging
P = []
for path, marks, crop, cap in [
    ('staging-otherwo-back/03-wo-b-after', [('dtitle', 1, True, 'top')], 'full',
     [('Empty work order S-45936 (top left), opened while the review of S-45934 was still running: no line from S-45934 appears.', False, None),
      ('1  Its "New Line" window opens on its own because the work order has no lines (normal for an empty work order)', False, None)]),
    ('staging-otherwo-back/04-back-on-a', [('status', 1, True, 'top'), ('line', 2, 'outline', 'top-left')], (60, 130, 2850, 520),
     [('1  Back on S-45934: status Complete', False, None), ('2  Its own line is shown', False, None)]),
    ('staging-board-d/05-after-close', [('create', 1, 'outline', 'left')], (0, 0, 2880, 620),
     [('1  After the review finished on the board: Create Work Order > X > "Are you sure you want to close this dialog?" > Close.', False, None),
      ('    The window closed and the board is usable again (work order S-45933).', False, None)]),
    ('staging-conflict-409/02a-toast', [('toast', 1, 'outline', 'left'), ('status', 2, True, 'top')], 'full',
     [('1  S-45941 was invoiced in another session; clicking Mark Reviewed on the old page shows this warning', False, None),
      ('2  The page reloads and shows the real status (Invoiced); the Review badge is gone', False, None)])]:
    s = shot(path, marks); im = caption_band(frame(crop_safe(s, (0, 0, s.W, s.H)) if crop == 'full' else crop_snap(s, crop)), cap, size=30); P.append(im)
ex2 = title_band(vstack(P, gap=50), 'SV-14053 - other checks on Staging (build v26.50.3-4c1633a), 18 Dec 2026', size=36)
ex2.save(E + '../ev/SV-14053_other-checks.png'); print('exhibit 2', ex2.size)
