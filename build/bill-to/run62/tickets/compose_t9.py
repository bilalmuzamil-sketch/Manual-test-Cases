"""compose_t9.py — 10 Dec 2026, Bill To portal defect (PRD v29 S16-R1/R2/R4/R5): who sees and pays an invoice billed to another customer. Two landscape
pictures from the QA portal (sv12289's customer portal, signed in as the contacts): T9a = payer's contact (nothing) beside the customer's contact (Pay Now,
no "Billed to"); T9b = "pay several" for each. Output T9a-portal-who-sees.png, T9b-portal-pay-several.png. Run with PYTHONPATH=/tmp/pylib."""
from compose_q40 import Image, ImageDraw, FB, FR
R = (200, 35, 45)
def both(out, title, l, r, ls, rs, ll, rl, H=760, R=R, R2=None):
    R2 = R2 or R  # both sides are the fault: red frames
    a = Image.open(l).convert('RGB'); b = Image.open(r).convert('RGB'); a = a.resize((int(a.width * H / a.height), H)); b = b.resize((int(b.width * H / b.height), H))
    W = a.width + b.width + 90; o = Image.new('RGB', (W, H + 190), (255, 255, 255)); d = ImageDraw.Draw(o); d.rectangle((0, 0, W, 56), fill=(246, 248, 250)); d.text((24, 14), title, font=FB, fill=(20, 24, 32))
    x1, x2, y = 30, a.width + 60, 110; d.text((x1, 70), ll, font=FB, fill=R); d.text((x2, 70), rl, font=FB, fill=R2); o.paste(a, (x1, y)); o.paste(b, (x2, y))
    for x, w, cc in ((x1, a.width, R), (x2, b.width, R2)): d.rectangle((x - 3, y - 3, x + w + 3, y + H + 3), outline=cc, width=4)
    d.text((x1, y + H + 16), ls, font=FR, fill=R); d.text((x2, y + H + 16), rs, font=FR, fill=R2); o.save(out); print(out, o.size)
if __name__ == '__main__':
  both('T9-0-shop-invoice.png', 'In ShopView: work order S12289-20314 for "BT-S16-3 Fleet", Bill To "BT-S16-3 Payer" picked on screen, then invoiced',
       '../ev/tkp1/out/Screenshot-2-billto-picked.png', '../ev/tkp1/out/Screenshot-4-invoiced.png', 'Bill To picked: BT-S16-3 Payer', 'Invoice S12289-20314 created, $80.00',
       ll='QA site qb1, Customer card', rl='QA site qb1, Finance tab', R=(21, 104, 60))
  both('T9a-portal-who-sees.png', 'Invoice S12289-20314, billed to "BT-S16-3 Payer": the payer\'s contact sees nothing, the customer\'s contact can pay it',
       '../ev/tkp2/out/Screenshot-1-portal.png', '../ev/tkp3/out/Screenshot-2-inv-S12289-20314.png',
       'Payer\'s contact: "No results."', 'Customer\'s contact: "Pay Now", no "Billed to BT-S16-3 Payer" line',
       ll='Portal as "BT-S16-3 Payer Contact"', rl='Portal as "BT-S16-3 Fleet Contact"')
  both('T9b-portal-pay-several.png', 'Paying several at once: the payer cannot include its invoice; the customer can include invoices billed to others',
         '../ev/296801/out/Screenshot-2-several.png', '../ev/296802/out/Screenshot-4-several.png',
         'Payer\'s contact: only its own $40.00; the $150.00 billed to it is missing', 'Customer\'s contact: $300.00, incl. two invoices billed to others',
         ll='Portal as "BT-S16-7 Payer Contact"', rl='Portal as "BT-S16-2 Fleet Contact"')
