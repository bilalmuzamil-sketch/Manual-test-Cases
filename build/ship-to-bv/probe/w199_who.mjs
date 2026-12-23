// READ ONLY: every place MY Tax 9 is set — my test customers' own Taxes and saved addresses, and part sales.
import { start } from './lib.mjs'; const { log, done, api } = await start('w199', '/customers'); const T = '44a97326-cb59-405c-9c8b-216dd9cff610'; const t = await api('GET', 'taxes'); const a = t.d.collection || t.d; log('TAX', JSON.stringify(a.find(x => x.id === T)).slice(0, 400)); log('MINE', a.filter(x => /Test-SV-13430/.test(x.name)).map(x => [x.name, x.is_deletable ?? x.deletable]));
await done();
