import sys; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
E = '/home/user/Manual-test-Cases/build/sv14000-receive-date-cleared-2026-12-18/ev2/'
OK = []
def before(d, num):
    s = Shot(E + d + '/05-blurred.png', E + d + '/05-blurred.json'); s.box('crash', n=1, color=RED); s.render(); s.review(E + 'review/' + d)
    c = s.items[0]['rect']; cx = (c[0] + c[2]) // 2
    im = crop_snap(s, (cx - 1070, 114, cx + 1070, c[3] + 60))
    im = caption_band(frame(im), [('1  After the date is cleared the whole section is replaced by "Something went wrong loading this section" with a Retry button', False, None)], size=30)
    OK.append(len(s.items)); return header(im, 'BEFORE - Production', f'build v26.50.3-108db2b, 18 Dec 2026, {num}', RED, size=34)
def after(d, crop, num, rows):
    s = Shot(E + d + '/05-blurred.png', E + d + '/05-blurred.json')
    s.box('invoice', n=2, color=RED, ink='outline', max_pad=5, badge_side='top'); s.box('date', n=3, color=RED, ink='outline', max_pad=5, badge_side='top'); s.box('button', n=4, color=RED, ink='outline', badge_side=('bottom' if 'modal' in d else 'left'))
    s.render(); s.review(E + 'review/' + d)
    im = caption_band(frame(crop_snap(s, crop)), rows, size=30)
    OK.append(len(s.items)); return header(im, 'AFTER - Staging', f'build v26.50.3-4c1633a, 18 Dec 2026, {num}', GRN, size=34)
cap = lambda btn: [('2  The vendor invoice number is still there', False, None),
                   ('3  The date is empty and marked "Invoice date is a required field"', False, None),
                   (f'4  "{btn}" is greyed out, so nothing can be received without a date', False, None)]
secs = []
for t, bd, bn, ad, crop, an, btn in [
    ('1. Purchase order receive page', 'prod-po', 'purchase order S-2051', 'staging-po', (650, 290, 2790, 1740), 'purchase order S4-45926', 'Receive Parts (1)'),
    ('2. Bulk receive, two vendors on one purchase order', 'prod-bulk', 'purchase order S-2052', 'staging-bulk', (40, 389, 2840, 1250), 'purchase order S4-45927', 'Receive This PO (1)'),
    ('3. Work order > Parts > Receive window', 'prod-modal', 'work order S-2053', 'staging-modal', (330, 200, 2510, 1580), 'work order S4-45929', 'Receive Parts (1)')]:
    b = before(bd, bn); a = after(ad, crop, an, cap(btn))
    secs.append(title_band(vstack([b, a], gap=30), t, size=36))
ex = title_band(vstack(secs, gap=60), 'SV-14000 - pick an invoice date in the calendar, then click the same day again to clear it', size=38)
ex.save(E + '../ev/SV-14000_before-after.png'); print(ex.size, 'marks drawn per screen:', OK)
