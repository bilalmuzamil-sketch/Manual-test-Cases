import { session, ST, pdfPicture, putShot, LOC, LOCTZ } from './pics.mjs';
import * as S from './seedlib.mjs';
const key=process.argv[2]||'10005785'; const phase=process.argv[3];
const W=ST[key].records.wos.A;
const url=`https://api.staging.shopview.com/api/invoices/preview?invoice_id=${W.invoice_id}&type=pdf&isEstimate=0&includeDeclined=0`;
async function grab(design){
  const s=await session(key); try{
    await s.go(`/workorders/${W.id}`, 7000); await s.snap(`01-work-order-${design}`, `Work order ${W.number} for ST-S-${key} Customer (Invoiced), opened by ${s.user}; document design setting: ${design}`);
    const f=await s.fetchFile(url, `invoice-${W.number}-${design}.pdf`); console.log('pdf',design,JSON.stringify({...f}).slice(0,300));
    if(f.file){ const at=new Date().toISOString().replace('T',' ').slice(0,19)+' UTC'; const png=pdfPicture(key, f.file, `02-invoice-pdf-${design}`, `Staging "before" picture (added by the picture job) - invoice PDF of work order ${W.number}, document design setting "${design}" - opened by ${s.user} - Location: ${LOC} - App time zone (location setting): ${LOCTZ} - Browser time zone: ${s.tz} - Taken: ${at} - staging ${s.version}`); putShot(key,{file:png, pdf:f.file, what:`Invoice PDF of work order ${W.number} (ST-S-${key} Customer), document design setting ${design}, page 1`, takenAt:at, version:s.version, user:s.user, location:LOC, appTimeZone:LOCTZ, browserTimeZone:s.tz}); }
    else putShot(key,{error:'pdf fetch '+f.status+' '+f.err, at:new Date().toISOString(), user:s.user});
  } finally { await s.close(); }
}
async function setDesign(d, why){ await S.sess(); const b=(await S.call('GET','/api/organizations/invoice-settings/view')).body?.data?.documentDesign; const r=await S.call('POST','/api/organizations/invoice-settings/change-design',{documentDesign:d}); const a=(await S.call('GET','/api/organizations/invoice-settings/view')).body?.data?.documentDesign; const rec={op:'setting',key:'documentDesign',before:b,value:d,after:a,status:r.status,why,at:new Date().toISOString()}; S.log(rec); console.log(JSON.stringify(rec)); if(a!==d) throw new Error('design not set'); }
if(phase==='modern') await grab('modern');
if(phase==='legacy'){ await setDesign('legacy','10005785 before picture in legacy design'); try{ await grab('legacy'); } finally { await setDesign('modern','restore after 10005785 legacy picture'); } }
if(phase==='single') await grab('modern');
