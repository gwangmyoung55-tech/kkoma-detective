const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///home/user/detective-game/prompts/regen3.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'/home/user/detective-game/꼬마탐정하나_3장_그림다시받기.pdf',format:'A4',printBackground:true});
await p.screenshot({path:'/tmp/claude-0/s/081042030113/scratchpad/a4.png',fullPage:false});await b.close()})();
