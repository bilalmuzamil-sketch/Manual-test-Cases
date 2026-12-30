"""pics_passed_dba937e.py — the pictures of the Passed comments of 30 Dec 2026 on version v26.52.5-dba937e (SV-15335, 15337, 15338, 15339, 15340, 15346); panel/join/stack of pics.py. Run with /usr/bin/python3 in this folder."""
import glob, tempfile
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0])
O='/tmp/claude-0/tp/final/final1/out/'; g=lambda p: glob.glob(O+p)[0]; B=(540,140,3400,2000); D='passed-1230/'; T='Technician Production: '
C=(540,140,3400,1150); MSG=(535,505,1345,90,GREEN); TOAST=(2388,1822,820,170,GREEN); LINES=(1620,325,460,76,GREEN); EMPTY=(1670,850,570,170,GREEN); EMPTY1=(1670,785,570,170,GREEN)
def cover(f,rects):
    im=Image.open(f).convert('RGB'); d=ImageDraw.Draw(im); [d.rectangle(r,fill=(222,226,232)) for r in rects]; t=tempfile.mktemp('.png'); im.save(t); return t
one=lambda p,t,out: stack([p],t,D+out)
s=g('rtALL-2-142058/*10008840*/toast-11.png'); one(panel(cover(s,[(960,652,1500,692)]),(860,340,3400,2000),'The delete is refused with the required message. The confirmation is closed and Delete is greyed out.',GREEN,[(1975,1498,225,95,GREEN),(2388,1822,820,170,GREEN)]),'Staff: delete of a technician who just got clock time','15335-1.png')
one(panel(g('rt15337-0-143222/*10008815*/step-11.png'),C,'More than 4,000 work orders: the message stands once, above the empty table, with "Retry". No red message at the bottom right.',GREEN,[MSG]),T+'a report over the limit','15337-1.png')
R='rt15337-2-143222/*10008826*/'; join([panel(g(R+f'step-{n}.png'),B,h,GREEN,[MSG,TOAST]) for n,h in ((13,'"Download Summary (PDF)": the limit message, no file.'),(19,'"Download Expanded View (CSV)": the same message, no file.'))],T+'downloads of a report over the limit','passed-1230/15338-1.png')
V=glob.glob('/tmp/claude-0/tp/final/swtest/out/var28-143844/*/step-26.png')[0]
one(panel(V,B,'A labor rate without any work, over the limit: the download shows the limit message, not "Empty export".',GREEN,[(2470,325,460,76,GREEN),MSG,TOAST]),T+'the limit message comes first','15338-2.png')
R='rt15339-0-143710/*10008820*/'; join([panel(g(R+'extra-3.png'),C,'Lines "All lines": refused.',GREEN,[(1620,325,330,76,GREEN),MSG]),panel(g(R+'extra-4.png'),C,'Lines "Clocked lines only", same dates and locations: refused too.',GREEN,[LINES,MSG])],T+'the Lines filter does not change the count','passed-1230/15339-1.png')
one(panel(g('rtALL-0-142058/*10008821*/extra-1.png'),C,'No technician ticked, a year over the limit: "No record matches these filters". The filter keeps "No technicians".',GREEN,[(1980,325,460,76,GREEN),EMPTY]),T+'no technician ticked','15340-1.png')
one(panel(g('rtALL-1-142058/*10008822*/extra-1.png'),C,'No labor rate ticked, a year over the limit: "No record matches these filters".',GREEN,[(2480,325,460,76,GREEN),EMPTY]),T+'no labor rate ticked','15340-2.png')
W=(640,150,3400,1700); L=[(870,520,420,80),(870,845,420,80),(870,1165,420,85)]
one(panel('/tmp/claude-0/tp/sw/shared-1422/2-after.png',W,'After the delete: the two shared lines list only the other technician, the line with only the deleted technician reads "Unassigned", the last line is unchanged.',GREEN,[(*r,GREEN) for r in L]),'Work order S13755-21624: one technician deleted','15346-1.png')
