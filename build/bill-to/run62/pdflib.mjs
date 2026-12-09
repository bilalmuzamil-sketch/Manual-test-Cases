// pdflib.mjs — 9 Dec 2026, Bill To run 62 section 8: open a work order or part sale on its Finance tab (picture = step "the Finance tab shows …"),
// click the print icon and take the PDF that the new tab loads (headless Chromium only shows "Preparing preview…", so the bytes come from the
// network response), render page 1 (and 2 for a batch) with pdftoppm and keep pdftotext's text. Same document the tester's print icon opens.
import fs from 'fs'; import { execFileSync } from 'child_process';
export function PDF(u) {
  const { p } = u;
  const grabNext = async (click) => { let buf = null, url = null; const h = (r) => { if ((r.headers()['content-type'] || '').includes('pdf')) { url = r.url(); r.body().then((b) => { buf = b; }).catch(() => {}); } };
    p.context().on('response', h); const pop = p.context().waitForEvent('page', { timeout: 15000 }).catch(() => null); await click(); const np = await pop;
    for (let t = 0; t < 60 && !buf; t++) await p.waitForTimeout(500); p.context().off('response', h); if (np) await np.close().catch(() => {}); return { buf, url }; };
  const render = (buf, base, pages = 1) => { fs.writeFileSync(base + '.pdf', buf); const out = []; for (let n = 1; n <= pages; n++) { try { execFileSync('pdftoppm', ['-r', '144', '-png', '-f', String(n), '-l', String(n), '-singlefile', base + '.pdf', `${base}-p${n}`]); out.push(`${base}-p${n}.png`); } catch { break; } }
    execFileSync('pdftotext', ['-layout', base + '.pdf', base + '.txt']); return { pdf: base + '.pdf', pngs: out, text: fs.readFileSync(base + '.txt', 'utf8') }; };
  // open the job's Finance tab; ps = part sale
  const finance = async (id, ps = false) => { await u.openJob(ps ? `/parts/part-sale/${id}/finance` : `/workorders/${id}`); await p.waitForTimeout(1500);
    if (!ps || !/finance/.test(p.url())) { await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); } await p.waitForTimeout(5000); };
  const print = async (base, pages = 1) => { const { buf, url } = await grabNext(() => p.locator('main i, main button').filter({ hasText: /^print$/ }).first().click()); if (!buf) return { err: 'no pdf response' }; return { url: url.replace(/https:\/\/[^/]+/, ''), ...render(buf, base, pages) }; };
  return { finance, print, grabNext, render };
}
