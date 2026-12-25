// rules25.ts — 25 Dec 2026, Rule 174: rules for the wording proposed after newcomers read every Ship To test (run70/edit_1225c.py): opening the Ship To list again after a save, opening the Finance tab before printing.
import * as H from './st.js'; import { S, X, find, first } from './engine.js'; import { tabTo } from './rules05.js';
const top = (r: RegExp, f: (x: X, m: RegExpMatchArray, n: number) => Promise<unknown>) => first.S.unshift([r, f]);
const base = async (x: X, t: string, n: number) => { const g = find(S, t); if (!g) throw new Error('no rule for: ' + t); await g.f(x, g.m, n); };
top(/^(Click .*), then click the ["“]Ship To["”] field to see its list\.$/, async (x, m, n) => { await base(x, m[1] + '.', n); await x.page.waitForTimeout(1200); await H.openList(x.page); });
top(/^Click the ["“]Ship To["”] field if its list is closed, then click ["“]Add Address["”] in the list\.$/, async (x) => { await H.clickAdd(x.page); });
top(/^Open the Finance tab and click the print icon \(["“]Print["”]\); the PDF opens in a new tab\.$/, async (x, _m, n) => { if (!/finance/.test(x.page.url())) await tabTo(x, /^\s*Finance/); await base(x, 'Click the print icon ("Print") on the Finance tab; the PDF opens in a new tab.', n); });
top(/^Click the bin icon on the row of (["“][^"”]+["”]), if it can be clicked\.$/, async (x, m, n) => { await base(x, `Try to delete ${m[1]}.`, n); });
