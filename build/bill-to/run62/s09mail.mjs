// s09mail.mjs — 10 Dec 2026, Bill To run 62 section 9, the two "email arrives" tests 296742 and 296743, unblocked: the inboxes are PLUS-ADDRESSES of the QA
// lead's own mailbox (base address read from /tmp/claude-0/mailbase, chmod 600 — NEVER written to the repo: facts show it as "<qa-lead>"), read afterwards
// with the Gmail connector. Prep: the payer's contacts get those addresses (contacts/change, as Edit Contact sends it), work order BT-S9-4 gets a note with
// "BT-S9-4 photo.jpg" marked For Customer (note/create + note/add-attachments with for_customer[]=1, as the Notes tab sends it). Then the send window is
// driven ON SCREEN. Screenshots show the address, so they go to TMS only and are NOT committed (ev/<item>/mail-*.png is git-ignored by not adding it).
// Records seed09.json (S9-3, S9-4). Usage: [ONLY=296742|296743] node s09mail.mjs
import { session, API } from './btapi.mjs'; import { ui } from './btui.mjs'; import fs from 'fs';
const BASE = fs.readFileSync('/tmp/claude-0/mailbase', 'utf8').trim(); const [LOC, DOM] = BASE.split('@'); const plus = (t) => `${LOC}+${t}@${DOM}`; const mask = (x) => JSON.parse(JSON.stringify(x).split(LOC).join('<qa-lead>'));
const ONLY = (process.env.ONLY || '').split(',').filter(Boolean); const run = (i) => !ONLY.length || ONLY.includes(String(i)); const S = JSON.parse(fs.readFileSync('seed09.json'));
const a = await session(); const TAG = 'bt' + new Date().toISOString().slice(11, 16).replace(':', ''); const ADDR = { bella: plus(TAG + 'bella'), zack: plus(TAG + 'zack'), x42: plus(TAG + 'x42'), x43: plus(TAG + 'x43') };
const facts = { 296742: { tag: TAG }, 296743: { tag: TAG } }; const F = (i, k, v) => { facts[i][k] = v; fs.writeFileSync(`ev/${i}/facts-mail.json`, JSON.stringify(mask(facts[i]), null, 1)); };
fs.mkdirSync('ev/296742', { recursive: true });
// ---- prep ------------------------------------------------------------------------------------------------------------------------------------------------
async function setEmail(cust, name, email) { const L = await a.call(`/api/customers/${S[cust].id}/contacts?per_page=100`); const rows = L.j?.data?.contacts || L.j?.data?.collection || L.j?.data || [];
  const row = rows.find((r) => `${r.first_name} ${r.last_name}` === name || r.name === name); if (!row) throw new Error('contact not found ' + name + ' ' + JSON.stringify(L.j).slice(0, 200));
  const ch = await a.call('/api/contacts/change', { ...row, contact_id: row.id, company_id: S[cust].id, email, department: row.department ?? null }); return { status: ch.status, err: ch.status >= 300 ? JSON.stringify(ch.j).slice(0, 300) : undefined }; }
if (run(296742)) { F(296742, 'prep_bella', await setEmail('BT-S9-4 Payer', 'Bella Baker BT-S9-4', ADDR.bella)); F(296742, 'prep_zack', await setEmail('BT-S9-4 Payer', 'Zack Young BT-S9-4', ADDR.zack));
  if (!S['S9-4'].photo) { const n = await a.call('/api/note/create', { type: 'work_order', reference_id: S['S9-4'].id, content: 'BT-S9-4 photo (For Customer)', customer_visible: false }); const nid = n.j?.data?.id || n.j?.data?.note_id;
    const fd = new FormData(); fd.append('note_id', nid); fd.append('attachments[]', new Blob([fs.readFileSync('/tmp/claude-0/BT-S9-4 photo.jpg')], { type: 'image/jpeg' }), 'BT-S9-4 photo.jpg'); fd.append('for_customer[]', '1');
    const up = await fetch(`https://${API}/api/note/add-attachments`, { method: 'POST', headers: { Cookie: a.cookie, Accept: 'application/json', Origin: 'https://qb1.qa.shopview.com' }, body: fd }); const uj = await up.json().catch(() => ({}));
    F(296742, 'prep_photo', { note: n.status, note_id: nid, upload: up.status, body: JSON.stringify(uj).slice(0, 300) }); if (up.status < 300) { S['S9-4'].photo = nid; fs.writeFileSync('seed09.json', JSON.stringify(S, null, 1)); } } }
// ---- on screen -----------------------------------------------------------------------------------------------------------------------------------------
const u = await ui(); const { p, snap, norm } = u; const dlg = () => p.locator('.q-dialog:visible').last();
const fin = async (k) => { await u.openJob(`/workorders/${S[k].id}`); await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(5000); return norm((await p.locator('main').innerText()).slice(0, 300)); };
const openSend = async () => { await p.locator('button:visible').filter({ hasText: /^\s*email\s*$/ }).first().click(); await p.waitForTimeout(4000); const d = dlg();
  return { text: norm(await d.innerText()).slice(0, 1200), boxes: await d.locator('.q-checkbox').evaluateAll((es) => es.map((e) => ({ t: (e.closest('.q-item, tr, div')?.innerText || e.innerText).replace(/\s+/g, ' ').trim().slice(0, 120), on: e.getAttribute('aria-checked') }))) }; };
