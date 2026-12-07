// s31_ibs.mjs — 7 Dec 2026: picture of Settings > IBS on Staging (334094 step 2: IBS not configured).
import { stgStart } from './stglib.mjs'; import fs from 'fs';
const OUT = new URL('./s31/', import.meta.url).pathname; const s = await stgStart(OUT); const p = s.page; await p.goto(`https://${s.HOST}/administration/ibs`, { waitUntil: 'domcontentloaded' }); await p.waitForTimeout(7000);
console.log(JSON.stringify({ text: (await p.locator('main').innerText()).replace(/\s+/g, ' ').slice(0, 400), pic: await s.shot('ibs-settings') })); await s.close(); process.exit(0);
