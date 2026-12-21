import sys,json; sys.path.insert(0,'/home/user/Manual-test-Cases/build/testing-tools')
from annotate_exact import Shot, crop_snap, header, frame, vstack, caption_band, RED, BLU
EV='/home/user/Manual-test-Cases/build/billto-regression-watch-2026-12-21/ev/'
panels=[]
for tag,title,sub in [('prod-S1-2070','PRODUCTION  app.shopview.com  build v26.50.3-108db2b','Work order S1-2070, part 0022 credited (credit $189.00) - 21 Dec 2026'),
                      ('stg-S2-43575','STAGING  app.staging.shopview.com  build v26.50.3-f7114a1','Work order S2-43575, one $40 part credited (CM-4817, $42.00) - 21 Dec 2026')]:
    s=Shot(EV+tag+'-item4.png',marks_json=EV+tag+'-item4.json')
    s.box('row',n=1,color=BLU); s.box('linetot',n=2,color=RED); s.box('parts',n=3,color=RED); s.box('total',n=4,color=RED)
    s.render(); s.review(EV+tag+'-item4_review')
    m=json.load(open(EV+tag+'-item4.json'))
    c=crop_snap(s,(1180,m['row'][1]-120,2700,m['total'][3]+60))
    panels.append(header(frame(c),title,sub,(40,40,40)))
out=vstack(panels)
out=caption_band(out,[('1 = the only part the invoice still lists after the other part was credited.',False,(25,25,25)),('2, 3, 4 = Line total, Parts and Total still include the credited part (unchanged from when the invoice was created).',False,(25,25,25)),('Same on Production and Staging, so this is NOT new in the Bill To release.',True,(25,25,25))])
out.save(EV+'item4-credited-part-prod-vs-staging.png'); print(out.size)
