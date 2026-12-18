import sys; sys.path.insert(0, '/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import *
E = '/home/user/Manual-test-Cases/build/sv13949-accept-delivery-stale-part-2026-12-18/ev2/'
O = '/home/user/Manual-test-Cases/build/sv13949-accept-delivery-stale-part-2026-12-18/ev/'
def table_crop(S):
    a, b = S.marks['rowA'], S.marks['rowB']
    return crop_snap(S, (a[0] - 10, a[1] - 130, 2860, b[3] + 30))
secs = []
for env, title, sub, col, pre, cap_before, cap_after, vals in [
    ('prod', 'BEFORE - Production (without the fix)', 'build v26.50.3-108db2b, 18 Dec 2026, purchase order I1-39', RED, 'ZZ49M569',
     'Before receiving: part A 0 at $5.00, part B 0 at $7.00',
     [('1  Part A (the part the line was first picked as): no stock, but Avg Cost jumped to $25.00', False, None),
      ('2  Part B (the part whose number the line now has): the 1 received unit is here', False, None),
      ('3  ...but its Avg Cost stayed $7.00: the stock and the $25 cost landed on different parts', True, RED)], RED),
    ('staging', 'AFTER - Staging (with the fix)', 'build v26.50.3-4c1633a, 18 Dec 2026, purchase order I4-9', GRN, 'ZZ49M656',
     'Before receiving: part A 0 at $5.00, part B 0 at $7.00',
     [('1  Part A: unchanged, Avg Cost $5.00', False, None),
      ('2  Part B: the 1 received unit is here', False, None),
      ('3  Part B Avg Cost $25.00: the stock and the cost are on the same part', True, GRN)], GRN)]:
    B0 = Shot(E + f'{env}-M-edit/00-inventory-before.png', E + f'{env}-M-edit/00-inventory-before.json')
    B0.render(); b0 = table_crop(B0)
    A1 = Shot(E + f'{env}-M-edit/08-inventory-after.png', E + f'{env}-M-edit/08-inventory-after.json')
    A1.box('costA', n=1, color=vals, ink=True, max_pad=8)
    A1.box('qtyB', n=2, color=vals, ink='outline', max_pad=8)
    A1.box('costB', n=3, color=vals, ink=True, max_pad=8)
    A1.render(); A1.review(E + f'review/{env}-after')
    a1 = table_crop(A1)
    body = vstack([caption_band(frame(b0), [(cap_before, True, None)], size=30),
                   caption_band(frame(a1), [('After receiving the line (edited from part A to part B, cost $25):', True, None)] + cap_after, size=30)])
    secs.append(header(body, title, sub, col, size=36))
ex = title_band(vstack(secs, gap=50), 'SV-13949 - a purchase-order line picked as part A, edited to part B\'s number, then received at $25')
ex.save(O + 'SV-13949_before-after.png'); print('before-after', ex.size)
# steps locator: the edit dialog (production)
D = Shot(E + 'prod-M-edit/02-edit-to-B.png', E + 'prod-M-edit/02-edit-to-B.json')
D.box('field', n=1, color=RED, ink='outline', max_pad=8)
D.box('cost', n=2, color=RED, ink='outline', max_pad=8)
D.box('save', n=3, color=RED, ink='outline', max_pad=8)
D.render(); D.review(E + 'review/prod-edit')
f, s = D.marks['field'], D.marks['save']
d = crop_safe(D, (884, f[1] - 100, 1992, s[3] + 40))
d = caption_band(frame(d), [('1  Part Number changed from ZZ49M569-A to part B (ZZ49M569-B)', False, None),
                            ('2  Cost set to $25', False, None), ('3  Save', False, None)], size=30)
d = title_band(d, 'Edit Order Item dialog (Production)')
d.save(O + 'SV-13949_step-edit-line.png'); print('edit', d.size)
