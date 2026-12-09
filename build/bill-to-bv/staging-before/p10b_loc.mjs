import { start } from './lib.mjs';
const K = await start('p10b'); console.log('BEFORE', await K.location()); console.log('AFTER', await K.ensureLoc()); const u = await K.page.evaluate(() => { try { return JSON.parse(localStorage.getItem('user')||'null')?.data?.workplace_id; } catch(_) { return null; } }); console.log('LS wp', u); await K.r.browser?.close?.(); process.exit(0);
