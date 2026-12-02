// Uso: node render-motion.js <pagina.html> <cartella-frame> <t0> <t1> [fps=30] [funzione=setT]
const {chromium}=require('playwright'); const fs=require('fs'), path=require('path');
const ROOT=path.resolve(__dirname,'..');
const types={'.html':'text/html','.mjs':'text/javascript','.js':'text/javascript','.png':'image/png','.jpg':'image/jpeg','.glb':'model/gltf-binary','.svg':'image/svg+xml','.hdr':'application/octet-stream'};
(async()=>{const [page,out,t0,t1,fps]=[process.argv[2],process.argv[3],+process.argv[4],+process.argv[5],+(process.argv[6]||30)];
fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const ctx=await b.newContext({viewport:{width:1920,height:1080}});
await ctx.route('http://sb.local/**',r=>{const u=new URL(r.request().url());const f=path.join(ROOT,decodeURIComponent(u.pathname));
 if(!f.startsWith(ROOT)||!fs.existsSync(f))return r.fulfill({status:404,body:'nf'});
 r.fulfill({status:200,contentType:types[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)});});
const p=await ctx.newPage();p.on('pageerror',e=>console.log('ERR',e.message.slice(0,300)));p.on('console',m=>{if(m.type()==='error')console.log('CON',m.text().slice(0,200))});
await p.goto('http://sb.local/storyboard/'+page);
await p.waitForFunction('window.DONE',{timeout:180000});await p.evaluate('document.fonts.ready');
const n=Math.round((t1-t0)*fps);
for(let i=0;i<n;i++){const t=t0+i/fps;await p.evaluate(`window.${process.argv[7]||'setT'}(${t})`);
 await p.screenshot({path:path.join(out,String(i).padStart(4,'0')+'.jpg'),type:'jpeg',quality:93});
 if(i%20==0)console.log('frame',i,'/',n);}
await b.close();})();
