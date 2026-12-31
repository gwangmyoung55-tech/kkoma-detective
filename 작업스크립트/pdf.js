const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///home/user/detective-game/prompts/prompts.html',{waitUntil:'networkidle'}).catch(e=>console.log('nav',e.message));
await p.evaluate(()=>document.fonts.ready);
console.log('fonts',await p.evaluate(()=>[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family).join(',')));
await p.pdf({path:'/home/user/detective-game/꼬마탐정하나_에셋프롬프트.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
await b.close();})();
