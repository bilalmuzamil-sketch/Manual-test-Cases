"""pics_loc.py — the picture of the "only 100 locations" task of 30 Dec 2026: Production (my own test company with 102 locations), Settings beside the Location filter of a report. Run with /usr/bin/python3 in this folder."""
exec(open('pics.py').read().split("\nG='")[0])
if __name__=='__main__':
    P='/tmp/claude-0/tp/prodloc-'
    join([panel(P+'settings.png',(520,130,3400,1960),'Settings, Locations: "ZZAUTOTEST Location 087" is there.',GREEN,[(575,1815,2760,80,GREEN)]),
          panel(P+'filter-search.png',(520,130,3400,1960),'The Location filter of a report, same user: "087" gives "No results".',RED,[(1880,315,690,285,RED)])],'Production: a company with 102 locations, signed in as its administrator','locations-100/only-100-locations.png')
