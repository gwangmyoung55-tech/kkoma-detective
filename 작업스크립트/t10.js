const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch({args:['--use-fake-ui-for-media-stream','--use-fake-device-for-media-stream']});
for(const [W,H,tag] of [[1024,768,'L'],[768,1024,'P'],[390,844,'S']]){
const ctx=await b.newContext({viewport:{width:W,height:H}});await ctx.grantPermissions(['microphone']);
const p=await ctx.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
await p.addInitScript(()=>{window.__V=[];const A=window.Audio;window.Audio=function(s){window.__V.push(s);return new A(s)}});
await p.goto('file:///home/user/detective-game/index.html');await p.waitForTimeout(600);
await p.click('#myBtn');await p.waitForTimeout(300);
console.log(tag,'lines',await p.textContent('#myCnt'),'tabs',await p.$$eval('.stab',x=>x.length));
await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c9/st_${tag}.png`});
// record first hana line
await p.click('.srow:first-child .rec');await p.waitForTimeout(1500);console.log(tag,'msg',await p.textContent('#smsg'));
await p.click('.srow:first-child .rec');await p.waitForTimeout(700);
console.log(tag,'after rec',await p.textContent('#myCnt'),await p.textContent('#smsg'));
// file into kong tab
await p.click('.stab[data-w=kong]');await p.setInputFiles('#sFile',[]).catch(()=>{});
await p.click('.srow:first-child .file');
await p.setInputFiles('#sFile','/tmp/claude-0/s/081042030113/scratchpad/el/voice/c2_end_05.mp3');await p.waitForTimeout(300);
console.log(tag,'after file',await p.textContent('#myCnt'));
await p.setInputFiles('#sMany',['/tmp/claude-0/s/081042030113/scratchpad/el/voice/c1_intro_01.mp3','/tmp/claude-0/s/081042030113/scratchpad/el/c9x.mp3'].filter(f=>fs.existsSync(f)));await p.waitForTimeout(300);
console.log(tag,'many',await p.textContent('#smsg'),await p.textContent('#myCnt'));
await p.screenshot({path:`/tmp/claude-0/s/081042030113/scratchpad/c9/st2_${tag}.png`});
await p.click('#closeBtn');
// reload to test persistence and in-game use
await p.reload();await p.waitForTimeout(800);
await p.evaluate(()=>window.__V=[]);await p.click('#c1');await p.waitForTimeout(400);
console.log(tag,'first play',(await p.evaluate(()=>window.__V))[0].slice(0,30));
errs.length&&console.log(tag,'ERR',errs);await ctx.close()}
await b.close()})();
