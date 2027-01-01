// 최종 사건(20) 테스트. 실행: node t27.js [스크린샷 폴더]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const OUT=process.argv[2]||'/tmp/c20';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();
await Promise.all([[1024,768,'L'],[768,1024,'P']].map(async([W,H,tag])=>{
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;const s=Array.from({length:19},(_,i)=>i+1),st={};s.forEach(i=>st[i]=3);localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:s,stars:st,auto:false,ch:5}))}});
await p.goto('file://'+path.join(__dirname,'../detective-game/index.html'));await p.waitForTimeout(500);
const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:`${OUT}/${tag}_${n}.png`})};
let shot=0;const talk=async(caps=[])=>{let i=0;while(await p.isVisible('#actors')&&!(await p.isVisible('#modal.on'))){if(caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
const ans=async(k,i,s)=>{await h(k);if(s)await snap('pz_'+k);await p.click(`.opt[data-i="${i}"]`);await p.click('#fbGo');await talk()};
await snap('title');await p.click('#cases5 .case[data-c="20"]');
console.log(tag,'intro',await talk([0,1,4]));await snap('explore');
for(const k of ['clock','tree','field','stone']){await h(k);await p.waitForTimeout(80)}
await ans('window',1,1);await ans('bell',0,1);await ans('locker',0,1);await ans('bag',0,1);await ans('train',2,1);
await p.click('#accBtn',{force:true});await snap('place');
await p.click('.pspot[data-i="0"]');for(const i of [3,1])await p.click(`.pspot[data-i="${i}"]`);await snap('place_mid');await p.click('.pspot[data-i="2"]');await snap('place_ok');await p.click('#fbGo');
await p.click('.ev[data-k=train]');await snap('def1');await p.click('.ev[data-k=bag]');await p.click('#fbGo');
await p.click('.ev[data-k=window]');await snap('def2');await p.click('#fbGo');await p.click('.ev[data-k=locker]');await snap('def3');await p.click('#fbGo');
await p.click('.scard[data-id=doyun]');await snap('ask');await p.click('.scard[data-id=bom]');await p.click('#fbGo');
console.log(tag,'end',await talk([0,6,7,9,11,12,13,15,17,18]));await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}));
await b.close()})();
