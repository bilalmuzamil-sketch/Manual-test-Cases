import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import Shot, crop_snap, header, frame, hstack, vstack, caption_band, RED, GRN
EV='/home/user/Manual-test-Cases/build/tp-regression-watch-2026-12-22/ev/'
for env,color,title,line in [('stg',RED,'STAGING  app.staging.shopview.com  build v26.50.3-b388dda  (work order S2-48441, 22 Dec 2026)','Staging: the dialog shows Sell Price $4.04 for cost 1.005, but the saved part is $4.00.'),
                            ('prod',GRN,'PRODUCTION  app.shopview.com  build v26.50.3-108db2b  (work order S1-2072, 22 Dec 2026)','Production: the dialog shows Sell Price $9.09 for cost 1.005, and the saved part is $9.09.')]:
    b=Shot(EV+env+'-5-before-save.png',marks_json=EV+env+'-5-before-save.json'); b.box('cost',n=1,color=color); b.box('sell',n=2,color=color); b.render(); b.review(EV+env+'-5-before_review')
    m=json.load(open(EV+env+'-5-before-save.json'))['dlg']; bc=crop_snap(b,(m[0]+12,m[1]+12,m[2]-12,m[3]-12))
    a=Shot(EV+env+'-5-after-save.png',marks_json=EV+env+'-5-after-save.json'); a.box('row',n=3,color=color); a.render(); a.review(EV+env+'-5-after_review')
    r=json.load(open(EV+env+'-5-after-save.json'))['row']; ac=crop_snap(a,(r[0]-80,r[1]-60,r[2]+30,r[3]+60))
    out=vstack([header(frame(bc),'1. Before Save Part: New Part Request dialog','',(40,40,40)),header(frame(ac),'2. After Save Part: the part on the Lines tab','',(40,40,40))])
    out=header(out,title,'',(25,25,25))
    out=caption_band(out,[('1 = Cost typed as 1.005, 2 = Sell Price the dialog shows, 3 = the saved part (Sell Price and Total).',False,(25,25,25)),(line,True,(25,25,25))])
    out.save(EV+f'{env}-5-three-decimal-cost.png'); print(env,out.size)
