// btui.mjs — 9 Dec 2026, Bill To run 62: browser on qb1 at 2x (DPR 2) for evidence. snap() saves Screenshot-N-<tag>.png plus the boxes of the
// elements a step is about (marks → annotate.py draws them green/red with a caption). One folder per test: ev/<item>/.
import { qaStart } from '../../credit-terms/run66/qalib.mjs'; import fs from 'fs';
process.env.QAFILE = '/tmp/qa-cookies/qb1-full.json'; process.env.DPR = process.env.DPR || '2';
export async function ui() { const s = await qaStart('/tmp/claude-0/btui/'); const p = s.page; let dir = null, n = 0, marks = [];
  const norm = (t) => (t || '').replace(/\s+/g, ' ').trim();
  const test = (item) => { dir = new URL(`./ev/${item}/`, import.meta.url).pathname; fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); n = 0; marks = []; };
  const box = async (loc) => { try { const b = await loc.first().boundingBox({ timeout: 3000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
  // m: [{ loc | box, kind: 'good'|'bad', text }]
  const snap = async (tag, m = [], title = '') => { n++; const f = `${dir}Screenshot-${n}-${tag}.png`; await p.waitForTimeout(400);
    const mk = []; for (const x of m) { const b = x.box || (x.loc ? await box(x.loc) : null); if (b) mk.push({ b, kind: x.kind || 'good', text: x.text }); else mk.push({ b: null, kind: x.kind || 'good', text: x.text, missing: true }); }
    await p.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); return n; };
  const custPage = async (id) => { await s.go(`/customers/${id}`); await p.waitForTimeout(2500); };
  const card = () => p.locator('.q-card').filter({ hasText: 'Credit term' }).first();
  const dlg = () => p.locator('.q-dialog:visible').last();
  const menuItems = () => p.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
  const body = async () => norm(await p.locator('body').innerText().catch(() => ''));
  return { s, p, test, snap, box, custPage, card, dlg, menuItems, body, norm, close: s.close, dirOf: () => dir };
}
