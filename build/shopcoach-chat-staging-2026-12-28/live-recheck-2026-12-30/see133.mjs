import {start} from './ql.mjs'; import fs from 'fs'; const s=await start('st',{tag:'S'}); const w=JSON.parse(fs.readFileSync('/tmp/coach/q/st/s.json')).wo;
const o=await s.tab(w['rr_15133_0'].id); const p=o.p; await p.waitForTimeout(1500); let t=await o.txt(); console.log('CHAT',t.slice(-900)); await p.screenshot({path:'/tmp/coach/rr/133.png'});
await p.getByRole('button',{name:/^Add 1 Line/}).first().click(); await p.waitForTimeout(3500); t=await o.txt(); console.log('AFTER ADD',t.slice(-500)); await p.screenshot({path:'/tmp/coach/rr/133b.png'}); process.exit(0);
