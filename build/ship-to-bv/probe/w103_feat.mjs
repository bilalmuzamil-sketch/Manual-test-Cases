// Which of the inspection "Build lines" features this organization has (names only). Read only.
import { start } from './lib.mjs'; const { page, step, log, done } = await start('w103', '/customers');
await step('f', async () => log(await page.evaluate(() => { const v = JSON.parse(localStorage.getItem('organization_features') || 'null'); const a = Array.isArray(v) ? v : (v?.data || Object.values(v || {}).find(Array.isArray) || []); return [a.length, a.filter(x => /Inspect|ShopCoach|Coach/i.test(x.name || x)).map(x => { const y = { ...x }; delete y.id; delete y.featureFlagId; delete y.organizationId; return y; })]; })));
await done();
