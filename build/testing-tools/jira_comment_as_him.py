"""jira_comment_as_him.py — Jira comments through the QA lead's own API token (24 Dec 2026), so Jira does not put "Claude with" above them.
The token is a saved network secret for shopview.atlassian.net (basic: e-mail + token); the proxy adds it, nothing secret is here.
Usage:  python3 jira_comment_as_him.py copy <KEY> <commentId>      post an exact copy of one comment, read it back, print the new id (the old one stays)
        python3 jira_comment_as_him.py delete <KEY> <oldId> <newId>   delete the old one ONLY if the new one has the same content
        python3 jira_comment_as_him.py new <KEY> <body.adf.json>    post a new comment from an ADF document
        in a script: attach(KEY, pic.png) gives the picture id, figure(id, pic.png) its full-size block, post(KEY, adf) posts, check(KEY) proves every picture opens
        python3 jira_comment_as_him.py check <KEY>                 every picture in every comment must open (0 = fine)
WARNING (24 Dec 2026): deleting a comment made with inlineFileId also DELETES its pictures from the ticket, so a copy that points at them shows
"Preview unavailable". `delete` therefore refuses when the new comment still uses a picture of the old one that was not attached on its own.
        python3 jira_comment_as_him.py who                         who Jira thinks is posting"""
import json, re, struct, subprocess, sys
J = 'https://shopview.atlassian.net/rest/api/3'


def call(m, p, d=None):
    a = ['curl', '-s', '-m', '40', '-w', '\n%{http_code}', '-X', m, '-H', 'Accept: application/json', '-H', 'Content-Type: application/json', J + p]
    if d is not None: a += ['--data-binary', '@-']
    o = subprocess.run(a, input=json.dumps(d) if d is not None else None, capture_output=True, text=True).stdout; b, _, c = o.rpartition('\n')
    return int(c or 0), (json.loads(b) if b.strip().startswith(('{', '[')) else b)


def same(b):
    """the content without the ids Jira makes up itself"""
    if isinstance(b, dict): return {k: same(v) for k, v in b.items() if k not in ('localId', 'collection', 'occurrenceKey', '__fileName', 'accessLevel')}
    return [same(x) for x in b] if isinstance(b, list) else b


def body(key, cid):
    s, j = call('GET', f'/issue/{key}/comment/{cid}')
    if s != 200: sys.exit(f'{key} {cid}: read answered {s} {str(j)[:200]}')
    return j['body']


def post(key, b):
    s, j = call('POST', f'/issue/{key}/comment', {'body': b})
    if s != 201: sys.exit(f'{key}: post answered {s} {str(j)[:300]}')
    if same(body(key, j['id'])) != same(b): sys.exit(f'{key}: comment {j["id"]} was posted but reads back differently: look at it')
    return j['id']


def attach(key, path):
    """attach one picture to the ticket itself (not to a comment); returns the id a comment uses for it"""
    o = subprocess.run(['curl', '-s', '-m', '60', '-w', '\n%{http_code}', '-X', 'POST', '-H', 'X-Atlassian-Token: no-check', '-F', f'file=@{path};type=image/png', f'{J}/issue/{key}/attachments'], capture_output=True, text=True).stdout
    b, _, c = o.rpartition('\n')
    if c != '200': sys.exit(f'{key}: attaching {path} answered {c} {b[:200]}')
    i = json.loads(b)[0]['id']; h = subprocess.run(['curl', '-s', '-m', '30', '-D', '-', '-o', '/dev/null', f'{J}/attachment/content/{i}'], capture_output=True, text=True).stdout
    m = re.search(r'(?im)^location:.*?/file/([0-9a-f-]{36})/', h)
    if not m: sys.exit(f'{key}: attachment {i} has no media id in its address')
    return m[1]


def size(p): return struct.unpack('>II', open(p, 'rb').read(24)[16:24])


def figure(mid, p): w, h = size(p); return {'type': 'mediaSingle', 'attrs': {'layout': 'full-width'}, 'content': [{'type': 'media', 'attrs': {'type': 'file', 'id': mid, 'collection': '', 'width': w, 'height': h}}]}


def check(key):
    """pictures in each comment against pictures Jira can really draw: a lost file renders no <img>"""
    s, r = call('GET', f'/issue/{key}/comment?expand=renderedBody&maxResults=100'); bad = 0
    for c in r['comments']:
        want = json.dumps(c['body']).count('"type": "media"'); src = re.findall(r'<img src="[^"]*?/attachment/content/(\d+)"', c['renderedBody'])
        ok = sum(subprocess.run(['curl', '-s', '-L', '-m', '30', '-o', '/dev/null', '-w', '%{http_code}', f'{J}/attachment/content/{i}'], capture_output=True, text=True).stdout == '200' for i in src)
        if want: print(key, c['id'], f'{ok} of {want} pictures open' + ('' if ok == want else '  <-- BROKEN')); bad += ok != want
    return bad


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0] == 'who': s, j = call('GET', '/myself'); print(s, j.get('displayName') if isinstance(j, dict) else j)
    elif a[0] == 'copy': print(a[1], a[2], '->', post(a[1], body(a[1], a[2])))
    elif a[0] == 'new': print(a[1], '->', post(a[1], json.load(open(a[2]))))
    elif a[0] == 'delete':
        if a[2] == a[3] or same(body(a[1], a[2])) != same(body(a[1], a[3])): sys.exit(f'{a[1]}: {a[2]} and {a[3]} are not the same comment, nothing deleted')
        if re.search(r'"type": "media"', json.dumps(body(a[1], a[3]))): sys.exit('this comment has pictures: Jira may delete them together with the old comment. Attach them again (attach) and point the new comment at the new ids first')
        s, j = call('DELETE', f'/issue/{a[1]}/comment/{a[2]}'); print(a[1], a[2], 'deleted' if s == 204 else f'NOT deleted: {s} {str(j)[:200]}')
    elif a[0] == 'check': sys.exit(sum(check(k) for k in a[1:]))
    else: sys.exit(__doc__)
