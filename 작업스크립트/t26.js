// 사건 19 테스트. 실행: node t26.js [스크린샷 폴더]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const OUT=process.argv[2]||'/tmp/c19';fs.mkdirSync(OUT,{recursive:true});
(async()=>{const b=await chromium.launch();
await Promise.all([[1024,768,'L'],[768,1024,'P']].map(async([W,H,tag])=>{
const p=await b.newPage({viewport:{width:W,height:H}});p.setDefaultTimeout(8000);
const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('requestfailed',r=>errs.push('FAIL '+r.url()));
await p.addInitScript(()=>{if(!sessionStorage.x){sessionStorage.x=1;const s=Array.from({length:18},(_,i)=>i+1),st={};s.forEach(i=>st[i]=3);localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:s,stars:st,auto:false,ch:5}))}});
await p.goto('file://'+path.join(__dirname,'../detective-game/index.html'));await p.waitForTimeout(500);
const snap=async n=>{await p.waitForTimeout(450);await p.screenshot({path:`${OUT}/${tag}_${n}.png`})};
let shot=0;const talk=async(caps=[])=>{let i=0;while(await p.isVisible('#actors')&&!(await p.isVisible('#modal.on'))){if(caps.includes(i))await snap('t'+(shot++));await p.click('#nextBtn');i++}return i};
const h=k=>p.click(`#scene .hot[data-k=${k}] .hit`,{force:true});
const ans=async(k,i,s)=>{await h(k);if(s)await snap('pz_'+k);await p.click(`.opt[data-i="${i}"]`);await p.click('#fbGo');await talk()};
await snap('title');await p.click('#cases5 .case[data-c="19"]');
console.log(tag,'intro',await talk([0,1,6]));await snap('explore');
for(const k of ['lamp','boat','gull','pool']){await h(k);await p.waitForTimeout(80)}
await ans('door',1,1);await ans('box',1,1);await ans('mirror',0,1);await ans('scale',0,1);await ans('stall',1,1);
await p.click('#accBtn',{force:true});await snap('weigh');
const prl=async(i,n)=>{for(let k=0;k<n;k++)await p.click(`.prl[data-i="${i}"]`)};
// 잘못된 방법: 1개씩 두 번 -> 후보가 여러 개 남아야 함
await prl(0,1);await p.click('#okBtn');await prl(1,2);await p.click('#okBtn');await p.click('#okBtn');
let stuck=0;for(let i=0;i<9;i++){await p.click(`.prl[data-i="${i}"]`);if(!(await p.isVisible('#fbGo')))stuck++}
console.log(tag,'운으로 못 맞힘',stuck===9);await snap('weigh_bad');
// 다시 시작해서 3개씩 묶기
await p.click('#rsBtn');
for(const i of [0,1,2])await prl(i,1);for(const i of [3,4,5])await prl(i,2);await p.click('#okBtn');await snap('weigh1');
const html=await p.textContent('#wLog');const grp=/같아요/.test(html)?[6,7,8]:/왼쪽이/.test(html)?[0,1,2]:[3,4,5];
for(const i of [0,1,2])await prl(i,2);for(const i of [3,4,5])await prl(i,1);
await prl(grp[0],1);await prl(grp[1],2);await p.click('#okBtn');await snap('weigh2');
const l2=(await p.$$eval('#wLog li',e=>e[1].textContent));const f=/같아요/.test(l2)?grp[2]:/왼쪽이/.test(l2)?grp[0]:grp[1];
await p.click(`.prl[data-i="${f}"]`);await snap('weigh_ok');console.log(tag,'log',html,'|',l2);await p.click('#fbGo');
await p.click('.scard[data-id=sua]');await snap('ask');await p.click('.scard[data-id=junho]');await p.click('#fbGo');
console.log(tag,'reveal',await talk([0,1,4]));await snap('code');await p.click('.opt[data-i="1"]');await p.click('#fbGo');
console.log(tag,'end',await talk([0,5]));await snap('end');await p.click('#toTitleBtn');await snap('title2');
console.log(tag,'errors',errs);await p.close()}));
await b.close()})();
