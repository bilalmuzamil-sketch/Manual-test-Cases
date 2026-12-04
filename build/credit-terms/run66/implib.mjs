// implib.mjs — 4 Dec 2026, run 66: Settings → Imports (Contacts / Vendors) through the screen, the way a tester does it:
// pick the CSV with the upload button → "Submit file" (shows the preview table) → "Import Contacts"/"Import Vendors" → read what the page says.
// The page's own buttons: "Download Template", "Submit file" (CSS-capitalised "Submit File"), then "Clear File" and "Import <kind>".
import fs from 'fs';
export const CONTACT_COLS = ['company_name', 'address_1', 'address_2', 'city', 'state_or_province', 'postal_code', 'credit_terms', 'credit_limit', 'ibs', 'telephone', 'email', 'first_name', 'last_name', 'contact_telephone', 'mobile'];
export const csvOf = (cols, rows) => [cols.join(','), ...rows.map((r) => cols.map((c) => { const v = r[c] ?? ''; return /[",\n]/.test(String(v)) ? `"${String(v).replace(/"/g, '""')}"` : v; }).join(','))].join('\n') + '\n';
export function IMP(s, OUT) { const p = s.page;
  const toasts = []; setInterval(async () => { try { for (const t of await p.evaluate(() => [...document.querySelectorAll('.q-notification')].map((x) => x.innerText.replace(/\s+/g, ' ').trim()))) if (!toasts.includes(t)) toasts.push(t); } catch {} }, 150);
  const run = async (kind, csv, tag) => { const route = kind === 'vendors' ? 'vendors-import' : 'contacts-import'; const f = `${OUT}/${tag}.csv`; fs.writeFileSync(f, csv); toasts.length = 0; const o = { file: f };
    await p.goto(`https://${s.HOST}/administration/${route}`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000);
    await p.locator('input[type=file]').first().setInputFiles(f); await p.waitForTimeout(2500);
    await p.locator('button, .q-btn').filter({ hasText: /submit/i }).first().click({ timeout: 15000 }); await p.waitForTimeout(4000);
    o.preview = await p.locator('main table tr').evaluateAll((trs) => trs.map((tr) => [...tr.querySelectorAll('th,td')].map((c) => c.innerText.replace(/\s+/g, ' ').trim())));
    o.picPreview = await s.shot(tag + '-preview');
    const imp = p.locator('button, .q-btn').filter({ hasText: /^\s*Import /i }).first(); o.importBtn = (await imp.innerText().catch(() => '')).trim();
    await imp.click({ timeout: 15000 }); await p.waitForTimeout(3000);
    const dlg = p.locator('.q-dialog:visible'); if (await dlg.count()) { o.dialog = (await dlg.last().innerText()).replace(/\s+/g, ' ').slice(0, 600); o.picDialog = await s.shot(tag + '-dialog'); const ok = dlg.last().locator('button').filter({ hasText: /import|confirm|yes|ok|continue/i }).last(); if (await ok.count()) { await ok.click(); await p.waitForTimeout(3000); } }
    for (let i = 0; i < 12; i++) { await p.waitForTimeout(2500); const t = (await p.locator('main').innerText()).replace(/\s+/g, ' '); if (/success|imported|complete|finished|error|failed|refused|rows?/i.test(t.slice(0, 400)) || toasts.length) break; }
    o.after = (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 900); o.picAfter = await s.shot(tag + '-after'); o.toasts = [...toasts]; return o; };
  return { run, toasts };
}
