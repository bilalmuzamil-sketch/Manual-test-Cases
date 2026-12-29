#!/bin/bash
# PO and Receiving: PRD version, newest comments, replies under Ammar's comment of 28 Dec, SV-14295. Read only.
J(){ curl -s -m 25 -u dummy:dummy "https://shopview.atlassian.net/$1"; }
p=943128585
J "wiki/api/v2/pages/$p" | python3 -c "import sys,json;d=json.load(sys.stdin);print('PRD version',d['version']['number'])"
J "wiki/rest/api/content/search?cql=type=comment%20and%20container=$p%20order%20by%20created%20desc&limit=3&expand=history" | python3 -c "import sys,json;d=json.load(sys.stdin);print('newest comments',[(c['id'],c['history']['createdDate']) for c in d['results']])"
J "wiki/api/v2/footer-comments/1105920184/children?limit=50" | python3 -c "import sys,json;d=json.load(sys.stdin);print('replies under 1105920184',[c['id'] for c in d['results']])"
J "rest/api/3/issue/SV-14295?fields=status,assignee,fixVersions,updated,comment" | python3 -c "import sys,json;d=json.load(sys.stdin);f=d['fields'];print(d['key'],f['status']['name'],(f['assignee'] or {}).get('displayName'),[v['name'] for v in f['fixVersions']],f['updated'],'comments',f['comment']['total'])"
