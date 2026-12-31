const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:[1,2,3,4,5,6],stars:{1:3,2:3,3:2,4:3,5:3,6:3},auto:false,ch:2}))}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(700);
const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c7/${tag}_${n}.png`})};
let shot=0;const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await snap('title');await p.click('#cases2 .case[data-c="7"]');
console.log(tag,'intro',await talkAll([2,6]));
await snap('explore');await h('counter');await snap('quick');
await h('paper');await snap('pz_paper');await p.click('.opt[data-i="1"]');await p.click('#fbGo');await p.click('.scard[data-id=minjae]');await p.click('#okBtn');await p.click('#fbGo');await talkAll();
await h('table');await snap('pz_table');await p.click('.opt[data-i="2"]');await p.click('#fbGo');await p.click('.scard[data-id=junho]');await p.click('#okBtn');await p.click('#fbGo');await talkAll();
await h('mobile');await snap('pz_mobile');await p.click('.opt[data-i="1"]');await p.click('#fbGo');await talkAll();
await h('basket');await snap('pz_basket');await p.click('.opt[data-i="1"]');await p.click('#fbGo');await p.click('.scard[data-id=mungchi]');await p.click('#okBtn');await p.click('#fbGo');
console.log(tag,'desk+ready',await talkAll());
await p.click('#accBtn',{force:true});await p.click('.scard[data-id=sua]');await p.click('.opt[data-i="1"]');await p.click('#fbGo');
console.log(tag,'end',await talkAll([1,8,10]));
await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}
await b.close()})();
