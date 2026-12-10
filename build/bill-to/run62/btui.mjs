// btui.mjs — 9 Dec 2026, Bill To run 62: browser on qb1 at 2x (DPR 2) for evidence. snap() saves Screenshot-N-<tag>.png plus the boxes of the
// elements a step is about (marks → annotate.py draws them green/red with a caption). One folder per test: ev/<item>/.
import { qaStart } from '../../credit-terms/run66/qalib.mjs'; import fs from 'fs';
process.env.QAFILE = process.env.BTQAFILE || '/tmp/qa-cookies/qb1-full.json'; /* 10 Dec: BTQAFILE=/tmp/qa-cookies/sv12289-full.json (+ CK=sv_sso_session,PHPSESSID,cf_clearance) runs on sv12289, the shop site the Customer Portal accepts (L0811) */ process.env.DPR = process.env.DPR || '2';
export async function ui() { const s = await qaStart('/tmp/claude-0/btui/'); const p = s.page; let dir = null, n = 0, marks = [];
  const norm = (t) => (t || '').replace(/\s+/g, ' ').trim();
  const test = (item, keep = false) => { dir = new URL(`./ev/${item}/`, import.meta.url).pathname; if (!keep) fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true }); n = 0; marks = []; }; // keep=true: a partial re-run must NOT wipe the test's earlier pictures (10 Dec 2026: s11p wiped 296762)
  const box = async (loc) => { try { const b = await loc.first().boundingBox({ timeout: 3000 }); return b ? [b.x * 2, b.y * 2, b.width * 2, b.height * 2].map(Math.round) : null; } catch { return null; } };
  // m: [{ loc | box, kind: 'good'|'bad', text }]
  const snap = async (tag, m = [], title = '') => { n++; const f = `${dir}Screenshot-${n}-${tag}.png`; await p.waitForTimeout(400);
    const mk = []; for (const x of m) { const b = x.box || (x.loc ? await box(x.loc) : null); if (b) mk.push({ b, kind: x.kind || 'good', text: x.text }); else mk.push({ b: null, kind: x.kind || 'good', text: x.text, missing: true }); }
    await p.screenshot({ path: f }); marks.push({ n, file: f, tag, title, marks: mk }); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); return n; };
  const custPage = async (id) => { await s.go(`/customers/${id}`); await p.waitForTimeout(2500); await ensureLoc(); };
  const card = () => p.locator('.q-card').filter({ hasText: 'Credit term' }).first();
  const dlg = () => p.locator('.q-dialog:visible').last();
  const menuItems = () => p.locator('.q-menu:visible .q-item').evaluateAll((es) => es.map((e) => e.innerText.replace(/\s+/g, ' ').trim()));
  // open a work order / part sale page; a job with no lines pops the 'New Line' window (existing behaviour) — close it
  // 10 Dec 2026: the shared Admin user's location can change under us (restart / another session) — then Fort Worth records do not open. Before each page,
  // read the location in the header and switch back to Fort Worth Fleet Center with the location menu if needed (p21_loc.mjs). WANT_LOC overrides.
  const WANT = process.env.WANT_LOC || 'Fort Worth Fleet Center'; const ensureLoc = async () => { const chip = p.locator('header').getByText(/South Dallas|Fort Worth|BT-S8/).first(); const t = (await chip.innerText().catch(() => '')).trim(); if (!t || WANT.startsWith(t.replace(/\.+$/, '')) ) return t;
    // 10 Dec 2026: a switch can silently miss (296739 b-sd) - read the chip back and retry up to 3 times
    for (let i = 0; i < 3; i++) { await chip.click().catch(() => {}); await p.waitForTimeout(1500); await p.locator('.q-menu:visible .q-item').filter({ hasText: 'Change Location' }).first().click().catch(() => {}); await p.waitForTimeout(1500);
      // the location submenu shortens long names ("South Dallas Service Cent..") — match the start of the name (p26_loc.mjs, 10 Dec 2026)
      await p.locator('.q-menu:visible').last().getByText(new RegExp('^\\s*' + WANT.slice(0, 12))).first().click().catch(() => {}); await p.waitForTimeout(6000);
      const now = (await p.locator('header').getByText(/South Dallas|Fort Worth|BT-S8/).first().innerText().catch(() => '')).trim(); console.log('location switch try', i + 1, t, '->', now);
      if (now && WANT.startsWith(now.replace(/\.+$/, ''))) return 'switched'; await p.keyboard.press('Escape').catch(() => {}); await p.reload().catch(() => {}); await p.waitForTimeout(4000); }
    throw new Error('location switch to ' + WANT + ' failed 3 times'); };
  const openJob = async (path) => { await s.go(path); await p.waitForTimeout(1500); if ((await ensureLoc()) === 'switched') await s.go(path); await p.waitForTimeout(2000); await p.waitForTimeout(3500); for (let i = 0; i < 2; i++) { const nl = p.locator('.q-dialog:visible').filter({ hasText: /New Line|New Part|Add Part/ }); if (await nl.count()) { await nl.locator('i, button').filter({ hasText: /^close$/ }).first().click().catch(() => {}); await p.waitForTimeout(1000); } } };
  const body = async () => norm(await p.locator('body').innerText().catch(() => ''));
  return { s, p, test, snap, box, custPage, openJob, card, dlg, menuItems, body, norm, close: s.close, dirOf: () => dir,
    // 10 Dec 2026 (section 16): a picture taken by ANOTHER browser (QuickBooks) joins this test's numbering — next() gives its number, push() records it
    // resume(item): carry on a test's EARLIER numbering (loads ev/<item>/marks.json; nothing is wiped) — for a run that stopped half way (10 Dec 2026)
    resume: (item) => { dir = new URL(`./ev/${item}/`, import.meta.url).pathname; fs.mkdirSync(dir, { recursive: true }); try { marks = JSON.parse(fs.readFileSync(dir + 'marks.json', 'utf8')); } catch { marks = []; } n = marks.reduce((m, x) => Math.max(m, x.n), 0); return n; },
    next: () => ++n, push: (m) => { marks.push(m); fs.writeFileSync(dir + 'marks.json', JSON.stringify(marks, null, 1)); } };
}
