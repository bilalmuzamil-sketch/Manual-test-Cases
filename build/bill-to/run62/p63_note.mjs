// p63_note.mjs — 10 Dec 2026, 296742 precondition: work order BT-S9-4 (S12289-20036) gets "BT-S9-4 photo.jpg" marked For Customer, on screen: Notes tab → new note →
// attach the file (input[type=file]) → tick its "For Customer" box (checkbox_pending_attachment_for_customer_*) → Save. Records the calls; reads the Send Email window's file list.
import { ui } from './btui.mjs'; import fs from 'fs'; const S = JSON.parse(fs.readFileSync('seed09.json')); const u = await ui(); const { p, norm } = u; const o = { calls: [] };
p.on('response', async (r) => { if (r.request().method() !== 'GET' && /\/api\//.test(r.url()) && !/sentry/.test(r.url())) o.calls.push(r.request().method() + ' ' + r.url().replace(/^https?:\/\/[^/]+/, '') + ' ' + r.status() + ' ' + (await r.text().catch(() => '')).slice(0, 150)); });
try { await u.openJob(`/workorders/${S['S9-4'].id}`); await p.locator('.q-tab', { hasText: 'Notes' }).first().click(); await p.waitForTimeout(4000); await p.screenshot({ path: 'p63/1-notes.png' });
  o.buttons = (await p.locator('button:visible').allInnerTexts()).map(norm).filter(Boolean).slice(0, 30);
  const nb = p.locator('button:visible').filter({ hasText: /New Note|Add Note|Add a note|Note/i }).first(); o.nb = await nb.count(); await nb.click(); await p.waitForTimeout(2500);
  const d = p.locator('.q-dialog:visible').last(); o.dialog = norm(await d.innerText()).slice(0, 500); await p.screenshot({ path: 'p63/2-dialog.png' });
  const ta = d.locator('textarea, [contenteditable=true], input[type=text]').first(); if (await ta.count()) await ta.fill('ZZAUTOTEST photo for the customer (Bill To test BT-S9-4)').catch(() => {});
  const fcP = p.waitForEvent('filechooser', { timeout: 15000 }); await d.getByText(/Attach Files/).first().click(); const ch = await fcP; await ch.setFiles('p63/BT-S9-4 photo.jpg'); await p.waitForTimeout(3000);
  const fc = d.locator('[data-test-id^=checkbox_pending_attachment_for_customer_]').first(); o.fcCount = await fc.count(); if (o.fcCount) { await fc.click(); await p.waitForTimeout(800); o.fcState = await fc.getAttribute('aria-checked'); }
  await p.screenshot({ path: 'p63/3-filled.png' }); await d.getByRole('button', { name: /^(save|add|create|post)/i }).last().click(); await p.waitForTimeout(5000); await p.screenshot({ path: 'p63/4-saved.png' });
  o.toasts = (await p.locator('.q-notification:visible').allInnerTexts().catch(() => [])).map(norm);
  await p.locator('.q-tab', { hasText: 'Finance' }).first().click(); await p.waitForTimeout(4000); await p.locator('main i:visible, i:visible').filter({ hasText: /^email$/ }).first().click(); await p.waitForTimeout(4000);
  o.sendWindow = norm(await p.locator('.q-dialog:visible').last().innerText()).slice(0, 700); await p.screenshot({ path: 'p63/5-send-window.png' }); await p.keyboard.press('Escape');
} catch (e) { o.ERR = String(e).slice(0, 300); await p.screenshot({ path: 'p63/error.png' }); }
fs.writeFileSync('p63/out.json', JSON.stringify(o, null, 1)); console.log(JSON.stringify(o, null, 1).slice(0, 4000)); process.exit(0);
