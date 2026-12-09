// Read only survey for round 2 (9 Dec 2026 evening): contact window labels, customer Invoices tab statement buttons, maintenance reminders, Parts -> Orders / Vendors, work order Finance tab (deposit, Customer card).
import { start, A } from './lib.mjs';
import { recs } from './common.mjs';
const OUT = 'p33'; const K = await start(OUT); const { page, T, dump, step, dlg, mclick, location, r, go } = K; const { REC } = recs();
const btns = async root => JSON.stringify((await root.locator('button:visible').allInnerTexts()).map(T).filter(Boolean));
const aria = async root => JSON.stringify(await root.locator('button:visible').evaluateAll(es => es.map(e => e.getAttribute('aria-label')).filter(Boolean)));
console.log('LOCATION', await K.ensureLoc());
await step('contact', async () => { const base = REC.rel5New.url.replace(/\/work-orders.*$/, ''); await page.goto(base + '/contacts'); await page.waitForTimeout(3500); await page.locator('button:visible').filter({ hasText: 'New Contact' }).first().click(); await page.waitForTimeout(2000);
  console.log('CONTACT LABELS', JSON.stringify(await dlg().locator('.q-field__label').allTextContents()), await btns(dlg())); await dump('new-contact-dialog'); await page.keyboard.press('Escape'); await page.waitForTimeout(800); });
await step('invtab', async () => { const base = REC.rel2Customer.url.replace(/\/work-orders.*$/, ''); await page.goto(base + '/work-orders'); await page.waitForTimeout(3500); await page.locator('main .q-tab', { hasText: /^\s*Invoices/ }).first().click(); await page.waitForTimeout(4000);
  console.log('INV TAB URL', page.url(), 'BTNS', await btns(page.locator('main')), 'ARIA', await aria(page.locator('main'))); await dump('rel2-invoices-tab', true); console.log('TABS', JSON.stringify((await page.locator('main .q-tab').allInnerTexts()).map(T))); });
await step('maint', async () => { await go('/?tab=maintenance'); await page.waitForTimeout(3000); console.log('HOME URL', page.url(), 'TABS', JSON.stringify((await page.locator('main .q-tab').allInnerTexts()).map(T))); await dump('home-maintenance', true); });
await step('orders', async () => { for (const p of ['/parts/orders', '/parts/vendors']) { await go(p); console.log(p, '->', page.url(), 'BTNS', await btns(page.locator('main'))); await dump(p.split('/').pop(), true); } });
await step('wo', async () => { await page.goto(REC.rel5bNewWO.url.replace(/\/lines$/, '/finance')); await page.waitForTimeout(5000); console.log('FIN BTNS', await btns(page.locator('main')), 'ARIA', await aria(page.locator('main'))); await dump('wo-finance', true); });
console.log('LOCATION END', await K.ensureLoc()); await r.browser?.close?.(); process.exit(0);
