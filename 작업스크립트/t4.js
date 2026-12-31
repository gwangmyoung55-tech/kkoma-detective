const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:768,height:1024}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(500);
await p.click('#c1');for(let i=0;i<10;i++)await p.click('#nextBtn');await p.waitForTimeout(600);
console.log(await p.evaluate(()=>{const s=getComputedStyle(document.querySelector('.stage'),'::before');return [s.content,s.backgroundImage,s.position,s.inset]}));
await p.screenshot({path:'c1.png'});await b.close()})();
