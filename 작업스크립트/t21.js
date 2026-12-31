const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;const s=[1,2,3,4,5,6,7,8,9,10,11,12,13,14],st={};s.forEach(i=>st[i]=3);localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:s,stars:st,auto:false,ch:4}))}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(700);
const snap=async n=>{await p.waitForTimeout(400);await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c15/${tag}_${n}.png`})};
let shot=0;const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')&&!(await p.isVisible('#modal.on'))){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await snap('title');await p.click('#cases4 .case[data-c="15"]');
console.log(tag,'pro+intro',await talkAll([0,4]));
await snap('explore');
await h('bell');await p.waitForTimeout(300);await talkAll();
for(const [k,a,n] of [['letter',1,'pz_letter'],['code',0,'pz_code'],['thread',0,'pz_thread'],['parcel',1,'pz_parcel'],['stamps',0,'pz_stamps']]){await h(k);await snap(n);await p.click(`.opt[data-i="${a}"]`);await p.click('#fbGo');console.log(tag,k,await talkAll())}
await snap('combo');await p.click('.scard[data-id=seola]');await p.click('#okBtn');await snap('combo_wrong');await p.click('.scard[data-id=seola]');await p.click('.scard[data-id=eunchan]');await p.click('#okBtn');await p.click('#fbGo');console.log(tag,'combo',await talkAll());
await snap('ready');
await p.click('#accBtn',{force:true});await snap('cipher');
let first=true;for(const n of [14,15,17,18]){if(first){await p.click(`#copts .opt[data-v="${n}"]`);await snap('cipher_wrong');first=false}await p.click(`#copts .opt[data-v="${n-5}"]`)}
await snap('cipher_done');await p.click('#fbGo');
await snap('rebut');await p.click('.ev[data-k=stamps]');await p.click('.ev[data-k=thread]');await snap('rebut_ok');await p.click('#fbGo');
console.log(tag,'end',await talkAll([0,3,6]));
await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}
await b.close()})();
