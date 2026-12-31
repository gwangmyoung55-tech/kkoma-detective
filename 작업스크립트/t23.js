// 사건 17 테스트. 실행: node t23.js [스크린샷 폴더]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const OUT=process.argv[2]||'/tmp/c17';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();
await Promise.all([[1024,768,'L'],[768,1024,'P']].map(async([W,H,tag])=>{
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;const s=Array.from({length:16},(_,i)=>i+1),st={};s.forEach(i=>st[i]=3);localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:s,stars:st,auto:false,ch:5}))}});
await p.goto('file://'+path.join(__dirname,'../detective-game/index.html'));await p.waitForTimeout(500);
const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:`${OUT}/${tag}_${n}.png`})};
let shot=0;const talk=async(caps=[])=>{let i=0;while(await p.isVisible('#actors')&&!(await p.isVisible('#modal.on'))){if(caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
const ans=async(k,i,s)=>{await h(k);if(s)await snap('pz_'+k);await p.click(`.opt[data-i="${i}"]`);await p.click('#fbGo');await talk()};
await snap('title');await p.click('#cases5 .case[data-c="17"]');
console.log(tag,'pro+intro',await talk([0,1,4,8,9]));await snap('explore');
for(const k of ['window','door','suitcase','frame']){await h(k);await p.waitForTimeout(80)}
await ans('clock',1,1);await ans('bag',1,1);await ans('cart',0,1);await ans('paws',0,1);await ans('seats',1,1);
await p.click('#accBtn',{force:true});await snap('seat');
const put=async(f,s)=>{await p.click(`.sfr[data-p=${f}]`);await p.click(`.sseat[data-s="${s}"]`)};
await p.click('#okBtn');
await put('minji','0a');await put('minjae','1a');await put('sua','2w');await put('junho','3w');await put('rina','3a');await p.click('#okBtn');await snap('seat_wrong');
await put('junho','2w');await put('sua','1w');await put('rina','2a');
const seats=await p.$$eval('.sseat.full',e=>e.length);await p.click('#okBtn');await snap('seat_ok');await p.click('#fbGo');
await p.click('.scard[data-id=junho]');await snap('ask');await p.click('.scard[data-id=kong]');await p.click('#fbGo');
console.log(tag,'seats',seats,'end',await talk([0,2,9,10]));await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}));
await b.close()})();
