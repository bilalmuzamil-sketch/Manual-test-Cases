import {start,EV,custTab} from './lib.mjs';
const s=await start(); const p=s.page; await custTab(s,'deposits');
console.log((await s.ids()).filter(x=>/deposit|a258f1c3|cash|reverse/.test(x)&&!/nav/.test(x)).join(' | '));
const b=await p.$('[data-test-id*="a258f1c3"][data-test-id*="action"], [data-test-id*="menu"][data-test-id*="a258f1c3"]'); if(b){await b.click(); await p.waitForTimeout(1000); console.log('menu',(await p.locator('.q-menu').allInnerTexts()).join('/').replace(/\s+/g,' '));}
await s.close();
