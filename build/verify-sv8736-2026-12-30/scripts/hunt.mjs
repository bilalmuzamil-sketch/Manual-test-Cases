const js=v=>Number(`${Math.round(parseFloat(`${v}e2`))}e-2`);
const php=v=>{let t=String(v); if(/e/.test(t)) return v; let [a,b='']=t.split('.'); b=b.padEnd(3,'0'); let m=BigInt(a+b.slice(0,2)); if(b[2]>='5') m+=1n; return Number(m)/100;};
let c=0,h=0,ex=[],truew=0; for(let k=1;k<200000;k++){const cost=k/1000; for(let q=2;q<=20;q++){ const v=cost*q; if((k*q)%10!==5) continue; h++; const t=Math.round((k*q+5)/10)/100; const J=js(v),P=php(v); if(J!==P){c++; if(ex.length<4000) ex.push([cost,q,J,P,t]);} if(J!==t) truew++; }}
console.log('half-cent products',h,'browser!=server',c,'browser wrong',truew); console.log(ex.filter((_,i)=>i%400===0).join('\n'));
console.log([92.969*5,js(92.969*5),php(92.969*5)]);
let H=0,D=0,W=0,E2=[];for(let k=1;k<100000;k++)for(const q of [0.5,1.5,2.5,3.5,4.5]){const v=(k/100)*q; if((k*q*10)%10!==5)continue;H++;const J=js(v),P=php(v),t=Math.round((k*q*10+5)/10)/100;if(J!==P){D++;if(E2.length<6)E2.push([k/100,q,J,P,t]);}if(J!==t)W++;}
console.log('2-decimal cost x half quantity: half-cent',H,'differ',D,'browser wrong',W,E2);
