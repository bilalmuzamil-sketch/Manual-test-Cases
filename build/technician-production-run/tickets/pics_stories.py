"""pics_stories.py — pictures of the Passed comment of the story SV-13757 (how a line is credited), 31 Dec 2026: sharing, money, minus amounts, deleting a technician. Run with /usr/bin/python3 in this folder."""
import glob, json, os
from PIL import Image, ImageDraw
exec(open('pics.py').read().split("\nG='")[0]); R='/tmp/claude-0/tp/final/s4s11/out/'
def st(i,s): return max((os.path.dirname(x) for x in glob.glob(R+f'*/*{i}*/result.json') if not json.load(open(x)).get('stopped')),key=os.path.getmtime)+f'/step-{s}.png'
H=Image.open(st('10006245',4)).size[1]; y=lambda v:int(v/519*H); print('tall',H,y(370),y(408))
t='Technician Production, how a line is credited: '
stack([panel(st('10006244',4),(500,430,3400,970),'Clocked 2.00 and 1.00 hours on one line: hours, labor and parts are shared 2 to 1.',GREEN,[(560,560,2800,380,GREEN)]),
 panel(st('10006245',4),(500,y(372),3400,y(405)),'Nobody clocked, two technicians on the line: half each, with the tag "Not clocked".',GREEN,[(560,y(375),2800,y(402)-y(375),GREEN)]),
 panel(st('10006246',3),(500,430,3400,845),'Nobody clocked and nobody on the line: the line stands under Unassigned.',GREEN,[(560,540,2800,290,GREEN)])],t+'who gets the line','passed-1231/13757-1.png')
stack([panel(st('10006258',4),(500,1090,3400,1400),'A $40.00 discount on a part of line A: Parts Invoiced of line A reads $260.00, of line B $100.00.',GREEN,[(560,1115,2800,265,GREEN)]),
 panel(st('10006262',8),(500,430,3400,730),'Technician Production, Invoiced: Labor $250.00, Parts $125.00.',GREEN,[(560,640,2800,80,GREEN)]),
 panel(st('10006262',3),(500,320,3400,620),'Sales By Customer, same day and location: Labor $250.00, Parts $125.00.',GREEN,[(560,510,2800,100,GREEN)]),
 panel(st('10006244',4),(500,1615,3400,1825),'A returned part of -$17.61, shared 2 to 1: -$11.74 and -$5.87.',GREEN,[(560,1625,2800,185,GREEN)])],t+'money','passed-1231/13757-2.png')
stack([panel(st('10008829',7),(850,1380,2800,1720),'A technician with finished work: Delete is greyed out and says why.',GREEN,[(1515,1592,1190,100,GREEN),(1970,1503,240,80,GREEN)]),
 panel(st('10008841',12),(500,430,3400,735),'A technician was taken off the line and deleted: the one who is left gets the whole line.',GREEN,[(560,540,2800,180,GREEN)])],t+'deleting a technician','passed-1231/13757-3.png')
