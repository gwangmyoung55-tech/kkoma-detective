const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///home/user/detective-game/prompts/assets6.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'/home/user/detective-game/꼬마탐정하나_에셋설정서6.pdf',format:'A4',printBackground:true});
await p.screenshot({path:'/tmp/claude-0/s/081042030113/scratchpad/ch5/a6.png',fullPage:false});await b.close()})();
