import json,re,html,sys
S=json.load(open('/home/user/Manual-test-Cases/build/founder-mode/ship-to/answers-50-51-2026-12-23/tms-live.json')); C={c['id']:c for c in S['cases']}; I={i['case_id']:i for i in S['items']}
p=lambda h:re.sub(r'\s*\n\s*','\n',re.sub(r'<[^>]+>','\n',html.unescape(h or ''))).strip()
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):
        c=C[i]; print(f"##### C{i} v{c['version_no']} sec{c['section_id']} st={I[i]['current_status']} res={bool(I[i]['latest_result'])} upd={c['updated_at'][:16]}\n{c['title']}\n[P] {p(c['preconditions'])}\n[S] {p(c['steps'])}\n[E] {p(c['expected'])}\n")
