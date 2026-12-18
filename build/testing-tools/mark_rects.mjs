// Exact element boxes for annotation (Standing Rule 131). Saves <png>.json next to the screenshot.
//   await shotWithRects(page, '/path/01.png', {
//     btn:   {sel:'[data-test-id="button_mark_reviewed"]'},
//     num:   {text:/^S\d*-\d+$/},                        // smallest visible element whose own text matches
//     row:   {text:'ZZAUTOTEST SV-14053 line', closest:'tr,.q-item,[data-test-id^="line"]'},
//     toast: {sel:'.q-notification'} }, 2);
// Missing marks are printed; the annotator refuses to draw a mark that was not measured.
import fs from 'fs';
export async function rects(page, spec, dpr=1){
  const raw = await page.evaluate((spec)=>{
    const vis=e=>{const b=e.getBoundingClientRect(); const cs=getComputedStyle(e); return b.width>0&&b.height>0&&cs.visibility!=='hidden'&&cs.display!=='none';};
    const out={};
    for(const [k,s] of Object.entries(spec)){
      let el=null;
      if(s.sel){ el=[...document.querySelectorAll(s.sel)].filter(vis)[s.nth||0]||null; }
      else if(s.text){
        const re=s.text.re?new RegExp(s.text.re,s.text.flags||''):null;
        const ok=t=>re?re.test(t):t.includes(s.text.str);
        const c=[...document.querySelectorAll(s.within||'body *')].filter(e=>vis(e)&&ok((e.innerText||'').trim()));
        // smallest match = no matching descendant
        const leaf=c.filter(e=>!c.some(o=>o!==e&&e.contains(o)));
        el=leaf[s.nth||0]||null;
      }
      if(el&&s.closest) el=el.closest(s.closest)||el;
      if(el){ const b=el.getBoundingClientRect(); out[k]=[b.left,b.top,b.right,b.bottom]; }
    }
    return out;
  }, Object.fromEntries(Object.entries(spec).map(([k,s])=>[k, Object.assign({}, s, s.text instanceof RegExp?{text:{re:s.text.source,flags:s.text.flags}}:(typeof s.text==='string'?{text:{str:s.text}}:{}))])));
  const o={}; for(const [k,v] of Object.entries(raw)) o[k]=v.map(x=>Math.round(x*dpr*100)/100);
  const miss=Object.keys(spec).filter(k=>!o[k]); if(miss.length) console.log('MISSING MARKS',miss.join(','));
  return o;
}
export async function shotWithRects(page, path, spec, dpr=1){
  const o = await rects(page, spec, dpr);
  await page.screenshot({path});
  fs.writeFileSync(path.replace(/\.png$/,'.json'), JSON.stringify(o,null,1));
  return o;
}
