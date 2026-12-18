import fs from 'fs';
import {open} from '/home/user/Manual-test-Cases/build/testing-tools/qa-session.mjs';
const s=await open({env:'staging',dir:'/tmp/qa14445s',cookies:JSON.parse(fs.readFileSync('/tmp/cln/cookies.json','utf8')),vp:{width:1600,height:1000}});
const [inv,out]=process.argv.slice(2); await s.page.evaluate(async()=>{await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json'},body:JSON.stringify({workplace_id:'41369a91-00f8-4cef-95e3-cd0fe3cdaea3',workplace_timezone:'America/Los_Angeles'})});});
const b64=await s.page.evaluate(async([base,inv])=>{const r=await fetch(base+'/api/invoices/preview?invoice_id='+inv+'&type=pdf',{credentials:'include'}); const buf=new Uint8Array(await r.arrayBuffer()); let s=''; for(const x of buf) s+=String.fromCharCode(x); return {st:r.status,ct:r.headers.get('content-type'),b:btoa(s)};},['https://api.staging.shopview.com',inv]);
console.log(b64.st,b64.ct,b64.b.length); fs.writeFileSync(out,Buffer.from(b64.b,'base64')); await s.close();
