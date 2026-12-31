const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(600);
let shot=0;const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:`d${tag}_${n}.png`})};
const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
await p.click('#c1');
console.log(tag,'prologue+intro lines',await talkAll([0,2,7,8]));
await snap('explore');
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await h('foot');await snap('foot');await p.click('.opt[data-i="1"]');await p.click('#fbGo');await p.click('.scard[data-id=guard]');await p.click('.scard[data-id=mungchi]');await p.click('#okBtn');await snap('elimok');await p.click('#fbGo');
await talkAll([0]);
await h('clock');await p.click('.opt[data-i="2"]');await p.click('#fbGo');await p.click('.scard[data-id=sua]');await p.click('#okBtn');await p.click('#fbGo');await talkAll();
await h('note');await p.click('.opt[data-i="1"]');await p.click('#fbGo');await talkAll();
await h('elev');await p.click('.opt[data-i="0"]');await p.click('#fbGo');await p.click('.scard[data-id=minjae]');await p.click('#okBtn');await p.click('#fbGo');
console.log('r_elev+ready',await talkAll([3]));
await h('plant');await snap('decoy');
await p.click('#accBtn',{force:true});await p.click('.scard[data-id=junho]');await p.click('.opt[data-i="1"]');await p.click('#fbGo');
console.log('end lines',await talkAll([0,3,9,12]));
await snap('end');
console.log(tag,'errors',errs);await p.close();}
await b.close();})();
