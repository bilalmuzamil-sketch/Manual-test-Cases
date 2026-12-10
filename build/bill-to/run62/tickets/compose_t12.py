"""compose_t12.py — 10 Dec 2026, Story Defect (Story 16, S16-R7): a portal deposit link paid after the work order's Bill To changed is charged and recorded.
T12a = Bill To changed to the new payer AFTER the link was made | the portal then shows "Deposit Recorded". T12b = Stripe still offers CA$25.00 for the same
work order | the ShopView Finance tab lists the $25.00 deposit. QA site sv12289 (the portal's paired shop site). Run with PYTHONPATH=/tmp/pylib /usr/local/bin/python3."""
from compose_t9 import both
G = (21, 104, 60)
E = '../ev/296804/out/'
both('T12a-billto-changed-then-recorded.png', 'The Bill To was changed after the deposit link was made, yet paying the link records the deposit',
     E + 'Screenshot-6-picked.png', E + 'Screenshot-9-after-pay.png',
     'Work order S12289-20297: "Bill To" changed to BT-S16-4 New Payer', 'Portal after "Pay": "Deposit Recorded", DEP-5091 $25.00 Online',
     ll='ShopView, Customer card, after the link was made', rl='Customer portal, same tab the link opened', R2=(200, 35, 45))
both('T12b-charged-and-listed.png', 'No refusal at checkout, and the $25.00 deposit is on the work order',
     E + 'Screenshot-7-checkout.png', E + 'Screenshot-10-finance-deposit.png',
     'Checkout still offers CA$25.00 for S12289-20297 (no refusal)', 'Finance tab after reload: Payments (Deposit) Online $25.00',
     ll='Stripe test checkout ("Sandbox") opened from the link', rl='ShopView, work order S12289-20297', R=(200, 35, 45), R2=(200, 35, 45))
