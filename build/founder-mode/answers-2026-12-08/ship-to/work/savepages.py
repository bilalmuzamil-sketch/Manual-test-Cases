import json,sys,difflib
TR='/root/.claude/projects/-home-user-Manual-test-Cases/06e6c85d-c9b5-5e70-a786-f21cb2d333a2/tool-results/'
def load(p):
    raw=open(p).read()
    d=json.loads(raw)
    if isinstance(d,list): d=json.loads(d[0]['text'])
    elif 'text' in d and isinstance(d.get('text'),str): d=json.loads(d['text'])
    return d
for p,out_dir,pid,old in [(TR+'toolu_01DQpEKj5kBZrD51f3TfWWGA.json','ship-to/sources','1044676610','ship-to/sources/CONFLUENCE-1044676610-v23-read-2026-12-07.md'),
                    (TR+'mcp-Atlassian_MCP-getConfluenceContent-1796736026248-5rri4d.txt','bill-to/sources','1003585538','bill-to/sources/CONFLUENCE-1003585538-v26-read-2026-12-08.md')]:
    d=load(p); data=d.get('data',d)
    meta={k:v for k,v in data.items() if k!='body'}
    print(json.dumps(meta)[:1500])
    body=data['body']['value']
    print(pid,len(body),body.count('\n'))

import subprocess
d=load(TR+'toolu_01DQpEKj5kBZrD51f3TfWWGA.json')['data']; b=d['body']['value']
hdr=("# Ship To (PRD) — Confluence page 1044676610, verbatim copy\n\n- Title: Ship To\n- Version: 24\n"
     "- Last modified: 2026-12-08T13:07:31.754Z by Chris Ward\n- Version message: Dipesh tech plan questions: credit rows, toasts, same name\n"
     "- Created: 2026-11-27T15:53:32.051Z\n- Read: 2026-12-08 via Atlassian MCP getConfluenceContent (detail=full, markdown); body below unaltered.\n\n---\n\n")
open('ship-to/sources/CONFLUENCE-1044676610-v24-read-2026-12-08.md','w').write(hdr+b+('' if b.endswith('\n') else '\n'))
d=load(TR+'mcp-Atlassian_MCP-getConfluenceContent-1796736026248-5rri4d.txt')['data']; b=d['body']['value']
hdr=('<!-- Confluence page 1003585538 "Bill To" | version 27 | last modified 2026-12-08T13:12:12.061Z | author Chris Ward | version message "Bilal QA 29-30: D8 order, internal payer refusal" | read 2026-12-08 via Atlassian MCP getConfluenceContent (markdown, full) | body below is verbatim -->\n\n')
open('bill-to/sources/CONFLUENCE-1003585538-v27-read-2026-12-08.md','w').write(hdr+b+('' if b.endswith('\n') else '\n'))
