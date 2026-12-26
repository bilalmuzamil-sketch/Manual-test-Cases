// Staging, look only: does a location change in one sign-in move another sign-in of the same user? Also: names of the location taxes.
import { start } from './lib.mjs'; const a = await start('s02a', '/customers'); const head = async k => (await k.page.locator('header, .q-header').first().innerText()).replace(/\s+/g, ' ').slice(-45);
process.env.LOC = 'US Location'; const b = await start('s02b', '/customers'); a.log('B', await head(b)); await a.page.reload(); await a.page.waitForTimeout(6000); a.log('A after B moved', await head(a));
const me = await a.api('GET', 'work-orders/counts'); const t = await a.api('GET', 'taxes'); for (const id of ['819f3c25-5d9b-4bc6-9ddc-4e284ebe2f6b', '0c45fe63-6d8b-4540-9d81-2b4ccad68b8d', 'cc17dba8-da29-44ae-8496-be8f8e211855']) { const x = (t.d.collection || t.d).find(y => y.id === id); a.log(id.slice(0, 8), x?.name, JSON.stringify(x?.rates?.map(r => r.percentage))); }
await a.done();
