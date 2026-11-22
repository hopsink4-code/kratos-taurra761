const {chromium}=require('/Users/nadilperera/.hermes/hermes-agent/node_modules/playwright');
(async()=>{const b=await chromium.launch();
for(let i=1;i<=6;i++){const p=await b.newPage({viewport:{width:1080,height:1080}});
 await p.goto('file:///tmp/gi_sq/s'+i+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
 console.log(i,await p.evaluate(()=>[document.fonts.check('40px "Libre Caslon Display"'),document.documentElement.scrollWidth,[...document.querySelectorAll('.head,.txt')].some(e=>e.scrollWidth>e.parentElement.clientWidth)]));
 await p.screenshot({path:'/tmp/gi_sq/s'+i+'.png'});}
await b.close()})();
