"""compose_q40.py — 10 Dec 2026, Bill To defect for the Product Owner's question 40 (points 1,2,3,4,6,7,8): one landscape picture per point — the QA site today
(its annotated test picture, red frame) beside the design picture (green frame), banner = what you are looking at. Output T7-*.png here (design pictures come from
the TMS case attachments cached in /tmp/claude-0/designref). Run with PYTHONPATH=/tmp/pylib."""
from PIL import Image, ImageDraw, ImageFont
FB = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26); FR = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 22)
E = '../ev/'; D = '/tmp/claude-0/designref/'
def side(out, title, qa, design, qsay, dsay, H=760, ql='The QA site today (10 Dec 2026)', dl='The Bill To design'):
    a = Image.open(qa).convert('RGB'); b = Image.open(design).convert('RGB')
    a = a.resize((int(a.width * H / a.height), H)); b = b.resize((int(b.width * H / b.height), H))
    W = a.width + b.width + 90; o = Image.new('RGB', (W, H + 190), (255, 255, 255)); d = ImageDraw.Draw(o)
    d.rectangle((0, 0, W, 56), fill=(246, 248, 250)); d.text((24, 14), title, font=FB, fill=(20, 24, 32))
    x1, x2, y = 30, a.width + 60, 110; d.text((x1, 70), ql, font=FB, fill=(200, 35, 45)); d.text((x2, 70), dl, font=FB, fill=(21, 104, 60))
    o.paste(a, (x1, y)); o.paste(b, (x2, y)); d.rectangle((x1 - 3, y - 3, x1 + a.width + 3, y + H + 3), outline=(200, 35, 45), width=4); d.rectangle((x2 - 3, y - 3, x2 + b.width + 3, y + H + 3), outline=(21, 104, 60), width=4)
    d.text((x1, y + H + 16), qsay, font=FR, fill=(200, 35, 45)); d.text((x2, y + H + 16), dsay, font=FR, fill=(21, 104, 60)); o.save(out); print(out, o.size)
P = [('T7-1-help-line.png', '1. The help line under "Bill Invoices To" is black; the design shows it grey', E + '296875/out/Screenshot-1-edit-1440.png', D + '4979.png', 'Edit Customer: help line in black', 'Design: the same line in grey'),
     ('T7-2-pays-for-count.png', '2. The "Pays for" number on the customer card is black; the design shows it blue', E + '296881/out/Screenshot-1-counters.png', D + '4973.png', 'Pays for 1 in black, like Contacts and Assets', 'Design: Pays for 1 in blue'),
     ('T7-3-pays-for-window.png', '3–4. "... pays for" window: no bullet before the name, black line, blue "Close"', E + '296883/out/Screenshot-1-window.png', D + '4974.png', 'No bullet, black line, blue Close', 'Design: bullet before each name, grey line, grey Close'),
     ('T7-4-reverse-warning.png', '6. Reverse a paid invoice: "Open Payments" outlined and "Close" filled; the design has it the other way round', E + '296922/out/Screenshot-1-warning.png', D + '5071.png', '"Open Payments" outlined, "Close" filled blue', 'Design: "Open Payments" filled blue, "Close" outlined'),
     ('T7-5-delete-window.png', '7. "Delete Customer" window: white title row, no bullet, red "Remove As Default Bill To"', E + '296926/out/Screenshot-5-after-4.png', D + '5020.png', 'White title row, no bullet, red button', 'Design: yellow title row, bulleted link, blue button'),
     ('T7-6-remove-confirm.png', '7. The next window\'s "Remove" button is red; the design shows it blue', E + '296940/out/Screenshot-6-remove.png', D + '5024.png', '"Remove" in red', 'Design: "Remove" in blue'),
     ('T7-7-billto-list-width.png', '8. Work order: the Bill To list is about as wide as the customer card; the design draws it much wider', E + '296943/out/Screenshot-1-list.png', D + '4995.png', 'List ~236 px wide, stops short of the lines table', 'Design: list much wider, over the lines table')]
if __name__ == '__main__':
    for p in P: side(*p)
