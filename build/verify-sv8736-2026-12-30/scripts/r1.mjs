import {sess,S,read,n} from './lib.mjs'; const e=process.argv[2]; const only=(process.argv[3]||'').split(',').filter(Boolean);
const s=await sess(e); console.log(JSON.stringify(await s.marker()), s.page.url());
const D=S(e);
for(const [k,d] of Object.entries(D.wo)){ if(only.length&&!only.includes(k)) continue;
 for(const [id,num,dec] of d.po){ await s.go(`/order/${id}?receive=1&workOrderId=${d.o}&returnTo=Orders`);
  await s.page.waitForSelector(`[data-test-id="currency_text_subtotal_${id}"]`,{timeout:15000}).catch(()=>{});
  const r=await read(s.page,'^(currency_text_(cost|line_total|subtotal|total)_|currency_text_(subtotal|total)$|input_(cost|qty|tax)_)');
  const L=r.filter(x=>/line_total/.test(x[0])).map(x=>n(x[1])), g=t=>r.find(x=>x[0]===t)?.[1];
  const sum=L.reduce((a,b)=>a+b,0).toFixed(2), sub=g('currency_text_subtotal');
  console.log(k,num,'list',dec,'| subtotal',sub,'| lines sum',sum,'| tax',g('input_tax'),'| total',g('currency_text_total'),n(sub).toFixed(2)===sum?'LINES-OK':'LINES-DIFFER',n(sub).toFixed(2)===Number(dec).toFixed(2)?'LIST-OK':'LIST-DIFFERS');
  console.log('   costs',r.filter(x=>/_cost$/.test(x[0])).map(x=>x[1]).join(' '),'| qty',r.filter(x=>/_qty$/.test(x[0])).map(x=>x[1]).join(' '),'| lines',L.join(' '));
 }}
if(only.length===1) await s.page.screenshot({path:`/tmp/sv8736/${e}-${only[0]}.png`,fullPage:true});
await s.close();
