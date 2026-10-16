const {chromium}=require('/Users/nadilperera/.hermes/hermes-agent/node_modules/playwright');
(async()=>{const b=await chromium.launch();
for(const [w,h,tag] of [[1440,804,'desktop'],[412,915,'mobile']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:tag=='mobile'?2:1});
 await p.goto('https://taurra.store/products/silicone-body-scrubber-taurra?cb='+Date.now(),{waitUntil:'networkidle'});
 await p.waitForTimeout(1500);
 const srcs=await p.evaluate(()=>[...document.querySelectorAll('.product__media img')].map(i=>i.currentSrc.split('/').pop().slice(0,24)+' '+Math.round(i.getBoundingClientRect().width)+'x'+Math.round(i.getBoundingClientRect().height)).slice(0,8));
 console.log(tag,srcs.join(' | '),await p.evaluate(()=>document.documentElement.scrollWidth+'/'+innerWidth));
 for(let i=1;i<=6;i++){
  if(tag=='desktop'){
   await p.evaluate((i)=>{const t=[...document.querySelectorAll('img')].filter(x=>Math.abs(x.getBoundingClientRect().width-125)<6);(t[i+1]||t[0]).click();},i);
   await p.waitForTimeout(800);await p.screenshot({path:`/private/tmp/gi_slide${i}_desktop.png`});
  } else {
   const els=await p.$$('.product__media');
   await els[i].scrollIntoViewIfNeeded();await p.waitForTimeout(500);await els[i].screenshot({path:`/private/tmp/gi_slide${i}_live_mobile.png`});
  }
 }
}
await b.close()})();
