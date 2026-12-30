"""pics_limit.py — the composed pictures of the four "more than 4,000 work orders" defects of 30 Dec 2026; uses panel/join of pics.py without re-making its pictures. Run with /usr/bin/python3 in this folder. Technician names are covered."""
import glob, os, tempfile
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0])
O='/tmp/claude-0/tp/final/final1/out/'; g=lambda p: glob.glob(O+p)[0]; B=(540,140,3400,2000)
def cover(f,rects):
    im=Image.open(f).convert('RGB'); d=ImageDraw.Draw(im); [d.rectangle(r,fill=(222,226,232)) for r in rects]; t=tempfile.mktemp('.png'); im.save(t); return t
MSG=(1590,745,720,310,RED); TOAST=(2390,1788,820,206,RED); CHIP=(570,325,585,76,GREEN)
if __name__=='__main__':
    join([panel(g('limF-025706/*10008815*/step-11.png'),B,'More than 4,000 work orders: the message stands inside the empty table, without "Retry", and a second time as a red message at the bottom right.',RED,[MSG,TOAST]),
          panel('/tmp/claude-0/tp/off-1-lost.png',B,'The same report when the connection is lost: the message stands above the table, with "Retry". The PRD asks for the same place here.',GREEN,[(545,435,935,80,GREEN)])],'Technician Production: the message when a report is refused','limit-message/limit-message.png')
    join([panel(g('limF-025706/*10008826*/step-13.png'),B,'"Summary PDF" clicked while the report covers more than 4,000 work orders: the message is "Empty export".',RED,[CHIP,(2390,1862,820,122,RED)])],'Technician Production: download of a report over the limit','limit-downloads/empty-export.png')
    rows=[(645,625+int(k*95.9),1040,625+int(k*95.9)+52) for k in range(14)]
    join([panel(g('limG-031321/*10008820*/extra-3.png'),B,'Lines "All lines": the report is refused.',GREEN,[CHIP,(1620,325,330,76,GREEN),MSG[:4]+(GREEN,)]),
          panel(cover(g('limG-031321/*10008820*/extra-4.png'),rows),B,'Same dates and locations, Lines "Clocked lines only": the report loads.',RED,[CHIP,(1620,325,460,76,RED),(555,600,2790,1390,RED)])],'Technician Production: the same work orders, only the Lines filter differs','limit-clocked/clocked-lines-only.png')
    join([panel(g('limG-031321/*10008821*/extra-2.png'),B,'January to March 2026, no technician ticked: "No record matches these filters". This is right.',GREEN,[(1905,325,420,76,GREEN)]),
          panel(g('limG-031321/*10008821*/extra-1.png'),B,'A year with more than 4,000 work orders, no technician ticked: the limit message, and the Technician filter reads "All technicians".',RED,[(1980,325,460,76,RED),MSG])],'Technician Production: no technician ticked','limit-empty/no-technician-ticked.png')
