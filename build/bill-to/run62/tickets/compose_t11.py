"""compose_t11.py — 10 Dec 2026, regular Bug (not Bill To): STAGING pictures only (QA lead: regular bugs carry Staging/production evidence, never a QA site).
T11a = new customer's first invoice fails with "System Failure" | after one more Export it is gone (sent). T11b = a second new customer fails the same way |
control: a customer already in QuickBooks, never listed. Run with PYTHONPATH=/tmp/pylib /usr/local/bin/python3."""
from compose_t9 import both
G = (21, 104, 60)
both('T11a-stg-first-send.png', 'Staging: the first QuickBooks send of a brand-new customer\'s invoice fails; pressing Export once more sends it',
     '../ev/stgqb1/out/Screenshot-3-unexported-1.png', '../ev/stgqb1/out/Screenshot-5-unexported-2.png',
     'S2-43653 (new customer): "An application error ... System Failure Error: {0}."', 'After one more "Export": S2-43653 is gone (sent)',
     ll='Staging, Reports > QB Unexported, right after Create Invoice', rl='Same report after pressing that row\'s "Export"', R2=G)
both('T11b-stg-control.png', 'Staging: it happens to every new customer, never to a customer already in QuickBooks',
     '../ev/stgqb2/out/Screenshot-3-unexported-1.png', '../ev/stgqb4/out/Screenshot-3-unexported-1.png',
     'Second new customer: S2-43654 fails the same way', 'Customer already in QuickBooks: S2-43656 never appears (sent first time)',
     ll='Staging, another brand-new customer', rl='Staging, control', R=(200, 35, 45), R2=G)
