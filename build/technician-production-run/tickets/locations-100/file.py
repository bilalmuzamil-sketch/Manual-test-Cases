"""file.py — the TASK "a company with more than 100 locations sees only 100 of them" (30 Dec 2026; the QA lead: a task, tag Chris, say that Production has it too, ask fix or obsolete). Not a defect: no assignee, no post in the defects thread. `--go` creates it."""
import os, sys, json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/..'); from lib import *
CH=lambda:{'type':'mention','attrs':{'id':'712020:aa00b8d6-a71f-4259-8919-82a304227c20','text':'@Chris Ward'}}
TITLE='Locations - An Administrator of a Company With More Than 100 Locations Sees Only 100 of Them'; PIC='only-100-locations.png'; PR='https://app.shopview.com/administration/locations'; QA='https://sv13755.qa.shopview.com/reports'
def doc(fig): return {'type':'doc','version':1,'content':[HD('Description'),
 P('An administrator of a company with more than 100 locations gets only 100 of them in the app. The other locations are saved and stand in ',B('Settings'),' > ',B('Locations'),', but the filters of the reports do not offer them. Nothing tells the user that locations are left out.'),
 P('For example, in a company with 102 locations:'),UL(LI(P('Two locations are missing in the ',B('Location'),' filter of the reports. A search for their name gives "No results".')),LI(P('The list ',B('Change Location'),' in the profile menu is filled from the same 100 locations.')),LI(P('Which locations are left out is by chance. A new location can push out an old one that was there yesterday.')),LI(P('When the administrator works at a location that drops out, the new Technician Production report does not load there. It says "Unknown location".'))),
 P(B('It is the same on Production.'),' It is not caused by Technician Production.'),
 HD('Steps to Reproduce'),OL(LI(P('Sign in as the administrator of a company with more than 100 locations.')),LI(P('Click your initials at the top right > ',B('Settings'),' > ',B('Locations'),' and write down the names.')),LI(P('Click ',B('Reports'),' > ',B('Sales By Customer'),' and open the ',B('Location'),' filter.')),LI(P('Search for each of the names.'),UL(LI(P('Every location after the first 100 the app loads gives "No results".'))))),
 P(B('Actual Result:'),' only 100 locations are offered.'),P(B('Expected Result:'),' to be decided. I would expect every location of the company, or a message that the list is not complete.'),
 HD('Screenshots')]+([fig] if fig else [])+[HD('Environment'),UL(LI(P('Production: ',A(PR,PR),' (build v26.52.5-725af6b), a test company made for this check with 102 locations, seen 30 Dec 2026.')),LI(P('Test site: ',A(QA,QA),' (build v26.52.5-6d91f64), 112 locations, seen 30 Dec 2026.'))),
 HD('Sources'),P('No requirement names a highest number of locations. In the code the list stops at 100 rows (WorkplaceFetcher, COLLECTION_MAX_RESULT).'),
 HD('Question'),P(CH(),' could you please confirm if this is worth fixing, or if we should mark it as obsolete? I have not checked if a customer has more than 100 locations. Thank you!')]}
if __name__=='__main__':
    f=H+'/filed.json'
    if '--go' not in sys.argv: print(TITLE); sys.exit()
    if os.path.exists(f): sys.exit('already filed: '+open(f).read())
    s,j=J.call('POST','/issue',{'fields':{'project':{'key':'SV'},'issuetype':{'name':'Task'},'priority':{'name':'Medium'},'summary':TITLE,'description':doc(None),'customfield_10153':{'value':'Platform Features'}}}); assert s==201,(s,j); k=j['key']; json.dump({'key':k},open(f,'w')); print(k)
    mid=J.attach(k,H+'/'+PIC); print('picture',J.call('PUT',f'/issue/{k}',{'fields':{'description':doc(J.figure(mid,H+'/'+PIC))}})[0])
    s,j=J.call('GET',f'/issue/{k}?expand=renderedFields'); x=j['fields']; print(x['summary'],'|',x['issuetype']['name'],x['status']['name'],x['priority']['name'],'assignee',(x['assignee'] or {}).get('displayName'),'pictures in text',j['renderedFields']['description'].count('<img'),'mention',j['renderedFields']['description'].count('user-hover'))
