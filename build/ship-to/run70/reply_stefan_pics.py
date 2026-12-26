"""reply_stefan_pics.py — 26 Dec 2026: the annotated pictures for the reply to Stefan's Ship To list (SV-13430, comment 84906), cut from the Staging runs. Usage: /usr/bin/python3 reply_stefan_pics.py  → /tmp/claude-0/shipto/reply/p/NN.png + sheet.png
Each row: number, source (case/step or path), crop x0,y0,x1,y1 in the source's pixels, title, marks (x,y,w,h in the source's pixels, good|bad, text)."""
import glob, json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = '/tmp/claude-0/shipto/reply/'; os.makedirs(D + 'p', exist_ok=True); A = os.path.abspath(os.path.dirname(__file__) + '/../../testing-tools/annotate_v2.py'); RES = os.path.dirname(os.path.abspath(__file__)) + '/results/'
def raw(c, s):
    r = open(RES + c + '.txt').read(); m = re.search(r'carry "x?(\w+)"', r); st = m.group(1) if m else ''; fs = [f for f in glob.glob(f'/tmp/claude-0/out/st-g*/*c{c}/result.json') if not json.load(open(f)).get('stopped')]
    f = ([x for x in fs if st and st in open(x).read()] or sorted(fs, key=os.path.getmtime))[-1]; return os.path.dirname(f) + f'/step-{s}.png'
P = [
 ('01', raw('10007831', 3), (60, 380, 2860, 2840), 'QuickBooks, US invoice SGOKU-49225 for a work order with a Ship To', ['685,985,495,205:good:Ship to: the address picked on the work order', '1960,2500,780,230:good:Sales tax $5.00 and total $105.00, as in ShopView']),
 ('02', raw('10008127', 6), (0, 0, 2880, 1950), 'QuickBooks, US credit CM-4974 with $0 tax, for an invoice with a Ship To', ['2290,1470,520,330:good:Tax $0.00 and total $100.00, as in ShopView']),
 ('03', raw('10008130', 6), (0, 0, 2880, 1950), 'QuickBooks, US part sale credit CM-4966 with tax and no Ship To', ['2320,1505,500,300:good:Tax $12.00 and total $112.00, as in ShopView']),
 ('04', raw('10005692', 6), (40, 700, 2640, 2000), 'Change Customer: the new customer has a default Ship To', ['60,1262,400,125:good:Ship To is the new customer\'s default address', '1960,1870,650,125:good:The tax is that address\'s tax: 7%, $7.00']),
 ('05', raw('10008131', 6), (40, 700, 2640, 2000), 'Change Customer: the tax of the new default address was deleted', ['60,1262,400,125:good:Ship To is the new customer\'s default address', '1960,1870,650,125:good:The location\'s own tax is used: 5%, $5.00']),
 ('06', raw('10008132', 9), (940, 460, 2260, 1520), 'Save clicked while the Google address was still loading: the address as saved', ['1030,770,1140,330:good:Street, city, postal code, province and country are all saved']),
 ('07', raw('10008134', 7), (940, 420, 2260, 1560), 'A Quebec address picked from Google', ['1035,945,560,110:good:State/Province is filled with Québec']),
 ('08', raw('10008136', 11), (940, 460, 2260, 1520), '"v2a3c3" typed and Save clicked straight away: the address as saved', ['1610,890,555,95:good:The postal code is saved as V2A 3C3', '1035,1215,1130,110:good:The tax that was selected is still there']),
 ('09', raw('10005722', 9), (40, 820, 1700, 1480), 'After the customer\'s default address was deleted', ['60,1310,500,110:good:The open work order goes back to "This customer"']),
 ('10', raw('10008138', 8), (940, 440, 2260, 1560), 'Delete clicked on an address another user had already deleted', ['1040,1275,420,85:good:A message appears: the address was not found']),
 ('11', raw('10005585', 11), (40, 820, 1700, 1780), 'After "Use This Customer" on a work order', ['65,1300,480,125:good:Ship To reads "This customer"', '65,1430,640,305:good:The typed address was not added to the list']),
 ('12', raw('10008140', 9), (1040, 380, 2680, 2000), 'Update All after the address\'s old tax was deleted', ['1950,1865,660,130:good:The open work order now has the new tax: 15%, $15.00']),
 ('13', raw('10008141', 3), (940, 220, 2260, 1760), 'New Asset window opened from a Counter Sale', ['1030,400,1140,1130:good:There is no Ship To field']),
 ('14', raw('10008142', 6), (40, 60, 1700, 1000), 'The asset after its VIN was split into a new asset file', ['80,340,430,90:good:The asset has its own new VIN', '80,826,460,66:good:It keeps its Ship To']),
 ('15', raw('10006550', 8), (40, 140, 2640, 1240), 'Create Invoice clicked while the new Ship To was still saving', ['1650,880,470,275:good:The invoice has the address that was picked']),
 ('16', raw('10008144', 3), (40, 380, 2680, 2000), 'The new part sale made by a split', ['60,955,450,130:good:It has the same Ship To as the first one', '1960,1790,650,150:good:And the same tax: 12%, $12.00']),
 ('17', raw('10008143', 6), (20, 0, 1055, 700), 'A part sale reversed and invoiced again', ['385,285,300,170:good:The new invoice prints the Ship To again']),
 ('18', raw('10005727', 1), (40, 140, 2640, 1300), 'An invoice with a Ship To', ['1645,880,480,365:good:The Ship To box between Bill To and Remit Payment To']),
 ('19', raw('10007813', 4), (1060, 1060, 2700, 2000), 'History: the version of the invoice that was emailed', ['1655,1628,466,268:good:The Ship To is the one that was printed then']),
 ('20', raw('10005754', 12), (390, 690, 2810, 1290), 'Work Order Log after the Ship To was changed', ['1005,1035,1390,95:good:The change is logged with the old and the new address']),
 ('21', raw('10005757', 2), (530, 175, 3200, 700), 'Sales Tax Collected, sorted by Ship To', ['1722,300,335,330:good:The Ship To column, right after Customer, sorted A to Z']),
 ('22', raw('10005758', 3), (0, 0, 2200, 440), 'The exported CSV file', ['790,128,170,300:good:Ship To comes right after Customer']),
 ('23', '/tmp/claude-0/shipto/portal/run-1-3.png', (420, 0, 2460, 900), 'The printed invoice opened from the customer portal', ['1138,440,605,240:good:The Ship To is on it']),
 ('24', raw('10007840', 4), (0, 0, 2904, 1130), 'QuickBooks, a customer who does not use Ship To: before the release and now', ['1490,452,240,124:good:The same shipping address as before the release', '2550,1030,330,46:good:The same total: $105.00']),
 ('25', D + '../rd/c/pair-85-modern.png', (0, 0, 2170, 950), 'Printed invoice without a Ship To: before the release (left) and now (right)', ['1170,290,930,150:good:The same boxes as before, no Ship To'])]
