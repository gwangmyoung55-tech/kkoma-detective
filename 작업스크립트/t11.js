const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:[1,2,3,4],stars:{1:3,2:3,3:2,4:3},auto:false}))}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(700);
const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c5/${tag}_${n}.png`})};
let shot=0;const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await snap('title1');await p.click('#tab2');await snap('title2');
await p.click('#cases2 .case[data-c="5"]');
console.log(tag,'prologue+intro',await talkAll([1,2,3,8,10,15]));
await snap('explore');
await h('oven');await snap('quick');
await h('coins');await snap('pz_coins');await p.click('.opt[data-i="1"]');await p.click('#fbGo');await snap('elim');await p.click('.scard[data-id=junho]');await p.click('#okBtn');await p.click('#fbGo');await talkAll();
await h('receipt');await snap('pz_receipt');await p.click('.opt[data-i="0"]');await p.click('#fbGo');await p.click('.scard[data-id=minji]');await p.click('#okBtn');await p.click('#fbGo');await talkAll();
await h('tray');await snap('pz_tray');await p.click('.opt[data-i="0"]');await p.click('#fbGo');await talkAll();
await h('window');await snap('pz_window');await p.click('.opt[data-i="1"]');await p.click('#fbGo');await p.click('.scard[data-id=kong]');await p.click('#okBtn');await p.click('#fbGo');
console.log(tag,'window+ready',await talkAll());
await p.click('#accBtn',{force:true});await p.click('.scard[data-id=magpie]');await snap('reason');await p.click('.opt[data-i="1"]');await p.click('#fbGo');
console.log(tag,'end lines',await talkAll([0,5,8]));
await snap('end');await p.click('#toTitleBtn');await snap('title3');
console.log(tag,'errors',errs);await p.close()}
await b.close()})();
