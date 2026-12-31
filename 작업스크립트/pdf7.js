const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///home/user/detective-game/prompts/regen_end.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'/home/user/detective-game/꼬마탐정하나_마지막장면_그림요청서.pdf',format:'A4',printBackground:true});
await p.screenshot({path:'/tmp/claude-0/s/081042030113/scratchpad/a4.png',fullPage:false});await b.close()})();
