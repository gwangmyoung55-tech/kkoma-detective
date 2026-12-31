p='/home/user/detective-game/index.html';s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
c9=open('/tmp/claude-0/s/081042030113/scratchpad/ch3/case9.js').read().rstrip()
# insert case 9 after case 8
a="'av_guard_moved','av_baker_surprised','av_teacher']\n}\n"
R(a,a.rstrip('\n')+',\n'+c9+'\n')
# characters
R(" stationer:{n:'문구점 사장님',bg:'#fff0c2'},"," stationer:{n:'문구점 사장님',bg:'#fff0c2'},\n curator:{n:'관장님',bg:'#eadcf0'},\n rina:{n:'리나',bg:'#d8efe6'},\n phantom:{n:'괴도 달그림자',bg:'#cfd6ee'},\n attendant:{n:'역무원 언니',bg:'#dbe4f5'},")
R("const AVX=new Set(['junho_sad',","const AVX=new Set(['curator_worried','rina_surprised','rina_laugh','attendant_flustered','junho_sad',")
R("const VP={baker:[1.12,1],","const VP={curator:[.95,.92],rina:[1.2,1.02],phantom:[1.05,1.1],attendant:[1.1,1.03],baker:[1.12,1],")
R("const SWHO=['hana','kong','minji','junho','sua','minjae','mungchi','guard','star','teacher','baker','magpie','librarian','stationer'];",
  "const SWHO=['hana','kong','minji','junho','sua','minjae','mungchi','guard','star','teacher','baker','magpie','librarian','stationer','curator','rina','phantom','attendant'];")
