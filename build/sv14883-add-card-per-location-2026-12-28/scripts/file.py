import json,subprocess
U='https://shopview.atlassian.net/rest/api/'; c=lambda *a:subprocess.run(['curl','-s','-m','60',*a],capture_output=True,text=True).stdout
D="""Found while testing [SV-14883|https://shopview.atlassian.net/browse/SV-14883]

h3. Summary
On the customer portal's *Payment Methods* page, a customer who is refused when adding a card may never see why. The red message shows at the top of the page, but the button they clicked is lower down. On a small laptop or a phone the message is out of view, so nothing seems to happen.
*Where it happens:* reproduced on staging. I couldn't try it on production, because our test shop there can't take card payments. The SV-14883 fix didn't cause it.

h3. Steps to reproduce
Use [staging.portal.shopview.com|https://staging.portal.shopview.com], shop *ZZAUTOTEST SV12577 US Shop*. Ask me for the test logins.
# Sign in as the shop. Check that the location at the bottom left is *ZZ US California*.
# In the left menu, click *Settings: Payments*, then open *Payment Method Settings*. Untick *Accept Credit/Debit Cards* and click *Save*.
# In a private window, make the page about 650 pixels high (a 1366 x 768 laptop) or use a phone. Sign in as the customer *Pia UsOne*, who has 5 saved cards.
# In the left menu, click *Payment Methods*. Scroll down to *ZZ US California* and click the blue *Add Payment Method* button under it.
# No message is in view. Scroll to the top of the page: the red message is there.
# When you're done, tick *Accept Credit/Debit Cards* again and save.

!message-out-of-sight.png|width=1200,height=407!
_1: the button to click. 2: the message, only seen after scrolling up._

h3. Expected behaviour
The customer sees the message without scrolling, for example next to the button they clicked. No written requirement covers this, so the exact fix is for [~accountid:712020:1f21c3b6-c183-4d46-9561-7b79f0e197ab] and [~accountid:712020:aa00b8d6-a71f-4259-8919-82a304227c20] to decide.

h3. Current behaviour
The same customer with the same 5 cards, tried twice at each size:
||Page size||Message in view after the click?||
|1366 x 650 (small laptop)|No|
|390 x 664 (phone)|No|
|1440 x 700|Yes|
|1440 x 800 and larger|Yes|
With more saved cards or more locations the page gets longer, so it also happens on taller screens. With 7 cards the message was out of view at 1440 x 760.

*Where it is in the code:* [PaymentMethods.vue|https://github.com/ShopView/shopview-portal/blob/1d00cc850cb956cabc7174d07d45bfd1645bd566/resources/js/pages/Payments/PaymentMethods.vue#LAAA-LBBB] shows the message once, above all the cards. PR #595 (SV-14883) didn't change this file.

*Tested on:* 28 December 2026, staging, Chromium.
"""
import re
src=subprocess.run(['git','-C','/home/user/shopview-portal','show','1d00cc850cb956cabc7174d07d45bfd1645bd566:resources/js/pages/Payments/PaymentMethods.vue'],capture_output=True,text=True).stdout.split('\n'); n=next(i for i,x in enumerate(src,1) if 'v-if="addError"' in x); D=D.replace('LAAA',f'L{n}').replace('LBBB',f'L{n+2}'); print(n,src[n-1].strip()[:60])
assert 'PaymentMethods.vue' not in subprocess.run(['git','-C','/home/user/shopview-portal','diff','--name-only','9722c910','1d00cc85'],capture_output=True,text=True).stdout
r=json.loads(c('-X','POST','-H','Content-Type: application/json','-d',json.dumps({'fields':{'project':{'key':'SV'},'issuetype':{'name':'Bug'},'priority':{'name':'Medium'},'summary':'Customer Portal: refused card message shows out of sight on Payment Methods','customfield_10153':{'id':'10130'},'description':D.replace('!message-out-of-sight.png|width=1200,height=407!','')}}),U+'2/issue')); print(r); k=r['key']
c('-X','POST','-H','X-Atlassian-Token: no-check','-F','file=@message-out-of-sight.png',U+f'3/issue/{k}/attachments')
print(subprocess.run(['curl','-s','-w','%{http_code}','-X','PUT','-H','Content-Type: application/json','-d',json.dumps({'fields':{'description':D}}),U+f'2/issue/{k}'],capture_output=True,text=True).stdout)
print(subprocess.run(['curl','-s','-w','link %{http_code}','-X','POST','-H','Content-Type: application/json','-d',json.dumps({'type':{'name':'Relates'},'inwardIssue':{'key':k},'outwardIssue':{'key':'SV-14883'}}),U+'2/issueLink'],capture_output=True,text=True).stdout)
f=json.loads(c(U+f'3/issue/{k}'))['fields']; s=json.dumps(f['description']); print(f['status']['name'],f['priority']['name'],f['customfield_10153'],[ (l.get('inwardIssue')or l.get('outwardIssue'))['key'] for l in f['issuelinks']],'images',re.findall(r'"type": "file", "id"|"id": "[0-9a-f-]{36}", "alt"',s)[:2],s.count('"media"'),'mentions',s.count('"mention"'),f['reporter']['displayName'])