for n, src, c, t, marks in P:
    if sys.argv[1:] and n not in sys.argv[1:]: continue
    i = Image.open(src).convert('RGB').crop(c); k = 1800 / i.width; i = i.resize((1800, int(i.height * k)), Image.LANCZOS)
    ft = lambda n, b='-Bold': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n); top = 74 + 50 * len(marks); o = Image.new('RGB', (1840, i.height + top + 20), 'white'); o.paste(i, (20, top)); d = ImageDraw.Draw(o); d.rectangle((0, 0, 1840, 60), fill=(232, 240, 254)); d.text((20, 13), t, font=ft(30), fill=(32, 33, 36)); d.rectangle((19, top - 1, 1820, top + i.height), outline=(190, 190, 190))
    assert d.textlength(t, font=ft(30)) < 1800, t
    for n2, x in enumerate(marks, 1):   # the sentence stands above the picture, its number on the box: no line crosses the picture
        b, g, w = x.split(':', 2); q = [int(v) for v in b.split(',')]; col = (27, 126, 63) if g == 'good' else (211, 47, 47); y = 68 + 50 * (n2 - 1); x0, y0 = 20 + (q[0] - c[0]) * k, top + (q[1] - c[1]) * k; x1, y1 = x0 + q[2] * k, y0 + q[3] * k
        for cx, cy in ((44, y + 20), (x1, y0)): d.ellipse((cx - 19, cy - 19, cx + 19, cy + 19), fill=col); d.text((cx, cy), str(n2), font=ft(24), fill='white', anchor='mm')
        d.text((76, y + 4), w, font=ft(27, ''), fill=col); d.rounded_rectangle((x0, y0, x1, y1), 8, outline=col, width=5); d.ellipse((x1 - 19, y0 - 19, x1 + 19, y0 + 19), fill=col); d.text((x1, y0), str(n2), font=ft(24), fill='white', anchor='mm')
    o.save(D + f'p/{n}.png'); print(n, o.size, end=' · ')
fs = sorted(glob.glob(D + 'p/*.png')); H = 420
for part in range(0, len(fs), 14):
    g = fs[part:part + 14]; o = Image.new('RGB', (1800, H * ((len(g) + 1) // 2)), 'gray')
    for k, f in enumerate(g): i = Image.open(f); i.thumbnail((890, H - 10)); o.paste(i, ((k % 2) * 900, (k // 2) * H))
    o.save(D + f'sheet{part // 14}.png')
