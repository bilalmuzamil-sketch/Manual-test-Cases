// QA site, read only: the same search as st10 (four-digit work orders, no customer, rates with no location).
import { open } from './common.mjs'; import { find } from './find_core.mjs'; import fs from 'fs';
const k = await open('p107', '/workorders'); console.log('BUILD', await k.page.evaluate(() => document.querySelector('meta[name=app-version]')?.content));
const o = await find(async u => { const x = await k.api('GET', u.replace('/api/', '')); return { status: x.s, json: { data: x.d } }; }, k.log);
fs.writeFileSync('/tmp/claude-0/s/251706331645/scratchpad/techprod/before/find-qa.json', JSON.stringify(o)); process.exit(0);
