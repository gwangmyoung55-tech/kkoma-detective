const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;const s=[1,2,3,4,5,6,7,8,9,10,11,12,13],st={};s.forEach(i=>st[i]=3);localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:s,stars:st,auto:false,ch:4}))}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(700);
const snap=async n=>{await p.waitForTimeout(400);await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c14/${tag}_${n}.png`})};
let shot=0;const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')&&!(await p.isVisible('#modal.on'))){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await snap('title');await p.click('#cases4 .case[data-c="14"]');
console.log(tag,'pro+intro',await talkAll([0,4]));
await snap('explore');
await h('ice');await p.waitForTimeout(300);await talkAll();
for(const [k,a,n] of [['box',1,'pz_box'],['skates',1,'pz_skates'],['mittens',0,'pz_mit'],['cocoa',1,'pz_cocoa'],['bench',1,'pz_bench']]){await h(k);await snap(n);await p.click(`.opt[data-i="${a}"]`);await p.click('#fbGo');console.log(tag,k,await talkAll())}
await snap('ready');
await p.click('#accBtn',{force:true});await snap('rebut');await p.click('.ev[data-k=bench]');await p.click('.ev[data-k=skates]');await snap('rebut_ok');await p.click('#fbGo');
await snap('truth');await p.click('.tstmt[data-i="0"]');await p.click('.tstmt[data-i="1"]');await p.click('.tstmt[data-i="2"]');await p.click('#okBtn');await snap('truth_wrong');
await p.click('.tstmt[data-i="1"]');await p.click('.tstmt[data-i="2"]');await p.click('#okBtn');await snap('truth_ok');await p.click('#fbGo');
await snap('ask');await p.click('.scard[data-id=minji]');await p.click('.scard[data-id=sua]');await p.click('#fbGo');
console.log(tag,'end',await talkAll([0,1,5,7]));
await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}
await b.close()})();
