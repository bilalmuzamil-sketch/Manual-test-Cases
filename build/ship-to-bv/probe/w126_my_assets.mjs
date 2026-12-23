// Read only: ids of MY customer's assets.
import { start } from './lib.mjs'; const { step, log, done, api } = await start('w126', '/customers');
await step('a', async () => { for (const u of ['vehicles?companyId=7cadff4b-b3b5-4c5f-ba44-abe9b7d1cb20&pagination[page]=1&pagination[rowsPerPage]=20', 'companies/7cadff4b-b3b5-4c5f-ba44-abe9b7d1cb20/vehicles']) { const r = await api('GET', u); log(r.s, JSON.stringify(r.d).match(/"id":"[0-9a-f-]{36}"[^}]{0,200}TEST-SV-13430-\d/g)?.map(x => x.slice(6, 42) + x.slice(-15)).slice(0, 4)); } });
await done();
