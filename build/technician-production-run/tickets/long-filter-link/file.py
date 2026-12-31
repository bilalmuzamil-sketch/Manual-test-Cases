"""file.py — the Story Defect "reload or copied link shows an error page with about 330 filter choices unticked" (31 Dec 2026, test 10008599), with the question to the Product Owner whether it needs a fix"""
import os, sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/..'); from lib import *
PRD='https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1042710552'; ST='https://sv13755.qa.shopview.com/reports/technician-production'; JB='https://shopview.atlassian.net/browse/'
CHRIS={'type':'mention','attrs':{'id':'712020:aa00b8d6-a71f-4259-8919-82a304227c20','text':'@Chris Ward'}}
def doc(fig): return {'type':'doc','version':1,'content':[HD('Description'),
 {'type':'paragraph','content':[B('Question first: '),CHRIS,T(', can a customer have about 330 labor rates, or 330 technicians in one report? Please confirm if we need to fix this. Nikola, please wait for this answer before you start.')]},
 P(B('What the PRD requires:'),' every filter value is part of the page link, so a shared link opens the same view.'),
 P(B('What happens instead:'),' when about 330 choices of a filter are ',B('unticked'),', the page address gets too long. Reloading the page or opening its link shows a technical error page instead of ShopView.'),
 P('For example:'),UL(LI(P('The test site lists 336 labor rates. Only one is ticked. The report itself loads and is right.')),LI(P('After F5 the browser shows "RequestHeaderSectionTooLarge". The same happens with the link in a new tab.')),LI(P('The Technician filter keeps its unticked names in the address the same way.'))),
 P(B('How likely it is:'),' 258 of these labor rates were made by our tests, the company itself has 76. In a small shop the same steps work. ',A('SV-15044',JB+'SV-15044'),' already raised this limit from about 110 to about 330.'),
 HD('Steps to Reproduce'),OL(LI(P('Sign in as Admin and open ',B('Reports'),' > ',B('Technician Production'),'.')),LI(P('Click the ',B('Labor Rate'),' chip.'),UL(LI(P('The list holds more than 330 labor rates, see the number beside ',B('Select all'),'.')))),LI(P('Click ',B('Clear selection'),', tick ',B('No labor rate'),' and press Escape.'),UL(LI(P('The report loads.')))),LI(P('Press F5.'))),
 P(B('Actual Result:'),' an error page, "Your request header section exceeds the maximum allowed size."'),P(B('Expected Result:'),' the report opens again with the same filters.'),
 HD('Screenshots')]+([fig] if fig else [])+[HD('Environment'),P('Test site: ',A(ST,ST),' (build v26.52.5-2880c9f), locations TP S5 and TP Quiet 1, seen 31 Dec 2026 (4 of 4).'),P('The report is not on Staging or Production yet.'),
 HD('Sources'),UL(LI(P(B('Technician Production Report PRD, version 49, S5-R21'),' (',A('Confluence page 1042710552',PRD),', read 31 Dec 2026): ',I('"Every filter value is part of the page link, so a shared link opens the same view, except as S5-N2, S5-N6 and S5-E2 say."')))),
 HD('Test case'),P(A('https://tms.shopview.com/cases/10008599','https://tms.shopview.com/cases/10008599'))]}
if __name__=='__main__': file(H,doc,'error-page.png','Story Defect',parent='SV-13758',relates=('SV-15044',))
