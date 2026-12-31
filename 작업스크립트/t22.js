const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;const s=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15],st={};s.forEach(i=>st[i]=3);localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:s,stars:st,auto:false,ch:4}))}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(700);
const snap=async n=>{await p.waitForTimeout(400);await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c16/${tag}_${n}.png`})};
let shot=0;const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')&&!(await p.isVisible('#modal.on'))){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await snap('title');await p.click('#cases4 .case[data-c="16"]');
console.log(tag,'pro+intro',await talkAll([2,6,8]));
await snap('explore');
await h('clock');await p.waitForTimeout(300);await talkAll();
for(const [k,a,n] of [['stage',1,'pz_stage'],['glove',2,'pz_glove'],['gear',1,'pz_gear'],['door',0,'pz_door'],['postcard',1,'pz_post']]){await h(k);await snap(n);await p.click(`.opt[data-i="${a}"]`);await p.click('#fbGo');console.log(tag,k,await talkAll())}
await snap('ready');
await p.click('#accBtn',{force:true});await snap('d1');await p.click('.ev[data-k=stage]');await snap('d1_wrong');await p.click('.ev[data-k=glove]');await p.click('#fbGo');
await snap('d2');await p.click('.ev[data-k=postcard]');await p.click('#fbGo');
await p.click('.ev[data-k=door]');await snap('d3_ok');await p.click('#fbGo');
await snap('ask');await p.click('.scard[data-id=eunchan]');await snap('ask_wrong');await p.click('.scard[data-id=grandpa]');await p.click('#fbGo');
console.log(tag,'end',await talkAll([1,4,8,12,14]));
await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}
await b.close()})();
