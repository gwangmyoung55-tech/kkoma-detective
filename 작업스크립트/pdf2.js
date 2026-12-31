const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///home/user/detective-game/prompts/assets2.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'/home/user/detective-game/꼬마탐정하나_에셋설정서2.pdf',format:'A4',printBackground:true});
await b.close();})();
