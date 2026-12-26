// rules29.ts — 10008145 "Pressing Enter in the Ship To list keeps the address already chosen" (26 Dec 2026): which row the keyboard is on (Quasar's focused row) is read from the open list, and Enter is really pressed
import * as H from './st.js'; import { X, custom, toasts, watchToasts } from './engine.js';
const { expect } = H; const norm = H.norm;
const rows = (x: X) => x.page.locator('.q-menu:visible .q-item').evaluateAll((l: any[]) => l.map((e) => ({ t: e.innerText.replace(/\s+/g, ' ').trim(), on: e.classList.contains('q-manual-focusable--focused') || e === document.activeElement, bg: getComputedStyle(e).backgroundColor })));
custom['10008145'] = { pre: { 5: async () => {} },
  step: { 3: async (x) => { await x.page.waitForTimeout(800); },
    5: async (x) => { await expect.poll(async () => (await rows(x)).filter((r) => /Yard/.test(r.t)).length, { timeout: 20000 }).toBe(3); await x.page.mouse.move(5, 400); await x.page.waitForTimeout(1200); x.vars.rows = await rows(x); },
    6: async (x) => { await watchToasts(x).catch(() => {}); x.vars.put = []; x.page.on('request', (r: any) => { if (/^(PUT|PATCH|POST)$/.test(r.method()) && /ship|work-?order|customer/i.test(r.url())) x.vars.put.push(r.method() + ' ' + new URL(r.url()).pathname); }); await x.page.keyboard.press('Enter'); await x.page.waitForTimeout(4000); } },
  exp: { '5.1': async (x) => { const r = x.vars.rows as any[]; const k = r.find((y) => /Kelowna Yard/.test(y.t)); expect(k.on, 'Kelowna Yard is the highlighted row: ' + JSON.stringify(r)).toBe(true); expect(k.t).toMatch(/check/); return JSON.stringify(r); },
    '5.2': async (x) => { const r = x.vars.rows as any[]; expect(r.find((y) => /Calgary Yard/.test(y.t)).on).toBe(false); return 'Calgary Yard not highlighted'; },
    '6.2': async (x) => { const t = await toasts(x); expect(t.filter((y) => /tax changed/i.test(y.s))).toEqual([]); return 'messages: ' + JSON.stringify(t.map((y) => norm(y.s))) + ' · saved calls: ' + JSON.stringify(x.vars.put); } } };