# items
R("const ITEMS={","const ITEMS={"+",".join(f"{k}:'img/it_{k}.webp'" for k in ['notice','mask','disguise','tophat','mint','wrapper','moon1','moon2','moon3','tooth','slippers','guestbook','flashlight','sign','footprint','crystal','scale','beakers','magnet','loupe','chart','train','ticket','tcard','punch','watch','cap'])+",")
# prologue3
R(" prologue2:["," prologue3:[\n  ['guard','하나야, 별 탐정단 1기가 너희에게 줄 선물을 준비했단다.',{ex:'star'}],\n  ['guard','오늘부터 하나와 친구들이 바로 별 탐정단 2기야! 우리 동네를 잘 부탁한다.',{ex:'star'}],\n  ['hana','와! 별 탐정단 2기! 민지, 준호, 수아, 민재, 콩이까지 모두 함께예요!',{pose:'cheer'}],\n  ['curator','안녕, 꼬마탐정들. 나는 새로 문을 연 별빛 어린이 박물관의 관장이란다. 오늘 개관식에 너희를 초대하고 싶구나.'],\n  ['curator','그리고 이 아이는 내 손녀 리나야. 이번에 우리 동네로 전학을 왔단다.'],\n  ['rina','...안녕. 나는 리나야. 마술을 좋아해.'],\n  ['kong','리나가 카드를 촤라락 섞는 솜씨가 엄청나! 야옹~',{ex:'wink'}],\n  ['curator','그런데 큰일이야. 오늘 아침 박물관 진열장에 이런 카드가 꽂혀 있었단다.',{ex:'worried',cg:'img/cg_notice.jpg'}],\n  ['phantom','\"오늘 오후 3시, 티라노사우루스의 이빨을 빌려 가겠다. 나는 이미 너희 사이에 있다. - 괴도 달그림자\"',{cg:'img/cg_notice.jpg'}],\n  ['hana','괴도라고?! 별 탐정단 2기, 첫 번째 출동이야!',{pose:'cheer'}]],\n prologue2:[")
R("if(sc==='prologue'||sc==='prologue2')return runScript('intro');","if(sc==='prologue'||sc==='prologue2'||sc==='prologue3')return runScript('intro');")
R("runScript(n===1&&!save.solved.includes(1)?'prologue':n===5&&!save.solved.includes(5)?'prologue2':'intro');","runScript(n===1&&!save.solved.includes(1)?'prologue':n===5&&!save.solved.includes(5)?'prologue2':n===9&&!save.solved.includes(9)?'prologue3':'intro');")
R(" if(n>=5&&save.ch!==2){save.ch=2;store()}"," {const cc=CASES[n].ch||1;if(save.ch!==cc){save.ch=cc;store()}}")
R(" COMMON.prologue2.forEach((l,i)=>add('c5_prologue2_'+p2(i+1),l[0],l[1],'2장 시작 이야기'));"," COMMON.prologue2.forEach((l,i)=>add('c5_prologue2_'+p2(i+1),l[0],l[1],'2장 시작 이야기'));\n COMMON.prologue3.forEach((l,i)=>add('c9_prologue3_'+p2(i+1),l[0],l[1],'3장 시작 이야기'));")
# state: part flags not needed. combo + lie + helpers
R("function afterFound(k){","""function combo(k){const c=C(),o=c.combo[k];
 if(S.found[o])return elim(Object.assign({},c.comboElim,{key:k}));
 S.found[k]=true;beep(1);closeM();renderGame();runScript('r_'+k+'_wait');
}
function lieStep(){
 const c=C(),L=c.lie;
 modal(`<div class="lead"><div class="av sm">${face('hana','determined')}</div><p>${L.lead}</p></div><div class="stmts">${L.stmts.map(([w,t],i)=>`<button class="stmt" data-i="${i}"><div class="av">${face(w)}</div><p><b>${CH[w].n}</b>"${t}"</p></button>`).join('')}</div><h3 class="q">거짓말을 하는 사람은 누구일까요?</h3>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 $('#readBtn').onclick=()=>say(L.lead+' '+L.stmts.map(([w,t])=>CH[w].n+'. '+t).join(' '),'hana');
 $('#hintBtn').onclick=()=>fb(L.hint1,true);
 $('#mb').querySelectorAll('.stmt').forEach(b=>b.onclick=()=>{
  if(+b.dataset.i!==L.liar){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(L.wrong1,false)}
  beep(1);evStep();
 });
}
function evStep(){
 const c=C(),L=c.lie,cl=c.clues.filter(x=>S.found[x.k]);let done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${L.q2}</p></div><div class="evs">${cl.map(x=>`<button class="ev" data-k="${x.k}"><b>${x.c}</b>${x.t}</button>`).join('')}</div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 $('#readBtn').onclick=()=>say(L.q2,'hana');
 $('#hintBtn').onclick=()=>{if(!done)fb(L.hint2,true)};
 $('#mb').querySelectorAll('.ev').forEach(b=>b.onclick=()=>{
  if(done)return;
  if(b.dataset.k!==L.ev){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(L.wrong2,false)}
  done=true;b.classList.add('good');beep(1);fb(L.right,true,L.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};
 });
}
function footPic(){let g='';for(let i=0;i<5;i++)g+=`<rect x="${20+i*56}" y="150" width="56" height="26" fill="${i%2?'#fff6dc':'#ffe39a'}" stroke="#b48a2c" stroke-width="2"/><text x="${48+i*56}" y="169" text-anchor="middle" font-size="15" fill="#7a5a12">4cm</text>`;
 return `<svg viewBox="0 0 320 190" width="320" height="190" style="display:block;margin:0 auto;font-family:inherit"><rect x="6" y="6" width="308" height="178" rx="16" fill="#f3e2bd"/><path d="M28 75 C28 40 70 30 120 34 C170 38 205 40 250 44 C285 47 298 62 298 78 C298 96 282 108 250 110 C205 113 175 112 120 118 C70 124 28 110 28 75Z" fill="#d9bf8a" stroke="#a8874c" stroke-width="3"/>${[60,95,130,165,200,235,265].map(x=>`<rect x="${x}" y="58" width="18" height="38" rx="6" fill="#c5a56c"/>`).join('')}<line x1="20" y1="132" x2="20" y2="148" stroke="#7a5a12" stroke-width="3"/><line x1="300" y1="132" x2="300" y2="148" stroke="#7a5a12" stroke-width="3"/><line x1="20" y1="140" x2="300" y2="140" stroke="#7a5a12" stroke-width="2" stroke-dasharray="6 5"/>${g}</svg>`}
const MOON=[3,4,2];
function moHave(){return [9,10,11].filter(i=>save.solved.includes(i)).map(i=>i-8)}
function moonArt(have){return '<div class="moons">'+[1,2,3].map(i=>have.includes(i)?`<div class="mc"><img src="img/it_moon${i}.webp" alt="달 카드 ${i}"><b>${MOON[i-1]}</b></div>`:`<div class="mc q"><span>?</span></div>`).join('')+'</div>'}
const jo=(n,a,b)=>n+([0,1,3,6,7,8].includes(n%10)?a:b);
function afterFound(k){""")
# accuse -> lie
R("function accuse(){\n const c=C();","function accuse(){\n const c=C();if(c.lie)return lieStep();")
# CSS
R(".cases[hidden]{display:none}",""".cases[hidden]{display:none}
#title.ch3{background:linear-gradient(90deg,rgba(12,18,44,.05) 0,rgba(12,18,44,.3) 40%,rgba(12,18,44,.82) 68%),url(img/bg_title3.jpg) center/cover var(--navy)}#title.ch3 .hero{visibility:hidden}
.stmts{display:grid;gap:10px}.stmt{display:flex;gap:12px;align-items:center;text-align:left;padding:10px 14px;border-radius:20px;background:#fff;border:4px solid var(--line);box-shadow:0 4px 0 var(--line);font-size:19px;line-height:1.45}.stmt .av{flex:0 0 72px;width:72px;height:72px}.stmt p{margin:0}.stmt b{display:block;font-weight:400;color:var(--navy2);font-size:17px}.stmt.bad,.ev.bad{animation:shake .4s}
.evs{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px}.ev{text-align:left;padding:10px 14px;border-radius:18px;background:#fffdf3;border:4px solid #e6d3a4;box-shadow:0 4px 0 #e6d3a4;font-size:16px;line-height:1.4}.ev b{display:block;font-weight:400;font-size:19px;color:var(--coralD)}.ev.good{border-color:#2f9e63;background:#e9f8ef}
.gb{width:min(100%,330px);margin:0 auto;padding:12px 18px;background:#fffdf5;border:3px solid #d9c7a0;border-radius:10px;font-size:22px;letter-spacing:4px;color:#6b5a44;line-height:1.7}.gb div{border-bottom:2px dashed #e3d6b8}.gb div:last-child{color:#5a7bb0;text-shadow:5px 0 2px rgba(90,123,176,.45)}
.moons{display:flex;gap:10px;justify-content:center}.mc{position:relative;width:min(30%,92px);aspect-ratio:285/420}.mc img{width:100%;display:block}.mc b{position:absolute;left:0;right:0;top:44%;transform:translateY(-50%);text-align:center;font-weight:400;font-size:clamp(26px,4vw,40px);color:#1d2b55}.mc.q{border:3px dashed rgba(255,255,255,.5);border-radius:10px;display:grid;place-items:center;color:rgba(255,255,255,.6);font-size:32px;background:rgba(255,255,255,.08)}
#emap .moons .mc{width:120px}#emap .mc.q{border-color:#c9bba6;color:#b8a990;background:#efe4cf}""")
# title tabs
R('<button class="chtab" id="tab2">2장<small id="tab2s">잃어버린 친구들</small></button></div>','<button class="chtab" id="tab2">2장<small id="tab2s">잃어버린 친구들</small></button><button class="chtab" id="tab3">3장<small id="tab3s">달그림자의 예고장</small></button></div>')
R('<div class="cases" id="cases2" hidden></div>','<div class="cases" id="cases2" hidden></div>\n   <div class="cases" id="cases3" hidden></div>')
R("$('#tab2').onclick=()=>{save.ch=2;store();renderTitle()};","$('#tab2').onclick=()=>{save.ch=2;store();renderTitle()};\n$('#tab3').onclick=()=>{save.ch=3;store();renderTitle()};")
R("const CH2=[","const CH3=[[9,'사건 9. 예고장과 사라진 공룡 이빨','th_museum.jpg'],[10,'사건 10. 사라진 무지개 결정','th_lab.jpg'],[11,'사건 11. 은하 열차의 행방','th_station.jpg'],[12,'최종 사건. 달그림자의 정체','th_moonhall.jpg']];\nconst CH2=[")
old_rt_head=""" const sv=save.solved,ch2ok=sv.includes(4),ch=ch2ok&&save.ch===2?2:1;
 $('#tab1').classList.toggle('on',ch===1);$('#tab2').classList.toggle('on',ch===2);$('#tab2').disabled=!ch2ok;$('#tab2s').textContent=ch2ok?'잃어버린 친구들':'1장을 끝내면 열려요';
 $('#title').classList.toggle('ch2',ch===2);$('#cases1').hidden=ch===2;$('#cases2').hidden=ch!==2;
 $('#tsub').textContent=ch===2?'별 탐정단 1기 친구들을 찾아라!':'수수께끼의 별 탐정이 숨긴 보물을 찾아라!';
"""
new_rt_head=""" const sv=save.solved,ch2ok=sv.includes(4),ch3ok=sv.includes(8),ch=ch3ok&&save.ch===3?3:ch2ok&&save.ch===2?2:1;
 [1,2,3].forEach(i=>$('#tab'+i).classList.toggle('on',ch===i));$('#tab2').disabled=!ch2ok;$('#tab2s').textContent=ch2ok?'잃어버린 친구들':'1장을 끝내면 열려요';$('#tab3').disabled=!ch3ok;$('#tab3s').textContent=ch3ok?'달그림자의 예고장':'2장을 끝내면 열려요';
 $('#title').classList.toggle('ch2',ch===2);$('#title').classList.toggle('ch3',ch===3);$('#cases1').hidden=ch!==1;$('#cases2').hidden=ch!==2;$('#cases3').hidden=ch!==3;
 $('#tsub').textContent=ch===3?'괴도 달그림자의 정체를 밝혀라!':ch===2?'별 탐정단 1기 친구들을 찾아라!':'수수께끼의 별 탐정이 숨긴 보물을 찾아라!';
 if(ch===3){
  const have=moHave();$('#mapH').textContent='괴도가 남긴 달 카드';$('#tmap').innerHTML=moonArt(have);$('#mapN').textContent=have.length+'/3';
  const hs=[9,10,11].filter(i=>sv.includes(i)&&CASES[i]).map(i=>CASES[i].star);
  $('#starHints').textContent=hs.length?hs.join(' · '):'괴도 달그림자는 사건마다 달 카드와 작은 흔적을 남겨요.';
  $('#cases3').innerHTML=CH3.map(([i,t,th])=>{const c=CASES[i],open=!!c&&(i===9||(i===12?[9,10,11].every(k=>sv.includes(k)):sv.includes(i-1)));
   return `<button class="case${open?'':' lock'}${i===12?' fin':''}" data-c="${i}" ${open?'':'disabled'}><img class="th" src="img/${th}" alt=""><span><b>${t}</b><small>${!c?'곧 열려요 · 준비 중':open?c.sub:i===12?'달 카드를 모두 모으면 열려요':`사건 ${jo(i-1,'을','를')} 해결하면 열려요`}</small></span><span class="go">${!open?'잠김':sv.includes(i)?stars(save.stars[i]):'시작!'}</span></button>`}).join('');
  $('#cases3').querySelectorAll('.case').forEach(b=>b.onclick=()=>startCase(+b.dataset.c));
  return;
 }
"""
R(old_rt_head,new_rt_head)
# finish
R(" const ch2=c.ch===2;\n $('#emapT').textContent=c.final?(ch2?'별 탐정단 1기가 다시 모였어요!':'별 탐정의 보물을 찾았어요!'):ch2?",
  " const ch2=c.ch===2,ch3=c.ch===3;\n $('#emapT').textContent=c.final?(ch3?'괴도 달그림자의 정체를 밝혔어요!':ch2?'별 탐정단 1기가 다시 모였어요!':'별 탐정의 보물을 찾았어요!'):ch3?`달 카드 ${jo(n-8,'을','를')} 찾았어요!`:ch2?")
R(" $('#emap').innerHTML=c.final?`<div class=\"finpic\"><img src=\"img/${ch2?'cg_ending2':'cg_ending'}.jpg\" alt=\"모두 함께 축하하는 모습\"></div>`:ch2?photoArt(phHave()):mapArt(save.solved);",
  " $('#emap').innerHTML=c.final?`<div class=\"finpic\"><img src=\"img/${ch3?'cg_ending3':ch2?'cg_ending2':'cg_ending'}.jpg\" alt=\"모두 함께 축하하는 모습\"></div>`:ch3?moonArt(moHave()):ch2?photoArt(phHave()):mapArt(save.solved);")
R("n===4?'2장 시작!':nx.final?'최종 사건으로 출동!':`사건 ${n+1}${[3,6].includes(n+1)?'으로':'로'} 출동!`","n===4?'2장 시작!':n===8?'3장 시작!':nx.final?'최종 사건으로 출동!':`사건 ${n+1}${[0,3,6].includes((n+1)%10)?'으로':'로'} 출동!`")
# notebook clue text, cards field 'who'
R("<meta name=\"claude:search\"","<meta name=\"claude:search\"")
open(p,'w').write(s);print('ok')
