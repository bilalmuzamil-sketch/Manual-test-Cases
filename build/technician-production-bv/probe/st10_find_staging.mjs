import { start } from '../../bill-to-bv/staging-before/lib.mjs'; import { find } from './find_core.mjs'; import fs from 'fs';
const r = await start('st10', '/workorders'); const o = await find(u => r.api(u), console.log); fs.writeFileSync('/tmp/claude-0/s/251706331645/scratchpad/techprod/before/find-staging.json', JSON.stringify(o)); process.exit(0);
