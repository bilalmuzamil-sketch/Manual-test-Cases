import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import Shot, crop_snap, header, frame, hstack, vstack, caption_band, RED, GRN
EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev/'
def app(tag,color):
    s=Shot(EV+tag+'-app.png',marks_json=EV+tag+'-app.json'); s.box('tax',n=1,color=color); s.box('total',n=2,color=color); s.render(); s.review(EV+tag+'-app_review')
    m=json.load(open(EV+tag+'-app.json'))['card']; return crop_snap(s,(m[0]-10,m[1]-10,m[2]+70,m[3]+10))
def portal(tag,color):
    s=Shot(EV+tag+'-portal.png',marks_json=EV+tag+'-portal.json'); s.box('tax',n=1,color=color); s.box('total',n=2,color=color); s.render(); s.review(EV+tag+'-portal_review')
    m=json.load(open(EV+tag+'-portal.json')); return crop_snap(s,(m['sum'][0]-20,m['sum'][1]-30,m['sum'][2]+70,m['total'][3]+60))
for env,tag,color,title,sub,line in [
  ('stg','stg-S2-48445',RED,'STAGING  app.staging.shopview.com  build v26.50.3-b388dda','Work order S2-48445 - 22 Dec 2026','Staging: the app says tax $3.77 / Total $104.83, the customer portal says $3.76 / $104.82 (1 cent apart).'),
  ('prod','prod-S1-2082',GRN,'PRODUCTION  app.shopview.com  build v26.50.3-108db2b','Work order S1-2082, same line, single 5% tax - 22 Dec 2026','Production: the app and the customer portal both say tax $3.71 / Total $103.72.')]:
    a=header(frame(app(tag,color)),'App - work order Financial Info','',(40,40,40)); p=header(frame(portal(tag,color)),'Customer portal - approval Price Summary','',(40,40,40))
    out=header(hstack([a,p]),title,sub,(25,25,25))
    out=caption_band(out,[('1 = tax, 2 = Total.',False,(25,25,25)),(line,True,(25,25,25))])
    out.save(EV+f'{env}-app-vs-portal.png'); print(env,out.size)
