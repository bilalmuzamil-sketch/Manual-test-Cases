// private staging browser that persists its rotating session to /tmp/cln-st/state.json after every run
import pw from '/opt/node22/lib/node_modules/playwright/index.js'; const { chromium } = pw;
import fs from 'fs'; import { execFileSync } from 'child_process';
export const APP='https://app.staging.shopview.com', OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/staging-before-2026-12-22';
export const LOC='Staging Heavy Duty - 9919', LOCTZ='America/Edmonton (Mountain Time)', TZ='America/Edmonton';
export const ST=JSON.parse(fs.readFileSync('/tmp/claude-0/s/009377708766/scratchpad/st/state.json','utf8'));
const SJ='/tmp/claude-0/s/009377708766/scratchpad/st/shots.json';
export function putShot(key, rec){ const s=fs.existsSync(SJ)?JSON.parse(fs.readFileSync(SJ,'utf8')):{}; (s[key]=s[key]||[]).push(rec); fs.writeFileSync(SJ, JSON.stringify(s,null,1)); }
export async function open(){
  const PORT=fs.readFileSync('/tmp/atlassian/bridge-port.txt','utf8').trim();
  const browser=await chromium.launch({executablePath:process.env.CHROME_BIN||'/usr/bin/google-chrome',headless:true,proxy:{server:`http://127.0.0.1:${PORT}`},args:['--no-sandbox','--ignore-certificate-errors']});
  const ctx=await browser.newContext({viewport:{width:1600,height:1000},deviceScaleFactor:2,ignoreHTTPSErrors:true,storageState:'/tmp/cln-st/state.json',timezoneId:TZ,acceptDownloads:true});
  const page=await ctx.newPage(); page.setDefaultTimeout(30000);
  let user='Admin Shopview (staging admin)';
  const B={browser,ctx,page,
    async save(){ const st=await ctx.storageState(); fs.writeFileSync('/tmp/cln-st/state.json',JSON.stringify(st),{mode:0o600}); },
    async go(route,w=6000){ await page.goto(APP+route,{waitUntil:'domcontentloaded'}); await page.waitForTimeout(w); try{ await page.waitForLoadState('networkidle',{timeout:12000}); }catch{} await B.dismiss(); await B.save(); },
    async dismiss(){ for(const t of ['Got it','Dismiss']){ const l=page.locator(`button:has-text("${t}")`); const n=await l.count(); for(let i=0;i<n;i++){ try{ if(await l.nth(i).isVisible()) await l.nth(i).click({timeout:2000}); }catch{} } } },
    async fetch(method,path,body){ const r=await page.evaluate(async({method,path,body})=>{ const o={method,credentials:'include',headers:{Accept:'application/json'}}; if(body!==undefined){o.headers['Content-Type']='application/json'; o.body=JSON.stringify(body);} const res=await fetch('https://api.staging.shopview.com'+path,o); const t=await res.text(); let j=null; try{j=JSON.parse(t)}catch{} return {status:res.status, body:j??t.slice(0,500)}; },{method,path,body}); await B.save(); return r; },
    bar: async()=>page.evaluate(()=>{ const m=document.body.innerText.match(/Account Access Mode:?\s*([^\n]*)/); return m?m[1]:null; }),
    ver: async()=>page.evaluate(()=>document.querySelector('meta[name=app-version]')?.content),
    async toHD(){ if(!page.url().startsWith(APP)) await B.go('/dashboard',4000); const r=await B.fetch('POST','/api/iam/change-location',{workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a',workplace_timezone:'America/Edmonton'}); await page.reload(); await page.waitForTimeout(4000); await B.save(); const lbl=await page.locator('[data-test-id=profile_menu_button]').first().innerText().catch(()=>''); return r.status+' '+lbl.replace(/\s+/g,' '); },
    async as(key){ const t=ST[key].tester; await B.go('/dashboard',5000); const b0=await B.bar(); if(b0&&b0.includes(t.name)){ user=t.name; return b0; } if(b0){ throw new Error('session is still switched to another user; sign in again first (Exit ends the session)'); } for(let a=0;a<3;a++){ await B.go('/impersonate-user/'+t.user_id,9000); for(let i=0;i<8&&/impersonate-user/.test(page.url());i++) await page.waitForTimeout(2000); await page.waitForTimeout(2500); await B.dismiss(); const b=await B.bar(); if(b&&b.includes(t.name)){ user=t.name; await B.save(); return b; } await page.waitForTimeout(6000); } throw new Error('impersonation did not take'); },
    async exit(){ const b=page.locator('button:has-text("Exit")').first(); if(await b.count()){ await b.click(); await page.waitForTimeout(6000); } user='Admin Shopview (staging admin)'; await B.save(); return B.bar(); },
    async snap(key,name,what,{full=false,clip=null}={}){ await B.dismiss(); await page.waitForTimeout(400); const at=new Date().toISOString().replace('T',' ').slice(0,19)+' UTC';
      const dir=OUT+'/'+key; fs.mkdirSync(dir,{recursive:true}); const f=`${dir}/${name}.png`; await page.screenshot({path:f, fullPage:full}); const v=await B.ver(); const cap=`Staging "before" picture (strip added by the picture job) · User: ${user} · Location: ${LOC} · App time zone (location setting): ${LOCTZ} · Browser time zone: ${TZ} · Taken: ${at} · App version: ${v}`; execFileSync('python3',['/tmp/claude-0/s/009377708766/scratchpad/st/strip.py',f,cap]);
      const rec={file:`${key}/${name}.png`, what, url:page.url().replace(APP,''), takenAt:at, version:v, user, location:LOC, appTimeZone:LOCTZ, browserTimeZone:TZ}; putShot(key,rec); await B.save(); console.log('SNAP',rec.file,'|',what); return rec; },
    get user(){ return user; }, async close(){ try{ await B.save(); }catch{} await browser.close(); } };
  return B;
}
