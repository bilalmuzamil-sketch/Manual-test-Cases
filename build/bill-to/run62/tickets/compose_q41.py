"""compose_q41.py — 10 Dec 2026, Bill To defect for the Product Owner's question 41: the invoiced work order's long Bill To on hover (QA site, red) beside the
same hover on a work order that is not invoiced (QA site control, green: the full name shows). Output T8-locked-long-name.png. Run with PYTHONPATH=/tmp/pylib."""
import compose_q40 as c
c.side('T8-locked-long-name.png', 'Invoiced work order: hovering the long Bill To name shows only "Invoiced. Reverse the invoice…", never the full name',
       '../ev/370914/out/Screenshot-3-tooltip.png', '../ev/370914/out/Screenshot-5-control-hover.png',
       'Invoiced (locked): only the message, the full name never shows', 'Not invoiced: the same hover shows the full name', ql='QA site: invoiced work order S12289-20183', dl='QA site: a work order that is not invoiced (control)')
