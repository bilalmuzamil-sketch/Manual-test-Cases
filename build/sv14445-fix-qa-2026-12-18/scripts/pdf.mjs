import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const s=await open({env:'branch',ticket:'14445',dir:'/tmp/qa14445b',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1600,height:1000}});
const [inv,out]=process.argv.slice(2);
const b64=await s.page.evaluate(async([base,inv])=>{const r=await fetch(base+'/api/invoices/preview?invoice_id='+inv+'&type=pdf',{credentials:'include'}); const buf=new Uint8Array(await r.arrayBuffer()); let s=''; for(const x of buf) s+=String.fromCharCode(x); return {st:r.status,ct:r.headers.get('content-type'),b:btoa(s)};},['https://sv14445api.qa.shopview.com',inv]);
console.log(b64.st,b64.ct,b64.b.length); fs.writeFileSync(out,Buffer.from(b64.b,'base64')); await s.close();
