// p57_docs.mjs — 4 Dec 2026: screenshot the Public API documentation's endpoint list and the create-vendor credit_term description (334104).
import { qaStart } from './qalib.mjs'; import fs from 'fs';
const OUT = new URL('./p57/', import.meta.url).pathname; const s = await qaStart(OUT); const p = s.page;
await p.goto(`https://${s.HOST}/api-docs#/`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(6000); await s.shot('docs-endpoints');
const v = p.getByText('Omitted or blank, the vendor starts on', { exact: false }).first(); if (!(await v.count())) { await p.getByText('Vendors', { exact: true }).first().click().catch(() => {}); await p.waitForTimeout(3000); }
const v2 = p.getByText('Omitted or blank', { exact: false }).first(); if (await v2.count()) { await v2.scrollIntoViewIfNeeded(); await p.waitForTimeout(800); const b = await v2.boundingBox(); fs.writeFileSync(OUT + 'box.json', JSON.stringify(b)); }
await s.shot('docs-vendor-term'); await s.close(); process.exit(0);
