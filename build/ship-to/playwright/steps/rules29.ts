// rules29.ts — 10008145 "Pressing Enter in the Ship To list keeps the address already chosen" (26 Dec 2026): which row the keyboard is on (Quasar's focused row) is read from the open list, and Enter is really pressed
import * as H from './st.js'; import { X, custom, toasts, watchToasts } from './engine.js';
const { expect } = H; const norm = H.norm;
const rows = (x: X) => x.page.locator('.q-menu:visible .q-item').evaluateAll((l: any[]) => l.map((e) => ({ t: e.innerText.replace(/\s+/g, ' ').trim(), on: e.classList.contains('q-manual-focusable--focused') || e === document.activeElement, bg: getComputedStyle(e).backgroundColor })));
custom['10008145'] = { pre: { 5: async () => {} },
  step: { 3: async (x) => { await x.page.waitForTimeout(800); },
    5: async (x) => { await expect.poll(async () => (await rows(x)).filter((r) => /Yard/.test(r.t)).length, { timeout: 20000 }).toBe(3); await x.page.mouse.move(5, 400); await x.page.waitForTimeout(1200); x.vars.rows = await rows(x); },
    6: async (x) => { await watchToasts(x.page).catch(() => {}); x.vars.put = []; x.page.on('request', (r: any) => { if (/^(PUT|PATCH|POST)$/.test(r.method()) && /ship|work-?order|customer/i.test(r.url())) x.vars.put.push(r.method() + ' ' + new URL(r.url()).pathname); }); await x.page.keyboard.press('Enter'); await x.page.waitForTimeout(4000); } },
  exp: { '5.1': async (x) => { const r = x.vars.rows as any[]; const k = r.find((y) => /Kelowna Yard/.test(y.t)); expect(k.on, 'Kelowna Yard is the highlighted row: ' + JSON.stringify(r)).toBe(true); expect(k.t).toMatch(/check/); return JSON.stringify(r); },
    '5.2': async (x) => { const r = x.vars.rows as any[]; expect(r.find((y) => /Calgary Yard/.test(y.t)).on).toBe(false); return 'Calgary Yard not highlighted'; },
    '6.2': async (x) => { const t = await toasts(x); expect(t.filter((y) => /tax changed/i.test(y.s))).toEqual([]); return 'messages: ' + JSON.stringify(t.map((y) => norm(y.s))) + ' · saved calls: ' + JSON.stringify(x.vars.put); } } };
// 26 Dec 2026, the nine reworded tests (his order: no hard-coded values): typed values come from "(for example …)", results name what was typed
import { first } from './engine.js';
first.S.unshift([/^Type a [^"“]*? in (Address 1|ZIP\/Postal Code) \(for example ["“]([^"”]+)["”]\)\.$/, async (x: X, m: RegExpMatchArray) => { await H.type(x.page, m[1] === 'Address 1' ? 'a1' : 'pc', m[2]); x.vars['typed ' + m[1]] = m[2]; }] as any);
first.E.unshift([/^ZIP\/Postal Code reads the code you typed\.$/, async (x: X) => { const v = await H.af(x.page, 'pc').inputValue(); expect(v).toBe(x.vars['typed ZIP/Postal Code']); return 'ZIP/Postal Code: ' + v; }] as any);
// 10005867 looks at the estimate ON SCREEN: the older layout must be on before step 1 (rules11 switches it on only when a PDF is opened)
import { legacyOn } from './rules11.js';
first.P.unshift([/^Open the attached pictures st-p04-wo-pick-2-new\.png/, async (x: X) => { if (x.c.id === '10005867') await legacyOn(x); }] as any);
