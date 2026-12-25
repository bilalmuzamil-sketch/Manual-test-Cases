import { runCase, ST, shots } from './caselib.mjs';
await runCase('PR-S9-62',async c=>{ await c.go('/parts/deliveries?search=96201',5000); const i=c.page.locator('input[placeholder*="Search"], input[aria-label*="Search"]').last(); if(!/96201/.test(await c.text())||true){ await i.fill('96201').catch(()=>{}); await c.page.waitForTimeout(3500);} console.log((await c.text()).slice(0,900)); await c.snap('vendor-invoices-96201','Vendor Invoices searched for 96201: three vendor invoices 96201 of PR-S9-62 Vendor'); });
console.log(JSON.stringify(shots));
