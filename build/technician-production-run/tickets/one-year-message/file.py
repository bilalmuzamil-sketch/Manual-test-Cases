"""file.py — the Story Defect "no message that the date range is over one year" (31 Dec 2026, test 10006387)"""
import os, sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/..'); from lib import *
PRD='https://shopview.atlassian.net/wiki/spaces/~712020aa00b8d6a71f4259891982a304227c20/pages/1042710552'; ST='https://sv13755.qa.shopview.com/reports/technician-production'; L=ST+'?dateRange=custom&dateRange=2025-01-01&dateRange=2026-01-02'
def doc(fig): return {'type':'doc','version':1,'content':[HD('Description'),
 P(B('What the PRD requires:'),' a period over 366 days is refused with the message ',B('"Date range cannot be over one year."')),
 P(B('What happens instead:'),' the period is refused, but the reason is not shown. The page only says ',B('"Something went wrong loading this report. Please try again."')),
 P('For example:'),UL(LI(P('Someone opens a link to the report for January 1, 2025 to January 2, 2026 (367 days).')),LI(P('The table stays empty and the page asks to try again. Retry gives the same, because the period is still too long.')),LI(P('Nothing on the page says that the period is the problem.'))),
 P('The message was there on 29 December (build v26.52.5-472a6b0), as a red message at the bottom right. It is gone since the change for ',A('SV-15337','https://shopview.atlassian.net/browse/SV-15337'),' (more than 4,000 work orders), which stopped the red message for every refused load of this report.'),
 HD('Steps to Reproduce'),OL(LI(P('Sign in as Admin and open ',B('Reports'),' > ',B('Technician Production'),'.')),LI(P('In the ',B('Date'),' chip pick January 1, 2025 to January 1, 2026 and click ',B('Apply'),'.'),UL(LI(P('This is 366 days; the report loads.')))),LI(P('In the address bar change the end date in the link to 2026-01-02 and press Enter.'),UL(LI(P('Or open this link: ',A(L,L)))))),
 P(B('Actual Result:'),' only "Something went wrong loading this report. Please try again."'),P(B('Expected Result:'),' the message "Date range cannot be over one year."'),
 HD('Screenshots')]+([fig] if fig else [])+[HD('Environment'),P('Test site: ',A(ST,ST),' (build v26.52.5-42a1b5e, site files of 30 Dec 2026, 21:27 UTC), seen 31 Dec 2026 at three locations (5 of 5).'),P('The report is not on Staging or Production yet.'),
 HD('Sources'),UL(LI(P(B('Technician Production Report PRD, version 49, S9-N2'),' (',A('Confluence page 1042710552',PRD),', read 31 Dec 2026): ',I('"A date range over 366 days (S5-R4) is refused with "Date range cannot be over one year.""')))),
 HD('Test case'),P(A('https://tms.shopview.com/cases/10006387','https://tms.shopview.com/cases/10006387'))]}
if __name__=='__main__': file(H,doc,'no-reason.png','Story Defect',parent='SV-13762')
