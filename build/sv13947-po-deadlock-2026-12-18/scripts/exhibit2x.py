import sys, json; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
E = '/home/user/Manual-test-Cases/build/sv13947-po-deadlock-2026-12-18/ev2/'
cols = []
for env, title, sub, col, cap in [
    ('prod', 'BEFORE - Production', 'build v26.50.3-108db2b, 18 Dec 2026, purchase order S1-2035', RED,
     [('1  Parts > Orders list: Total Cost $60.00', False, None),
      ('2  Its order page: 6 parts, $10 + $11 + $12 + $15 + $13 + $14 = $75.00', False, None),
      ('$15.00 of parts missing from the total (1 of 16 bursts on Production)', True, RED)]),
    ('staging', 'AFTER - Staging', 'build v26.50.3-4c1633a, 18 Dec 2026, purchase order S4-45900', GRN,
     [('1  Parts > Orders list: Total Cost $75.00', False, None),
      ('2  Its order page: 6 parts, $10 + $13 + $12 + $11 + $15 + $14 = $75.00', False, None),
      ('Total matches the parts (16 of 16 bursts on Staging)', True, GRN)])]:
    L = Shot(E + f'{env}-list.png', E + f'{env}-list.json'); L.box('value', n=1, color=RED); L.render()
    L.review(E + f'review/{env}-list')
    row = L.marks['row']; rh = row[3] - row[1]; li = crop_snap(L, (row[0], row[1] - rh, row[2], row[3] + rh))
    P = Shot(E + f'{env}-page.png', E + f'{env}-page.json'); P.box('col', n=2, color=RED); P.render()
    P.review(E + f'review/{env}-page')
    t = P.marks['table']; pg = crop_snap(P, (t[0] - 2, t[1], t[2] + 2, t[3] + 6))
    W = max(li.width, pg.width)
    body = vstack([frame(li), frame(pg)])
    body = caption_band(body, cap, size=34)
    cols.append(header(body, title, sub, col, size=36))
ex = title_band(vstack(cols, gap=50), 'SV-13947 - one vendor part, then 5 more requested on the same work order at the same moment (auto-ordering on)')
ex.save(E + '../ev/SV-13947_before-after.png'); print(ex.size)
