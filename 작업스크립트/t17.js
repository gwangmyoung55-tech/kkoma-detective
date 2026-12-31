const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:[1,2,3,4,5,6,7,8,9,10],stars:{1:3,2:3,3:2,4:3,5:3,6:3,7:3,8:3,9:3,10:3},auto:false,ch:3}))}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(700);
const snap=async n=>{await p.waitForTimeout(400);await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c11/${tag}_${n}.png`})};
let shot=0;const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await snap('title');await p.click('#cases3 .case[data-c="11"]');
console.log(tag,'intro',await talkAll([0,3,8]));
await snap('explore');
await h('case');await p.waitForTimeout(300);await talkAll();
for(const [k,a,n] of [['board',1,'pz_board'],['ticket',0,'pz_ticket'],['punch',1,'pz_punch'],['shelf',2,'pz_shelf'],['watch',1,'pz_watch']]){await h(k);await snap(n);await p.click(`.opt[data-i="${a}"]`);await p.click('#fbGo');console.log(tag,k,await talkAll())}
await snap('ready');
await p.click('#accBtn',{force:true});await snap('tl');
const pick=(i,m)=>p.click(`.tlr[data-i="${i}"] .pill2[data-m="${m}"]`);
await pick(0,150);await snap('tl_wrong');await pick(0,160);await pick(1,170);await pick(2,170);await pick(3,175);await p.waitForTimeout(900);await snap('tl_done');
await p.click('#tlq .scard[data-id=sua]');await snap('tl_bad');await p.click('#tlq .scard[data-id=junho]');await snap('tl_ok');await p.click('#fbGo');
console.log(tag,'end',await talkAll([3,6,7,8,10]));
await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}
await b.close()})();
