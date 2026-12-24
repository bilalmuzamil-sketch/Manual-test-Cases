// node cap.mjs <tag> who... : measured pictures of Payments, Payment Methods; also opens every known receipt by its direct link
import {person} from './portal.mjs'; import {shotWithRects} from '/home/user/Manual-test-Cases/build/testing-tools/mark_rects.mjs'; import fs from 'fs'; const [tag,...W]=process.argv.slice(2); const out={};
const IDS=(process.env.IDS||'43,44,45,46,47,48,49').split(',');
await Promise.all(W.map(async w=>{ const s=await person(w,{dpr:2}); await s.p.setViewportSize({width:1440,height:620});
 await s.go('/payments'); await shotWithRects(s.p,`ex/${tag}-${w}-payments.png`,{row1:{sel:'main tbody tr',nth:0},row2:{sel:'main tbody tr',nth:1},table:{sel:'main table'},c1:{text:'Company',within:'main tbody td *, main tbody td',nth:0},c2:{text:'Company',within:'main tbody td *, main tbody td',nth:1},user:{sel:'[data-sidebar=footer], footer'},none:{text:'No results.'}},2);
 await s.go('/payment-methods'); await shotWithRects(s.p,`ex/${tag}-${w}-cards.png`,{card:{text:/^(Visa|Mastercard)[\s\S]*Expires/},num:{text:/•••• \d{4}/},none:{text:'No saved payment methods'},user:{sel:'[data-sidebar=footer], footer'},main:{sel:'main'}},2);
 const r={}; for(const id of IDS){ const x=await s.props(`/payments/${id}/receipt`); r[id]=x.st+(x.component?' '+x.component:'')+(x.st===200?' '+String(x.props?.payment?.invoice_number||x.props?.payment?.reference||'').slice(0,40):''); } out[w]=r; await s.save(); await s.b.close(); }));
fs.writeFileSync(`receipts-${tag}.json`,JSON.stringify(out,null,1)); console.log(JSON.stringify(out,null,1));
