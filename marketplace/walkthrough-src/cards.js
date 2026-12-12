const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900},deviceScaleFactor:1.2});
for(const id of ['title','ds','skills','how','tone','end']){await p.goto('file://'+__dirname+'/cards.html#'+id);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.reload();await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:`card-${id}.png`})}
await b.close()})();
