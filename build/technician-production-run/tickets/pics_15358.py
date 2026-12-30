"""pics_15358.py — pictures of the Passed comment of SV-15358 (30 Dec 2026): error page at the first reload, menu without the report, report back after 15 minutes. Run with /usr/bin/python3 in this folder."""
import glob, os
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); O='/tmp/claude-0/tp/final/final1/out/'; g=lambda p: glob.glob(O+p,recursive=True)[0]; T='Technician Production, TP-S0-8 Organization: '
stack([panel(g('sw803-154635/**/step-6.png'),(0,0,3400,1300),'The report was open, ShopView turned it off, the page was reloaded once: the error page shows at once.',GREEN,[(1120,960,1140,260,GREEN)])],T+'turned off','passed-1230/15358-1.png')
stack([panel(g('sw803-154635/**/step-8.png'),(0,0,3400,1300),'The Reports menu after that: Technician Production is not in it.',GREEN,[(60,345,440,500,GREEN)])],T+'turned off','passed-1230/15358-2.png')
f=glob.glob(O+'sw809-154623/**/step-8.png',recursive=True)
if f: stack([panel(f[0],(0,0,3400,1100),'Turned on again, opened after 15 minutes: the report shows the same row and the same figures as before.',GREEN,[(560,330,2800,320,GREEN)])],T+'turned on again','passed-1230/15358-3.png')
