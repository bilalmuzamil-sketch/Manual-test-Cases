"""Write a PO question as questions-2026-12-21/seed/qNNN.json (schema of q111) and append it to PO-QUESTIONS-ALL-2026-12-21.md before
"## Appendix A" (format of questions 112-113). Local files only: nothing is written to the live claude.ai question page."""
import json, os
H = os.path.dirname(os.path.abspath(__file__)); SUITE = os.path.abspath(H + '/../..')
SEED = SUITE + '/questions-2026-12-21/seed'; MD = SUITE + '/PO-QUESTIONS-ALL-2026-12-21.md'

def add_question(n, story, title, stem, options, context, where, held, added_line, pictures=None):
    assert sum(1 for o in options if o['rec']) == 1
    f = os.path.join(SEED, 'q%03d.json' % n); assert not os.path.exists(f), f
    q = {'area': 'PO and Receiving', 'story': story, 'title': title, 'stem': stem,
         'options': [{'k': o['k'], 't': o['t'], 'rec': o['rec'], 'why': o.get('why', '') if o['rec'] else ''} for o in options],
         'context': context, 'where': where, 'waiting': len(held), 'n': n, 'pictures': pictures or [], 'held_cases': held}
    json.dump(q, open(f, 'w'), indent=1, ensure_ascii=False)
    md = open(MD, encoding='utf-8').read()
    assert ('## Question %d —' % n) not in md
    lines = ['## Question %d — %s' % (n, title), '', '- ' + added_line, '- PRD ids: ' + where,
             '- Held cases: ' + (', '.join(held) if held else 'none'), '', context, '', 'Possible answers:']
    for o in options:
        lines.append('- %s) %s%s' % (o['k'], o['t'], ('  (Recommended: %s)' % o['why']) if o['rec'] else ''))
    block = '\n'.join(lines) + '\n\n---\n\n'
    i = md.index('## Appendix A'); md = md[:i] + block + md[i:]
    open(MD, 'w', encoding='utf-8').write(md)
    return q
