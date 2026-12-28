#!/usr/bin/env python3
"""pics_15078.py — 28 Dec 2026: the pictures for the QA comment on SV-15078 out of the worker's full screenshots (crops of Settings → Taxes with the mouse on the trash icon, one under the other with a caption). Run with /usr/bin/python3."""
from PIL import Image, ImageDraw, ImageFont
E = '/home/user/w78/evidence/'; O = '/tmp/claude-0/sv15078/'; F = lambda s, b=True: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s); W = 2000
def strip(f, box): i = Image.open(E + f).convert('RGB').crop(box); return i.resize((W - 80, int(i.height * (W - 80) / i.width)))
def sheet(out, title, rows):
    ims = [(strip(f, b), t, ok) for f, b, t, ok in rows]; h = 96 + sum(i.height + 86 for i, _, _ in ims) + 20; s = Image.new('RGB', (W, h), 'white'); d = ImageDraw.Draw(s); d.rectangle((0, 0, W, 78), fill='#1f2937'); d.text((40, 20), title, font=F(32), fill='white'); y = 96
    for i, t, ok in ims:
        d.text((40, y + 10), ('✓ ' if ok else '') + t, font=F(28, False), fill='#0b6b2e' if ok else '#111827'); y += 58; s.paste(i, (40, y)); d.rectangle((40, y, W - 41, y + i.height), outline='#1a7f3c', width=4); y += i.height + 28
    s.save(O + out); print(out, s.size)
T = (520, 270, 3200, 556)
sheet('1.png', 'Ship To tax on a work order: the trash icon in Settings → Taxes follows the document', [('B12-ship-to-tax-used.png', T, 'Open work order uses the tax as its Ship To tax: "Cannot delete currently used tax"', 1), ('B18-invoiced-free.png', T, 'Work order invoiced: the tax can be deleted', 1), ('B19-reversed-used.png', T, 'Invoice reversed: the tax is in use again', 1), ('B20-paid-free.png', T, 'Invoiced again and paid: the tax can be deleted', 1)])
sheet('2.png', 'Other uses of a tax, with about 600 taxes in the shop', [('B02-customer-tax-used.png', T, 'Used by a customer', 1), ('B05-vendor-tax-used.png', T, 'Used by a vendor', 1), ('B07-location-tax-used.png', T, 'Used by a location', 1), ('B03-two-users-one-released.png', T, 'Two customers used it, one let go: still in use', 1), ('B04-customer-tax-released.png', T, 'The last one let go: it can be deleted', 1)])
sheet('3.png', 'Work order S15078-19916: Ship To changed from a 5% to a 12% address', [('E3-work-order-log.png', (380, 530, 2820, 1440), 'The log shows the Ship To change and the tax change 5% → 12%', 1), ('E2b-totals-12-percent.png', (1100, 1170, 2700, 1640), '$221.00 with 12%: $26.52, total $247.52', 1)])
R = [('Save (seconds, middle of 5 saves)', '107 taxes', '150 taxes', '300 taxes', '600 taxes'), ('Customer, name changed', '0.55', '0.32', '0.33', '0.39'), ('Customer, another tax', '0.52', '0.34', '0.37', '0.37'), ('Work order, Ship To with another tax', '0.43', '0.32', '0.33', '0.37'), ('New work order with a Ship To tax', '1.23', '0.68', '0.51', '0.54'), ('Vendor, another tax', '0.49', '0.32', '0.32', '0.34'), ('Location, another tax', '0.37', '0.26', '0.34', '0.30'), ('Create invoice', '2.18', '1.90', '1.34', '1.33'), ('Reverse invoice', '1.44', '1.32', '0.94', '0.87'), ('On screen: Save until the window closes', '0.96', '1.60', '1.28', '1.01')]
X = [40, 900, 1170, 1440, 1710]; s = Image.new('RGB', (W, 96 + 62 * len(R) + 110), 'white'); d = ImageDraw.Draw(s); d.rectangle((0, 0, W, 78), fill='#1f2937'); d.text((40, 20), 'The time to save no longer grows with the number of taxes', font=F(32), fill='white')
for k, r in enumerate(R):
    y = 96 + 62 * k
    if k % 2: d.rectangle((20, y, W - 20, y + 61), fill='#f3f4f6')
    for x, v in zip(X, r): d.text((x, y + 15), v, font=F(28, k == 0), fill='#111827' if x < 1700 or k == 0 else '#0b6b2e')
d.text((40, 96 + 62 * len(R) + 24), 'For comparison, Staging without the change, same day: customer save 2.9 to 5.0 seconds with 163 taxes, 51.6 seconds with 578 taxes.', font=F(25), fill='#b45309'); s.save(O + '4.png'); print('4.png', s.size)
