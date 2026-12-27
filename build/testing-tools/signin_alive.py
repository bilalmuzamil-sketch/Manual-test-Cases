#!/usr/bin/env python3
"""signin_alive.py [site …] — is a saved sign-in still alive? Asks each site for its list of quick sign-in users with the saved cookie (staging, sv13755, …; opens no session, disturbs nobody) and prints ALIVE / ENDED / the answer, never the cookie. Exit 1 when one has ended: tell the QA lead at once with the address (Rule 138)."""
import sys, urllib.request, urllib.error
bad = 0
for s in sys.argv[1:] or ['staging', 'sv13755']:
    k = open(f'/tmp/qa-cookies/{s}-sso.txt').read().strip().split('=', 1)[-1]; h = 'https://api.staging.shopview.com' if s == 'staging' else f'https://{s}api.qa.shopview.com'
    try: c = urllib.request.urlopen(urllib.request.Request(h + '/api/quick-login/users', headers={'Accept': 'application/json', 'Cookie': 'sv_sso_session=' + k, 'User-Agent': 'Mozilla/5.0'}), timeout=20).status
    except urllib.error.HTTPError as e: c = e.code
    except Exception as e: c = str(e)[:100]
    a = {200: 'ALIVE', 401: 'ENDED — ask for a new sign-in'}.get(c, 'no clear answer (asleep?)'); bad |= c == 401; print(f'{s}: {a} ({c})')
sys.exit(int(bad))
