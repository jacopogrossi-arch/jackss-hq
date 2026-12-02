// Rigenera i fotogrammi in stills/: node render-stills.js [numeri scena]. Serve playwright. I file di ../asset (giacca, figurini) sono locali.
const {chromium}=require('playwright'); const fs=require('fs'), path=require('path');
const ROOT=require('path').resolve(__dirname,'..');
const types={'.html':'text/html','.mjs':'text/javascript','.js':'text/javascript','.png':'image/png','.jpg':'image/jpeg','.glb':'model/gltf-binary','.svg':'image/svg+xml'};
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const ctx=await b.newContext({viewport:{width:1920,height:1080}});
await ctx.route('http://sb.local/**',r=>{const u=new URL(r.request().url()); const f=path.join(ROOT,decodeURIComponent(u.pathname));
 if(!f.startsWith(ROOT)||!fs.existsSync(f))return r.fulfill({status:404,body:'nf'});
 r.fulfill({status:200,contentType:types[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});});
const p=await ctx.newPage(); p.on('pageerror',e=>console.log('ERR',e.message.slice(0,200)));
const only=process.argv.slice(2).map(Number);
for(let s=1;s<=8;s++){ if(only.length&&!only.includes(s))continue;
 await p.goto('http://sb.local/storyboard/stills.html?s='+s);
 await p.waitForFunction('window.DONE',{timeout:120000}).catch(()=>console.log('timeout',s));
 await p.evaluate('document.fonts.ready'); await p.waitForTimeout(600);
 await p.screenshot({path:`${ROOT}/storyboard/stills/scena-${s}.png`}); console.log('ok',s);}
await b.close();})();
