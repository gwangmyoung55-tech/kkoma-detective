// 전체화면 버튼 테스트. 실행: node t24.js [스크린샷 폴더]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),assert=require('assert');
const OUT=process.argv[2]||'/tmp/full';fs.mkdirSync(OUT,{recursive:true});
const URL='file://'+path.join(__dirname,'../detective-game/index.html');
(async()=>{const b=await chromium.launch();
for(const [W,H] of [[1024,768],[768,1024],[1280,800],[390,844]]){
 const p=await b.newPage({viewport:{width:W,height:H}}),errs=[];p.setDefaultTimeout(8000);p.on('pageerror',e=>errs.push(e.message));
 await p.addInitScript(()=>localStorage.setItem('kkoma-detective-v1',JSON.stringify({solved:[1],stars:{1:3},auto:false,ch:1})));
 await p.goto(URL);await p.waitForTimeout(500);
 const fs=()=>p.evaluate(()=>!!document.fullscreenElement),to=v=>p.waitForFunction(v=>!!document.fullscreenElement===v&&document.querySelector('#fsBtn').classList.contains('on')===v,v);
 await p.screenshot({path:`${OUT}/${W}_title.png`});
 await p.click('#fsBtn');await to(true);assert.equal(await p.innerText('#fsBtn'),'작게 보기');
 await p.click('#c1');await p.waitForTimeout(400);assert(await fs(),'사건을 시작해도 유지');
 await p.screenshot({path:`${OUT}/${W}_game.png`});
 await p.click('#noteBtn');assert(await p.isVisible('#modal.on'));await p.click('#closeBtn');
 await p.click('#fsBtn2');await to(false);await p.click('#fsBtn2');await to(true);
 await p.evaluate(()=>document.exitFullscreen());await to(false); // Esc로 나간 것과 같음
 console.log(W,'bar',await p.evaluate(()=>document.querySelector('.bar').offsetHeight),'errors',errs);assert(!errs.length);await p.close()}
// 지원 안 하는 기기 / 거절하는 기기
for(const mode of ['none','deny']){const p=await b.newPage();
 await p.addInitScript(m=>{if(m==='none')Object.defineProperty(Document.prototype,'fullscreenEnabled',{get:()=>false}),Object.defineProperty(Document.prototype,'webkitFullscreenEnabled',{get:()=>false});else Element.prototype.requestFullscreen=()=>Promise.reject(new TypeError('no'))},mode);
 await p.goto(URL);if(mode==='none')assert(!await p.isVisible('#fsBtn'));else{await p.click('#fsBtn');await p.waitForSelector('#modal.on');assert(!await p.isVisible('#fsBtn'))}
 console.log(mode,'ok');await p.close()}
await b.close()})().catch(e=>{console.error(e);process.exit(1)});
