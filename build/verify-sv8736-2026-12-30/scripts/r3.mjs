import {sess,S,read,n} from './lib.mjs'; const e=process.argv[2]; const s=await sess(e); const D=S(e),p=s.page;
const L=process.argv[3]?[]:[['STOCK',D.x.stock,`/order/${D.x.stock}?receive=1&returnTo=Orders`]];
for(const k of (process.argv[3]||'PS,CORE,TAXUP,MULTI,HALFB,EDIT').split(',')) L.push([k,D.wo[k].po[0][0],`/order/${D.wo[k].po[0][0]}?receive=1&workOrderId=${D.wo[k].o}&returnTo=${k==='PS'?'PartSale':'Orders'}`,D.wo[k].po[0][2]]);
for(const [k,id,u,list] of L){ await s.go(u); await p.waitForSelector(`[data-test-id="currency_text_subtotal_${id}"]`,{timeout:15000}).catch(()=>{}); await p.waitForTimeout(500);
 const r=await read(p,'^(currency_text_(cost|line_total|subtotal|total)_|input_(cost|qty|tax)_)'); const all=t=>r.filter(x=>x[0]===t).map(x=>x[1]);
 const ln=all('currency_text_line_total').map(n), sum=ln.reduce((a,b)=>a+b,0).toFixed(2), sub=all('currency_text_subtotal'), st=sub.map(n).reduce((a,b)=>a+b,0).toFixed(2);
 console.log(k,'list',list??(await s.api('/api/inventory/orders/'+id)).json.data.order.total_price_decimal,'| subtotal',sub.join('+'),'lines',ln.join(' '),'=',sum,'tax',all('input_tax').join('+'),'total',all('currency_text_total').join('+'),'| costs',[...all('input_cost'),...all('currency_text_cost')].join(' '),'qty',all('input_qty').join(' '),st===sum?'LINES-OK':'LINES-DIFFER',!list||Number(list).toFixed(2)===st?'LIST-OK':'LIST-DIFFERS');
 if(k==='MULTI'||k==='CORE') await p.screenshot({path:`/tmp/sv8736/${k}-${e}.png`});
}
await s.close();
