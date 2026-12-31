const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P']]){
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:[1,2,3,4,5,6,7,8,9],stars:{1:3,2:3,3:2,4:3,5:3,6:3,7:3,8:3,9:3},auto:false,ch:3}))}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(700);
const snap=async n=>{await p.waitForTimeout(400);await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c10/${tag}_${n}.png`})};
let shot=0;const talkAll=async(caps)=>{let i=0;while(await p.isVisible('#actors')){if(caps&&caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=async k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
await snap('title');await p.click('#cases3 .case[data-c="10"]');
console.log(tag,'intro',await talkAll([0,5]));
await snap('explore');
await h('loupe');await p.waitForTimeout(300);await talkAll();
for(const [k,a,n] of [['beakers',2,'pz_beak'],['scale',1,'pz_scale'],['magnet',1,'pz_mag'],['board',1,'pz_board'],['wrapper',0,'pz_wrap']]){await h(k);await snap(n);await p.click(`.opt[data-i="${a}"]`);await p.click('#fbGo');console.log(tag,k,await talkAll())}
await snap('ready');
await p.click('#accBtn',{force:true});await snap('grid');
const cell=(r,j)=>p.click(`.lc[data-r=${r}][data-j="${j}"]`);
await cell('minji',0);await cell('junho',1);await cell('junho',1);await p.click('#okBtn');await snap('grid_wrong');
await cell('junho',2);await cell('sua',1);await cell('minjae',3);await p.click('#okBtn');await snap('grid_ok');await p.click('#fbGo');
await snap('ask');await p.click('.scard[data-id=sua]');await p.click('.scard[data-id=minjae]');await snap('ask_ok');await p.click('#fbGo');
console.log(tag,'end',await talkAll([3,6,8,9]));
await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}
await b.close()})();
