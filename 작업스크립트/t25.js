// 사건 18 테스트. 실행: node t25.js [스크린샷 폴더]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const OUT=process.argv[2]||'/tmp/c18';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();
await Promise.all([[1024,768,'L'],[768,1024,'P']].map(async([W,H,tag])=>{
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;const s=Array.from({length:17},(_,i)=>i+1),st={};s.forEach(i=>st[i]=3);localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:s,stars:st,auto:false,ch:5}))}});
await p.goto('file://'+path.join(__dirname,'../detective-game/index.html'));await p.waitForTimeout(500);
const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:`${OUT}/${tag}_${n}.png`})};
let shot=0;const talk=async(caps=[])=>{let i=0;while(await p.isVisible('#actors')&&!(await p.isVisible('#modal.on'))){if(caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
const ans=async(k,i,s)=>{await h(k);if(s)await snap('pz_'+k);await p.click(`.opt[data-i="${i}"]`);await p.click('#fbGo');await talk()};
await snap('title');await p.click('#cases5 .case[data-c="18"]');
console.log(tag,'intro',await talk([0,2,6]));await snap('explore');
for(const k of ['arch','willow','tulip','roses']){await h(k);await p.waitForTimeout(80)}
await ans('board',1,1);await ans('sign',0,1);await ans('rose',0,1);await ans('can',1,1);await ans('fountain',2,1);
await p.click('#accBtn',{force:true});await snap('route');
const cell=c=>p.click(`#mzBox .mcell[data-c="${c}"]`);
await cell('0,3');await snap('route_wrong');
for(const c of ['0,4','2,4','2,3','4,0','4,1','2,1','0,1','5,1'])await cell(c);await snap('route_mid');
for(const c of ['5,4','3,0','3,3','4,3'])await cell(c);await snap('route_ok');await p.click('#fbGo');
await p.click('.scard[data-id=sua]');await snap('ask');await p.click('.scard[data-id=minjae]');await p.click('#fbGo');
await p.click('.ev[data-k=can]');await snap('rebut');await p.click('.ev[data-k=sign]');await p.click('#fbGo');
console.log(tag,'end',await talk([0,1,7,8,10]));await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}));
await b.close()})();
