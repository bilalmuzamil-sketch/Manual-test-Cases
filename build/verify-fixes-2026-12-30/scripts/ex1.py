import sys,json; sys.path.insert(0,'/tmp/coach/n'); from draw import *
def join(a,b,o):
    a,b=Image.open(a),Image.open(b); z=Image.new('RGB',(max(a.width,b.width),a.height+b.height+30),'white'); z.paste(a,(0,0)); z.paste(b,(0,a.height+30)); z.save(o); print(o,z.size)
G=GREEN; I={'ink':False}
shot('pb',(866,1090,1878,1516),'BEFORE: the list ends at part 200 of 210','Production (v26.52.5-725af6b), 30 Dec 2026: typed ZZ12410, scrolled down',[],[('last',1)],['1. Seal Ring 200 is the last row. Parts 201 to 210 never appear.'],'e1a.png','rv1a',RED)
shot('pa2',(866,950,1878,1438),'AFTER: the list goes on to part 210','QA site (v26.52.5-60c5775), 30 Dec 2026: the same search, scrolled down',[],[('last',2)],['2. Seal Ring 210 is reached without changing the search.'],'e1b.png','rv1b',G)
join('e1a.png','e1b.png','sv12410-before-after.png')
