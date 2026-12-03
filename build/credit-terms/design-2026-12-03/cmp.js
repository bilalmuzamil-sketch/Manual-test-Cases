const { chromium } = require('playwright'); const fs=require('fs'), path=require('path');
const [,,A,B]=process.argv;
(async()=>{const br=await chromium.launch({executablePath:'/opt/pw-browsers/chromium'});const p=await br.newPage();
for(const f of fs.readdirSync(B).sort()){const pa=path.join(A,f); if(!fs.existsSync(pa)){console.log('NEW',f);continue;}
const a=fs.readFileSync(pa).toString('base64'), b=fs.readFileSync(path.join(B,f)).toString('base64');
if(a===b) continue;
const r=await p.evaluate(async([a,b])=>{const l=s=>new Promise(res=>{const i=new Image();i.onload=()=>res(i);i.src='data:image/png;base64,'+s;});
const [x,y]=await Promise.all([l(a),l(b)]); if(x.width!==y.width||x.height!==y.height) return 'SIZE '+x.width+'x'+x.height+' vs '+y.width+'x'+y.height;
const c=document.createElement('canvas');c.width=x.width;c.height=x.height;const g=c.getContext('2d');g.drawImage(x,0,0);const dx=g.getImageData(0,0,x.width,x.height).data;g.clearRect(0,0,x.width,x.height);g.drawImage(y,0,0);const dy=g.getImageData(0,0,x.width,x.height).data;
let n=0,minx=1e9,miny=1e9,maxx=-1,maxy=-1;for(let i=0;i<dx.length;i+=4){if(dx[i]!==dy[i]||dx[i+1]!==dy[i+1]||dx[i+2]!==dy[i+2]){n++;const px=(i/4)%x.width,py=Math.floor(i/4/x.width);minx=Math.min(minx,px);miny=Math.min(miny,py);maxx=Math.max(maxx,px);maxy=Math.max(maxy,py);}}
return n?('DIFF '+n+' px in box '+minx+','+miny+'-'+maxx+','+maxy):'SAME';},[a,b]);
if(r!=='SAME') console.log(f,r);}
await br.close();})();
