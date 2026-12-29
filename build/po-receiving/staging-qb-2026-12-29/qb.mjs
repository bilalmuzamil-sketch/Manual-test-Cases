// PO and Receiving: open QuickBooks "STAGING Canada" with the QA lead's own session (look only, no password typed, never signed out).
import pkg from '/opt/node22/lib/node_modules/playwright/index.js'; import fs from 'fs'; import {MASK} from '../../founder-mode/ship-to/qb1-us-location-2026-12-22/scripts/MASK.mjs';
const S='/tmp/qa-cookies/quickbooks-staging-canada-state.json', RAW='/tmp/qa-cookies/quickbooks-staging-canada-2026-12-29.json';
export const Q='https://sandbox.qbo.intuit.com', red=t=>String(t).replace(/(Welcome|Good (?:morning|afternoon|evening)|Hi|Hello),?\s+[^!\n|]*!?/g,'$1 <name>').replace(/[\w.+-]+@[\w-]+\.[\w.]+/g,'<email>');
export async function open(){
  const b=await pkg.chromium.launch({headless:true,proxy:{server:process.env.HTTPS_PROXY||process.env.https_proxy},args:['--no-sandbox']});
  const ctx=await b.newContext({viewport:{width:1440,height:900},deviceScaleFactor:2,ignoreHTTPSErrors:true,locale:'en-CA',timezoneId:'America/Edmonton',userAgent:'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'});
  const ck=fs.existsSync(S)?JSON.parse(fs.readFileSync(S)).cookies:JSON.parse(fs.readFileSync(RAW)).map(c=>({name:c.name,value:c.value,domain:c.domain,path:c.path,secure:!!c.secure,httpOnly:!!c.httpOnly,sameSite:c.sameSite==='no_restriction'&&c.secure?'None':'Lax',...(c.expirationDate?{expires:c.expirationDate}:{})}));
  await ctx.addCookies(ck); await ctx.route(/sign-?out|\/logout/i,r=>r.abort()); const p=await ctx.newPage(); p.setDefaultTimeout(15000);
  return {b,ctx,p,text:async()=>red(await p.evaluate(()=>document.body.innerText).catch(()=>'')),save:async()=>{const c=(await ctx.storageState()).cookies.filter(c=>/intuit/.test(c.domain)); fs.writeFileSync(S,JSON.stringify({cookies:c})); fs.chmodSync(S,0o600);},shot:async(n,o={})=>{await p.evaluate(MASK).catch(()=>{}); await p.screenshot({path:n,...o});}};
}
