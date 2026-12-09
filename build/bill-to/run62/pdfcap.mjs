// pdfcap.mjs — 9 Dec 2026, Bill To run 62: capture the PDF that a work order's Finance-tab print icon opens (headless Chromium shows only
// "Preparing preview…" in the new tab, so the PDF bytes are taken from the popup's network responses and rendered with pdftoppm).
// Usage: node pdfcap.mjs <outdir> <woId> [<woId> …]  → <outdir>/<woId>.pdf + <outdir>/<woId>-1.png (page 1, 144 dpi) + <outdir>/<woId>.txt (pdftotext)
import { ui } from './btui.mjs'; import fs from 'fs'; import { execFileSync } from 'child_process';
const [out, ...ids] = process.argv.slice(2); fs.mkdirSync(out, { recursive: true }); const u = await ui(); const { p } = u; const res = {};
for (const id of ids) {
  try {
    await u.openJob(`/workorders/${id}`); await p.waitForTimeout(1500); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000);
    let buf = null; const grab = (r) => { if ((r.headers()['content-type'] || '').includes('pdf')) r.body().then((b) => { buf = b; }).catch(() => {}); };
    p.context().on('response', grab);
    const pop = p.context().waitForEvent('page', { timeout: 15000 }).catch(() => null);
    await p.locator('main i, main button').filter({ hasText: /^print$/ }).first().click(); const np = await pop;
    for (let t = 0; t < 40 && !buf; t++) await p.waitForTimeout(500);
    p.context().off('response', grab); if (np) await np.close().catch(() => {});
    if (!buf) { res[id] = 'no pdf response'; continue; }
    fs.writeFileSync(`${out}/${id}.pdf`, buf); execFileSync('pdftoppm', ['-r', '144', '-png', '-f', '1', '-l', '1', '-singlefile', `${out}/${id}.pdf`, `${out}/${id}-1`]);
    execFileSync('pdftotext', ['-layout', `${out}/${id}.pdf`, `${out}/${id}.txt`]); res[id] = 'ok ' + buf.length;
  } catch (e) { res[id] = String(e).slice(0, 300); }
}
console.log(JSON.stringify(res)); await u.close?.(); process.exit(0);
