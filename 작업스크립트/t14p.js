const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:[1,2,3,4,5,6,7],stars:{1:3,2:3,3:2,4:3,5:3,6:3,7:3},auto:false,ch:2}))}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(700);
const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c8/${tag}_${n}.png`})};
let shot=0;const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await snap('title');await p.click('#cases2 .case[data-c="8"]');
console.log(tag,'intro',await talkAll([0,3,6]));
await snap('explore');await h('fountain');await snap('quick');
await h('compass');await snap('pz_compass');await p.click('.opt[data-i="0"]');await p.click('.opt[data-i="1"]');await p.click('#fbGo');
await p.click('.scard[data-id=teacher]');await p.click('#okBtn');await snap('pick_wrong');await p.click('.scard[data-id=teacher]');
await p.click('.scard[data-id=baker]');await snap('pick');await p.click('#okBtn');await snap('pick_ok');await p.click('#fbGo');await talkAll();
await h('sign');await snap('pz_sign');await p.click('.opt[data-i="1"]');await p.click('#fbGo');await p.click('.scard[data-id=librarian]');await p.click('#okBtn');await p.click('#fbGo');await talkAll();
await h('stage');await snap('pz_stage');await p.click('.opt[data-i="2"]');await p.click('#fbGo');await talkAll();
await h('bench');await snap('pz_bench');await p.click('.opt[data-i="2"]');await p.click('#fbGo');await p.click('.scard[data-id=stationer]');await p.click('#okBtn');await p.click('#fbGo');
console.log(tag,'bench+ready',await talkAll());
await snap('ready');await p.click('#nbBtn').catch(()=>{});await snap('notebook');await p.click('#closeBtn').catch(()=>{});
await p.click('#accBtn',{force:true});await snap('accuse');await p.click('.scard[data-id=baker]');await p.click('.scard[data-id=stationer]');await p.click('.opt[data-i="1"]');await p.click('#fbGo');
console.log(tag,'end',await talkAll([3,7,10,12]));
await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}
await b.close()})();
