#!/usr/bin/python3
"""look_dashboard.py — see a status page (Dashboard type artifact) as the QA lead sees it, with its real data, BEFORE he is told it is ready.
28 Dec 2026: a status page stood empty for hours because its data files were stored with kind "asset"; my own drawing with stand-in data could not show that.
Before: 1) ArtifactData list of the collections "files", "datasets" (and "dash") of the page with out_dir=<dump>; 2) the emulator set up (skill artifact-emulator, step 1: bootstrap.py)
and the type's files (mcp emulator_type_files -> type_files.py) — folder in --type.
Usage: look_dashboard.py --dump <dump> --csv <folder with the data files> --type <typeFiles folder> [--dark] [--phone] -> pictures + every text that says a source did not load. Exit 1 when a source has a wrong kind, its file is missing, or the page says so."""
import argparse, csv, glob, json, os, re, subprocess, sys, tempfile
a = argparse.ArgumentParser(); [a.add_argument(x, required=x != '--contract', default='0.2.67') for x in ('--dump', '--csv', '--type', '--contract')]; a.add_argument('--dark', action='store_true'); a.add_argument('--phone', action='store_true'); a.add_argument('--out', default='/tmp/claude-0/look'); a = a.parse_args()
W = '/opt/frame-emulator/run'; T = tempfile.mkdtemp(dir=W); os.chmod(T, 0o755); U = f'{T}/up'; os.mkdir(U); os.chmod(U, 0o755); os.makedirs(a.out, exist_ok=True); db = {}; bad = []
for f in glob.glob(f'{a.dump}/*/*.json'):
    c = os.path.basename(os.path.dirname(f)); i = os.path.basename(f)[:-5]; d = json.load(open(f)); db[f'{c}/{i}'] = d.get('data', d) if isinstance(d.get('data'), dict) else d
for k, d in db.items():
    if not k.startswith('datasets/'): continue
    s = d.get('source', {}); u = s.get('url', '')
    if s.get('kind') not in ('file', 'call', 'query', 'store'): bad.append(f'{k}: kind "{s.get("kind")}" is not read by the page (must be "file")')
    if not isinstance(d.get('updated'), dict): bad.append(f'{k}: updated must be {{at, by}}')
    p = f'{a.csv}/{s.get("name")}'
    if s.get('kind') == 'file':
        if not os.path.exists(p): bad.append(f'{k}: {p} not there')
        else:  # the emulator takes no .csv upload, so the same rows go in as JSON (cells as text, empty ones null: as the page reads a CSV)
            q = f'{U}/{u.split("/")[-1]}.json'; json.dump([{x: v or None for x, v in r.items()} for r in csv.DictReader(open(p, newline=''))], open(q, 'w')); os.chmod(q, 0o644); s['format'] = 'json'
json.dump(db, open(f'{T}/db.json', 'w')); os.chmod(f'{T}/db.json', 0o644)
c = json.loads(subprocess.run(['/usr/bin/python3', '-I', '/mnt/skills/examples/artifact-emulator/scripts/bootstrap.py'], capture_output=True, text=True).stdout.strip().split('\n')[-1])
S = subprocess.Popen([c['command'], 'serve', a.type, '--shell-dir', c['shellDir'], '--runtime-dir', c['runtimeDir'], '--contract', a.contract, '--caps-from-meta', '--db', f'{T}/db.json', '--uploads', U], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
JS = r'''const {chromium}=require('playwright');(async()=>{const r=JSON.parse(process.argv[1]),o=process.argv[2],dark=process.argv[3]=='1',ph=process.argv[4]=='1';const b=await chromium.connectOverCDP(r.cdp);const p=await b.contexts()[0].newPage();await p.setViewportSize(ph?{width:400,height:2600}:{width:1280,height:3000});if(dark)await p.emulateMedia({colorScheme:'dark'});
const er=[];p.on('pageerror',e=>er.push(String(e).slice(0,300)));await p.goto(r.shellUrl+(dark?(r.shellUrl.includes('?')?'&':'?')+'m=dark':''));await p.waitForTimeout(9000);const f=p.frames().find(x=>x.url().startsWith(r.contentOrigin+'/_f/'));const t=f?await f.evaluate(()=>document.body.innerText):'';await p.screenshot({path:o+'/page.png'});console.log(JSON.stringify({errors:er,text:t}));process.exit(0)})()'''
try:
    r = S.stdout.readline(); o = subprocess.run(['node', '-e', JS, r, a.out, str(int(a.dark)), str(int(a.phone))], capture_output=True, text=True, timeout=120)
    if not o.stdout: print(o.stderr[-1500:]); sys.exit(1)
    j = json.loads(o.stdout); t = j['text']; bad += [m for m in re.findall(r"[^\n]*(?:didn.t load|couldn.t load|Nothing to load|Could not load|not loaded)[^\n]*", t, re.I)]
    print('text', len(t), 'errors', j['errors']); print(re.sub(r'\n+', ' | ', t)[:2500]); print('picture', f'{a.out}/page.png'); print('WRONG:' if bad else 'OK', *bad, sep='\n  ')
finally: S.terminate(); S.wait(10)
sys.exit(1 if bad else 0)
