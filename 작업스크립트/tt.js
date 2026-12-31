const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){const p=await b.newPage({viewport:{width:W,height:H}});
await p.addInitScript(()=>{localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:[1,2,3,4,5,6,7,8,9],stars:{9:3},auto:false,ch:3}))});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(900);await p.screenshot({path:`c10/title_${tag}.png`});await p.close()}
await b.close()})();
