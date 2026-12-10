// p89_accept.mjs — 10 Dec 2026, Bill To portal tests on sv12289: accept each contact's Customer Portal invitation the way the case's set-up says
// ("Accept Invitation" → "Accept Invitation" → Password + Confirm password → "Register" → the portal opens on Invoices). Invite links and the password live in
// /tmp/claude-0 (chmod 600, never committed). A fresh browser with NO shop cookies. Pictures → p89/ (git-ignored; they show the address). Records p89/out.json.
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pkg; import fs from 'fs';
const INV = JSON.parse(fs.readFileSync('/tmp/claude-0/portal-invites.json', 'utf8')); const PW = fs.readFileSync('/tmp/claude-0/portal-pass', 'utf8').trim(); const ONLY = (process.env.ONLY || '').split(',').filter(Boolean);
const norm = (t) => (t || '').replace(/\s+/g, ' ').trim(); const mask = (t) => t.replace(/[\w.+-]+@shopview\.com/g, '<email>'); const out = {};
const browser = await chromium.launch({ headless: true, proxy: { server: process.env.HTTPS_PROXY || process.env.https_proxy }, args: ['--no-sandbox'] });
for (const [who, url] of Object.entries(INV)) { if (ONLY.length && !ONLY.includes(who)) continue; const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 }, ignoreHTTPSErrors: true }); const p = await ctx.newPage(); const o = (out[who] = { steps: [] }); const tag = who.replace(/\W+/g, '-');
  try { await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(5000); o.steps.push('open: ' + mask(norm(await p.locator('body').innerText()).slice(0, 200))); await p.screenshot({ path: `p89/${tag}-1.png` });
    for (let i = 0; i < 2; i++) { const b = p.getByRole('button', { name: /Accept Invitation/i }).or(p.getByRole('link', { name: /Accept Invitation/i })).first(); if (!(await b.count())) break; await b.click(); await p.waitForTimeout(4000); o.steps.push('accept: ' + mask(norm(await p.locator('body').innerText()).slice(0, 200))); }
    await p.screenshot({ path: `p89/${tag}-2.png` }); const pw = p.locator('input[placeholder="Password"]').first(); if (await pw.count()) { await pw.fill(PW); await p.locator('input[placeholder="Confirm password"]').first().fill(PW); await p.screenshot({ path: `p89/${tag}-3.png` });
      await p.getByRole('button', { name: /Register/i }).first().click(); await p.waitForTimeout(7000); }
    o.url = p.url(); o.text = mask(norm(await p.locator('body').innerText()).slice(0, 500)); await p.screenshot({ path: `p89/${tag}-4.png` }); } catch (e) { o.err = String(e).slice(0, 300); }
  await ctx.close(); console.log(who, JSON.stringify(o).slice(0, 700)); }
fs.writeFileSync('p89/out.json', JSON.stringify(out, null, 1)); await browser.close(); process.exit(0);
