const {chromium}=require('/Users/nadilperera/.hermes/hermes-agent/node_modules/playwright');
(async()=>{const [dir,out]=process.argv.slice(2);const b=await chromium.launch();
for(const f of require('fs').readdirSync(dir).filter(f=>f.endsWith('.html'))){
 const m=f.includes('mobile');const p=await b.newPage({viewport:m?{width:1080,height:1350}:{width:1920,height:1080}});
 await p.goto('file://'+dir+'/'+f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
 console.log(f,await p.evaluate(()=>[document.fonts.check('40px "Libre Caslon Display"'),document.fonts.check('600 20px Inter')]));
 await p.screenshot({path:out+'/'+f.replace('.html','.png')});}
await b.close()})();
