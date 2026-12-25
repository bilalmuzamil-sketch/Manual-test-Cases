"""wording_sheet.py — makes the spreadsheet for the QA lead that shows every proposed Ship To wording change, before and after (edit_1225c.py). Usage: python3 wording_sheet.py <out.xlsx>"""
import collections, json, sys, os
from openpyxl import Workbook; from openpyxl.styles import Font, Alignment, PatternFill
H = os.path.dirname(os.path.abspath(__file__)); g = {'__file__': f'{H}/edit_1225c.py', '__name__': 'm'}; out = sys.argv[1]; sys.argv = ['x']; exec(compile(open(g['__file__']).read(), 'c', 'exec'), g); C, F = g['C'], g['F']; P = json.load(open(f'{H}/edits-1225/proposed-c.json'))
W = Workbook(); s = W.active; s.title = 'Every change'; s.append(['Test', 'Title', 'What was missing', 'Where', 'Text now', 'Text after the change'])
WH = {'preconditions': 'Preconditions', 'expected': 'Expected result'}
for i in sorted(F):
    if i not in P: continue
    for fm, k, a, b in F[i]: s.append([f'C{i}', C[i]['title'], fm, WH.get(k, 'Step ' + k[4:] if k.startswith('step') and k != 'steps' else 'Names in the whole test' if k.startswith('ALL') else 'Steps'), a, b]); s.cell(s.max_row, 1).hyperlink = f'https://tms.shopview.com/cases/{i}'; s.cell(s.max_row, 1).font = Font(name='Arial', size=10, color='0563C1', underline='single')
for c, w in zip('ABCDEF', (13, 45, 24, 18, 60, 75)): s.column_dimensions[c].width = w
for r in s.iter_rows():
    for c in r:
        c.alignment = Alignment(wrap_text=True, vertical='top')
        if c.column > 1 or c.row == 1: c.font = Font(name='Arial', size=10, bold=c.row == 1)
        if c.row == 1: c.fill = PatternFill('solid', fgColor='D9E2F3')
s.freeze_panes = 'A2'; s.auto_filter.ref = s.dimensions; W.save(out); print(s.max_row - 1, 'rows', len({r[0].value for r in s.iter_rows(min_row=2)}), 'tests')
