const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///home/user/detective-game/prompts/typecast_script.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:'/home/user/detective-game/꼬마탐정하나_타입캐스트대본.pdf',format:'A4',printBackground:true});await b.close();})();
