// p64_yop.mjs — 10 Dec 2026: does the QA site's mail reach yopmail? Read the S9-4 contacts' inboxes (earlier sections may have sent there).
import { ui } from './btui.mjs'; import { inbox } from './yop.mjs'; import fs from 'fs'; fs.mkdirSync('p64', { recursive: true }); const u = await ui();
for (const b of ['zzbt-bella-baker-bt-s9-4', 'zzbt-zack-young-bt-s9-4', 'zzbt-bt-s9-3-own-contact']) console.log(JSON.stringify(await inbox(u.p.context(), b, { shot: `p64/${b}.png` })).slice(0, 600)); process.exit(0);