const tick = async (label) => { const cb = dlg().locator('.q-checkbox').filter({ hasText: label }).first(); if (await cb.count()) { await cb.click(); return 'checkbox'; } const row = dlg().locator('.q-item, tr').filter({ hasText: label }).first(); await row.locator('.q-checkbox, [role=checkbox]').first().click(); return 'row'; };
const extra = async (addr) => { const inp = dlg().locator('textarea[name=optionalEmails], [name=optionalEmails] textarea, textarea').first(); const f = inp; /* the box is <Input type=textarea name=optionalEmails> (SendEmailDialog.vue) */ await inp.click(); await inp.fill(addr); await p.waitForTimeout(800); return f; };
const send = async () => { await p.getByRole('button', { name: /send email/i }).last().click(); await p.waitForTimeout(3500); return { toasts: await p.locator('.q-notification:visible').allInnerTexts().catch(() => []), dialogs: await p.locator('.q-dialog:visible').count() }; };
const shot = async (i, tag, m, title) => { u.test(i, true); return snap('mail-' + tag, m, title); };
if (run(296742)) { u.test(296742, true); try {
  F(296742, 's1', await fin('S9-4')); await snap('mail-fin', [{ loc: p.locator('main').getByText(/INV-|Invoice/).first(), text: 'The invoice' }], `Step 1 - work order ${S['S9-4'].number} Finance tab`);
  F(296742, 's2', await openSend()); await snap('mail-open1', [{ loc: dlg().getByText('Bella Baker BT-S9-4').first(), text: 'Bella Baker ticked?' }, { loc: dlg().getByText('Zack Young BT-S9-4').first(), text: 'Zack Young not ticked?' }, { loc: dlg().getByText(/Include 'For Customer'/).first(), text: 'Include For Customer unticked?' }], 'Step 2 - the Sending invoice window');
  F(296742, 's3', await tick('Zack Young BT-S9-4')); F(296742, 's3after', (await dlg().locator('.q-checkbox').evaluateAll((es) => es.map((e) => [e.innerText.replace(/\s+/g, ' ').trim().slice(0, 60), e.getAttribute('aria-checked')])))); await snap('mail-zack', [{ loc: dlg().getByText('Zack Young BT-S9-4').first(), text: 'Zack Young ticked' }], 'Step 3 - Zack Young ticked');
  const f = await extra(ADDR.x42); await snap('mail-extra', [{ loc: f, text: 'Extra address typed' }], 'Step 4 - the extra address in Optional Emails'); F(296742, 's5', { at: new Date().toISOString(), ...(await send()) }); await snap('mail-sent1', [], 'Step 5 - after Send Email');
  await p.waitForTimeout(2000); F(296742, 's6', await openSend()); await snap('mail-open2', [{ loc: dlg().getByText(/Include 'For Customer'/).first(), text: 'Include For Customer unticked again?' }], 'Step 6 - the window opened again');
  F(296742, 's7', await tick("Include 'For Customer' Attachments in email")); await snap('mail-include', [{ loc: dlg().getByText(/Include 'For Customer'/).first(), text: 'Include For Customer ticked' }], 'Step 7 - Include For Customer ticked');
  F(296742, 's8', { at: new Date().toISOString(), ...(await send()) }); await snap('mail-sent2', [], 'Step 8 - after Send Email');
} catch (e) { F(296742, 'ERR', String(e).slice(0, 400)); await snap('mail-error', [], 'error'); } for (let i = 0; i < 2; i++) await p.keyboard.press('Escape').catch(() => {}); }
if (run(296743)) { u.test(296743, true); try {
  F(296743, 's1', await fin('S9-3')); await snap('mail-fin', [{ loc: p.locator('main').getByText(/INV-|Invoice/).first(), text: 'The invoice' }], `Step 1 - work order ${S['S9-3'].number} Finance tab`);
  F(296743, 's2', await openSend()); await snap('mail-open', [{ loc: dlg(), text: 'No contact ticked; BT-S9-3 Own Contact not listed?' }], 'Step 2 - the Sending invoice window');
  const f = await extra(ADDR.x43); await snap('mail-extra', [{ loc: f, text: 'Extra address typed' }], 'Step 3 - the extra address in Optional Emails'); F(296743, 's4', { at: new Date().toISOString(), ...(await send()) }); await snap('mail-sent', [], 'Step 4 - after Send Email');
} catch (e) { F(296743, 'ERR', String(e).slice(0, 400)); await snap('mail-error', [], 'error'); } }
await u.close?.(); console.log(JSON.stringify(mask({ TAG, f42: facts[296742], f43: facts[296743] })).slice(0, 3000)); process.exit(0);
