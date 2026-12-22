import { hiDpi, APP, ver } from './lib.mjs';
import { impersonate, exitImpersonation, mainText } from './shot.mjs';
import fs from 'fs'; import { execFileSync } from 'child_process';
export const OUT='/home/user/Manual-test-Cases/build/founder-mode/ship-to/staging-before-2026-12-22';
export const ST=JSON.parse(fs.readFileSync('/tmp/claude-0/s/009377708766/scratchpad/st/state.json','utf8'));
const SJ='/tmp/claude-0/s/009377708766/scratchpad/st/shots.json';
export function loadShots(){ return fs.existsSync(SJ)?JSON.parse(fs.readFileSync(SJ,'utf8')):{}; }
export function putShot(key, rec){ const s=loadShots(); (s[key]=s[key]||[]).push(rec); fs.writeFileSync(SJ, JSON.stringify(s,null,1)); }
export const LOC='Staging Heavy Duty - 9919', LOCTZ='America/Edmonton (Mountain Time)';
export async function dismiss(page){ for(const t of ['Got it','Dismiss']){ const l=page.locator(`button:has-text("${t}")`); const n=await l.count(); for(let i=0;i<n;i++){ try{ if(await l.nth(i).isVisible()) await l.nth(i).click({timeout:2000}); }catch{} } } }
export async function banner(page, user, tz){ const at=new Date().toISOString().replace('T',' ').slice(0,19)+' UTC'; await page.evaluate(({user,tz,loc,loctz,at})=>{ let d=document.getElementById('zz-cond'); if(!d){ d=document.createElement('div'); d.id='zz-cond'; document.body.appendChild(d);} d.style.cssText='position:fixed;right:8px;bottom:8px;z-index:2147483647;background:#fff8c4;border:1px solid #b59b00;color:#222;font:12px/1.35 Arial;padding:6px 9px;border-radius:4px;max-width:520px;pointer-events:none'; d.textContent=`Staging "before" picture (added by the picture job) · User: ${user} · Location: ${loc} · App time zone (location setting): ${loctz} · Browser time zone: ${tz} · Taken: ${at}`; }, {user,tz,loc:LOC,loctz:LOCTZ,at}); return at; }
export async function session(key, {tz='America/Edmonton', asAdmin=false, video=null}={}){
  const b=await hiDpi('/dashboard','admin',tz); let page=b.page; let ctx=b.ctx;
  if(video){ const st=await ctx.storageState(); ctx=await b.browser.newContext({viewport:{width:1600,height:1000}, deviceScaleFactor:1, ignoreHTTPSErrors:true, storageState:st, timezoneId:tz, recordVideo:{dir:video, size:{width:1600,height:1000}}}); page=await ctx.newPage(); page.setDefaultTimeout(45000); }
  const cl=await page.evaluate(async()=>{ await new Promise(r=>setTimeout(r,10)); return 0; });
  await page.goto(APP+'/dashboard',{waitUntil:'domcontentloaded'}); await page.waitForTimeout(3000);
  const loc=await page.evaluate(async()=>{ const r=await fetch('https://api.staging.shopview.com/api/iam/change-location',{method:'POST',credentials:'include',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({workplace_id:'b3c8c820-f815-4cf1-8938-10956c5ee71a',workplace_timezone:'America/Edmonton'})}); return r.status; });
  await page.reload(); await page.waitForTimeout(3000);
  let user='Admin Shopview (staging admin)', bar=null; const t=ST[key]?.tester;
  if(t && !asAdmin){ let ok=false; for(let a=0;a<3&&!ok;a++){ await impersonate(page,t.user_id); await page.waitForTimeout(2500); await dismiss(page); bar=await page.evaluate(()=>{ const m=document.body.innerText.match(/Account Access Mode:?\s*([^\n]*)/); return m?m[1]:null; }); ok=!!bar&&bar.includes(t.name); if(!ok) await page.waitForTimeout(8000); } if(!ok) throw new Error('impersonation did not take '+bar); user=t.name; }
  const v=await ver(page);
  return {b, ctx, page, user, bar, version:v, loc, tz,
    async go(route,w=6000){ await page.goto(APP+route,{waitUntil:'domcontentloaded'}); await page.waitForTimeout(w); try{ await page.waitForLoadState('networkidle',{timeout:15000}); }catch{} await dismiss(page); },
    async snap(name, what, {full=false}={}){ await dismiss(page); await page.waitForTimeout(500); const at=await banner(page,user,tz); const dir=OUT+'/'+key; fs.mkdirSync(dir,{recursive:true}); const f=`${dir}/${name}.png`; await page.screenshot({path:f, fullPage:full}); const rec={file:`${key}/${name}.png`, what, url:page.url().replace(APP,''), takenAt:at, version:await ver(page), user, location:LOC, appTimeZone:LOCTZ, browserTimeZone:tz, pageStart:(await mainText(page)).slice(0,300)}; putShot(key,rec); console.log(key,name,rec.pageStart.slice(0,120)); return rec; },
    async fetchFile(url, file){ const r=await page.evaluate(async(u)=>{ const res=await fetch(u,{credentials:'include',headers:{Accept:'application/pdf,application/octet-stream,*/*'}}); const buf=new Uint8Array(await res.arrayBuffer()); let s=''; for(let i=0;i<buf.length;i+=32768) s+=String.fromCharCode.apply(null, buf.subarray(i,i+32768)); return {status:res.status, type:res.headers.get('content-type'), disp:res.headers.get('content-disposition'), b64:btoa(s)}; }, url); const dir=OUT+'/'+key; fs.mkdirSync(dir,{recursive:true}); if(r.status<300){ fs.writeFileSync(`${dir}/${file}`, Buffer.from(r.b64,'base64')); } return {status:r.status, type:r.type, disp:r.disp, bytes:r.b64.length*3/4, file:r.status<300?`${key}/${file}`:null, err:r.status>=300?Buffer.from(r.b64,'base64').toString().slice(0,300):null}; },
    async close(){ try{ if(t && !asAdmin) await exitImpersonation(page); }catch{} await ctx.close().catch(()=>{}); await b.browser.close(); } };
}
// render a PDF's first page to PNG with a caption strip (Rule 141 conditions)
export function pdfPicture(key, pdfRel, pngName, caption){
  const pdf=OUT+'/'+pdfRel; const base=`/tmp/claude-0/s/009377708766/scratchpad/st/render-${pngName}`;
  execFileSync('pdftoppm',['-png','-r','110','-f','1','-l','1',pdf,base]); const pages=fs.readdirSync('/tmp/claude-0/s/009377708766/scratchpad/st').filter(f=>f.startsWith(`render-${pngName}`)&&f.endsWith('.png')); const src='/tmp/claude-0/s/009377708766/scratchpad/st/'+pages[0];
  const out=`${OUT}/${key}/${pngName}.png`;
  execFileSync('python3',['-c',`
import sys
from PIL import Image, ImageDraw, ImageFont
im=Image.open(sys.argv[1]).convert('RGB'); cap=sys.argv[3]
f=ImageFont.load_default()
lines=[]; w=im.width-20; cur=''
for word in cap.split(' '):
    t=(cur+' '+word).strip()
    if len(t)*6.2>w: lines.append(cur); cur=word
    else: cur=t
lines.append(cur)
h=16*len(lines)+12
c=Image.new('RGB',(im.width, im.height+h),(255,248,196)); c.paste(im,(0,h)); d=ImageDraw.Draw(c)
for i,l in enumerate(lines): d.text((10,6+16*i),l,fill=(30,30,30),font=f)
c.save(sys.argv[2])
`, src, out, caption]);
  for(const p of pages) fs.unlinkSync('/tmp/claude-0/s/009377708766/scratchpad/st/'+p);
  return `${key}/${pngName}.png`;
}
