p='/home/user/detective-game/index.html';s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
c=open('/tmp/claude-0/s/081042030113/scratchpad/ch4/case13.js').read().rstrip()
a="'it_tophat','av_curator_worried','av_rina_laugh','av_rina_surprised']\n}\n"
R(a,a.rstrip('\n')+',\n'+c+'\n')
# characters
R(" curator:{n:'관장님',bg:'#eadcf0'},"," curator:{n:'관장님',bg:'#eadcf0'},\n eunchan:{n:'은찬',bg:'#d9e2f5'},\n seola:{n:'설아 언니',bg:'#fde3ec'},\n grandpa:{n:'눈꽃 할아버지',bg:'#f8ddd3'},")
R("const AVX=new Set(['curator_worried',","const AVX=new Set(['eunchan_pout','eunchan_laugh','seola_worried','grandpa_sorry','curator_worried',")
R("const VP={curator:[.95,.92],","const VP={eunchan:[1.0,1.04],seola:[1.18,1.04],grandpa:[.85,.92],curator:[.95,.92],")
R("'curator','rina','phantom','attendant'];","'curator','rina','phantom','attendant','eunchan','seola','grandpa'];")
R("const ITEMS={","const ITEMS={"+",".join(f"{k}:'img/it_{k}.webp'" for k in ['trophy','code','badge','glove','yarn','smedal','qcard','rscarf','sruler','sled','cocoa','prints','mbox','key','skates','mitten','sscale','medals','envelope','stamps','rstamp','parcel','postcard','thread','trophy2','tools','tkey','gear','tea','gift'])+",")
# prologue4
R(" prologue3:["," prologue4:[\n  ['hana','겨울 방학이다! 별 탐정단 2기가 눈꽃 마을 어린이 탐정 대회에 초대받았어!',{pose:'cheer'}],\n  ['seola','어서 와요, 꼬마탐정들! 나는 대회 진행자 설아예요. 올해 우승 트로피는 바로 이거예요!',{cg:'img/cg_contest.jpg'}],\n  ['seola','라운드마다 사건을 해결하면 눈꽃 배지를 하나씩 줘요. 배지 세 개를 모으면 결승에 나갈 수 있어요!',{cg:'img/cg_contest.jpg'}],\n  ['eunchan','흥, 네가 그 유명한 꼬마탐정 하나구나. 나는 은하 탐정단의 은찬. 이번 우승은 내 거야!'],\n  ['hana','반가워, 은찬! 우리도 지지 않을 거야!',{ex:'determined'}],\n  ['rina','...저 친구, 자신감이 엄청나네.',{ex:'surprised'}],\n  ['grandpa','허허, 다들 기운이 넘치는구나. 나는 이 마을 산장과 시계탑을 돌보는 눈꽃 할아버지란다. 추우면 코코아 마시러 오너라.'],\n  ['kong','코코아! 야옹~ 1라운드 장소는 산장 앞 눈밭이래!']],\n prologue3:[")
R("if(sc==='prologue'||sc==='prologue2'||sc==='prologue3')","if(sc==='prologue'||sc==='prologue2'||sc==='prologue3'||sc==='prologue4')")
R(":n===9&&!save.solved.includes(9)?'prologue3':'intro');",":n===9&&!save.solved.includes(9)?'prologue3':n===13&&!save.solved.includes(13)?'prologue4':'intro');")
R(" COMMON.prologue3.forEach((l,i)=>add('c9_prologue3_'+p2(i+1),l[0],l[1],'3장 시작 이야기'));"," COMMON.prologue3.forEach((l,i)=>add('c9_prologue3_'+p2(i+1),l[0],l[1],'3장 시작 이야기'));\n COMMON.prologue4.forEach((l,i)=>add('c13_prologue4_'+p2(i+1),l[0],l[1],'4장 시작 이야기'));")
# accuse dispatch
R("if(c.tl)return tlStep();","if(c.tl)return tlStep();if(c.order)return orderStep();")
# order + rebut engine
R("const hm=m=>","""function trailSvg(){
 const T=[{p:[[40,262],[300,70]],w:15,cov:1},{p:[[480,262],[262,96]],w:13},{p:[[505,118],[250,84]],w:17}];
 const steps=(a,b,n)=>Array.from({length:n},(_,i)=>{const t=(i+.5)/n;return [a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t]});
 const lbl=['ㄱ','ㄴ','ㄷ'];
 return `<svg viewBox="0 0 540 290" class="trails"><rect width="540" height="290" rx="18" fill="#f4f8fd"/><g fill="#fff" stroke="#c9d6e6" stroke-width="3"><circle cx="270" cy="66" r="30"/><circle cx="270" cy="20" r="20"/></g><path d="M252 52 l36 0" stroke="#e8604f" stroke-width="8" stroke-linecap="round"/>`+T.map((t,k)=>{const [a,b]=t.p,ang=Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI+90,n=k===0?9:8;
  return `<g class="trail t${k}" data-t="${k}">`+steps(a,b,n).map(([x,y],i)=>{const o=(i%2?1:-1)*9,dx=Math.cos((ang)*Math.PI/180)*o,dy=Math.sin((ang)*Math.PI/180)*o;
   return `<ellipse cx="${(x+dx).toFixed(1)}" cy="${(y+dy).toFixed(1)}" rx="${t.w*.42}" ry="${t.w}" transform="rotate(${ang.toFixed(1)} ${(x+dx).toFixed(1)} ${(y+dy).toFixed(1)})" fill="${t.cov?'#e9f0f8':'#b8cde6'}" stroke="${t.cov?'#d3deec':'#5f82ad'}" stroke-width="${t.cov?2:2.5}" ${t.cov?'opacity=".8"':''}/>`}).join('')+
   `<g class="tlab"><circle cx="${a[0]}" cy="${a[1]-(k===2?26:22)}" r="17" fill="${['#9aa9bd','#4d86d9','#e8604f'][k]}"/><text x="${a[0]}" y="${a[1]-(k===2?20:16)}" text-anchor="middle" font-size="19" fill="#fff">${lbl[k]}</text></g></g>`}).join('')+`</svg>`}
function orderStep(){
 const c=C(),O=c.order,seq=[];let hi=0;
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${O.lead}</p></div><div class="pic">${trailSvg()}</div>
 <div class="oseq">${O.trails.map((_,i)=>`<span class="slot">${i+1}번째<b>?</b></span>`).join('')}</div>
 <div class="row">${O.trails.map(([l,d],i)=>`<button class="pill2 obtn" data-t="${i}">${l} <small>${d}</small></button>`).join('')}</div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 const draw=()=>$('#mb').querySelectorAll('.slot').forEach((el,i)=>{el.querySelector('b').textContent=seq[i]!=null?O.trails[seq[i]][0]:'?';el.classList.toggle('on',seq[i]!=null)});
 $('#readBtn').onclick=()=>say(O.lead.replace(/<[^>]+>/g,''),'hana');
 $('#hintBtn').onclick=()=>{fb(O.hints[Math.min(hi,O.hints.length-1)],true);hi++};
 const pick=t=>{if(seq.includes(t)||seq.length>=O.ans.length)return;seq.push(t);draw();
  $('#mb').querySelectorAll(`.obtn[data-t="${t}"],.trail[data-t="${t}"]`).forEach(e=>e.classList.add('on'));
  if(seq.length<O.ans.length)return;
  if(seq.join()!==O.ans.join()){S.miss++;beep(0);fb(O.wrong,false);setTimeout(()=>{seq.length=0;draw();$('#mb').querySelectorAll('.on').forEach(e=>{if(!e.classList.contains('slot'))e.classList.remove('on')})},900);return}
  beep(1);fb('순서 정답! 흐릿한 ㄱ이 가장 먼저, 그 위에 ㄴ, 맨 위에 ㄷ이 찍혔어.',true,'다음');$('#fbGo').onclick=orderAsk;
 };
 $('#mb').querySelectorAll('.obtn,.trail').forEach(b=>b.onclick=()=>pick(+b.dataset.t));
}
function orderAsk(){
 const c=C(),O=c.order,left=c.sus.filter(x=>!S.crossed.includes(x.id));let done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','determined')}</div><p>${O.q}</p></div><div class="sus">${left.map(x=>`<button class="scard" data-id="${x.id}"><div class="av">${face(x.id)}</div><b>${CH[x.id].n}</b><span>${x.boot||''}</span></button>`).join('')}</div><div class="fb"></div>`);
 auto(O.q,'hana');
 $('#mb').querySelectorAll('.scard').forEach(b=>b.onclick=()=>{if(done)return;
  if(b.dataset.id!==c.culprit){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(O.qwrong,false)}
  done=true;beep(1);b.classList.add('got');fb(`맞아, ${CH[c.culprit].n}! 그런데 ${CH[c.rebut.who].n}이 할 말이 있대.`,true,'들어 보자');$('#fbGo').onclick=rebutStep;
 });
}
function rebutStep(){
 const c=C(),B=c.rebut,cl=c.clues.filter(x=>S.found[x.k]);let done=false,hi=0;
 modal(`<div class="stmts"><div class="stmt rv"><div class="av">${face(B.who,B.ex)}</div><p><b>${CH[B.who].n}</b>"${B.text}"</p></div></div><div class="lead" style="margin-top:12px"><div class="av sm">${face('hana','determined')}</div><p>${B.q}</p></div><div class="evs">${cl.map(x=>`<button class="ev" data-k="${x.k}"><b>${x.c}</b>${x.t}</button>`).join('')}</div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 auto(B.text,B.who);
 $('#readBtn').onclick=()=>say(B.text,B.who);
 $('#hintBtn').onclick=()=>{if(!done)fb(B.hint,true)};
 $('#mb').querySelectorAll('.ev').forEach(b=>b.onclick=()=>{if(done)return;
  if(b.dataset.k!==B.ev){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(B.wrong,false)}
  done=true;b.classList.add('good');beep(1);fb(B.right,true,B.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};
 });
}
const BADGE=['1라운드','2라운드','3라운드'];
function bdHave(){return [13,14,15].filter(i=>save.solved.includes(i)).map(i=>i-12)}
function badgeArt(have){return '<div class="moons badges">'+[1,2,3].map(i=>have.includes(i)?`<div class="mc bd"><img src="img/it_badge.webp" alt="눈꽃 배지 ${i}"><i>${BADGE[i-1]}</i></div>`:`<div class="mc q"><span>?</span></div>`).join('')+'</div>'}
const hm=m=>""")
# CSS
R(".moons{display:flex;",""".trails{width:min(100%,540px);display:block;margin:0 auto}.trail{cursor:pointer}.trail.on ellipse{stroke:#f2b41f;stroke-width:4}.oseq{display:flex;gap:10px;justify-content:center;margin:6px 0}.slot{min-width:84px;padding:4px 10px;border-radius:14px;border:3px dashed #d9c7a0;text-align:center;font-size:14px;color:#8a7a62}.slot b{display:block;font-weight:400;font-size:26px;color:#b8a990}.slot.on{border-style:solid;border-color:#f2b41f;background:#fff6d4}.slot.on b{color:var(--navy2)}.obtn{min-height:46px;font-size:22px}.obtn small{font-size:14px;color:#8a7a62}.obtn.on{border-color:#f2b41f;background:#fff6d4}
.stmt.rv{border-color:#9fb3db;background:#eef3fc;cursor:default}
.mc.bd{aspect-ratio:auto;display:flex;flex-direction:column;align-items:center}.mc.bd img{width:80%}.mc.bd i{font-style:normal;font-size:13px;color:#fff;margin-top:2px}#emap .mc.bd i{color:var(--navy2)}
#title.ch4{background:linear-gradient(90deg,rgba(12,18,44,.0) 0,rgba(12,18,44,.25) 40%,rgba(12,18,44,.8) 68%),url(img/bg_title4.jpg) center/cover var(--navy)}#title.ch4 .hero{visibility:hidden}
.chtabs .chtab{font-size:17px;padding:6px 6px}.chtabs .chtab small{font-size:12px}
.moons{display:flex;""")
# title tabs
R('<button class="chtab" id="tab3">3장<small id="tab3s">달그림자의 예고장</small></button>','<button class="chtab" id="tab3">3장<small id="tab3s">달그림자의 예고장</small></button><button class="chtab" id="tab4">4장<small id="tab4s">눈꽃 탐정 대회</small></button>')
R('<div class="cases" id="cases3" hidden></div>','<div class="cases" id="cases3" hidden></div>\n   <div class="cases" id="cases4" hidden></div>')
R("$('#tab3').onclick=()=>{save.ch=3;store();renderTitle()};","$('#tab3').onclick=()=>{save.ch=3;store();renderTitle()};\n$('#tab4').onclick=()=>{save.ch=4;store();renderTitle()};")
R("const CH3=[","const CH4=[[13,'사건 13. 눈사람의 비밀 카드','th_snowfield.jpg'],[14,'사건 14. 얼음판의 메달 상자','th_rink.jpg'],[15,'사건 15. 눈꽃 우체국의 암호 편지','th_postoffice.jpg'],[16,'최종 사건. 시계탑과 사라진 트로피','th_clocktower.jpg']];\nconst CH3=[")
R("ch3ok=sv.includes(8),ch=ch3ok&&save.ch===3?3:","ch3ok=sv.includes(8),ch4ok=sv.includes(12),ch=ch4ok&&save.ch===4?4:ch3ok&&save.ch===3?3:")
R("[1,2,3].forEach(i=>$('#tab'+i).classList.toggle('on',ch===i));","[1,2,3,4].forEach(i=>$('#tab'+i).classList.toggle('on',ch===i));$('#tab4').disabled=!ch4ok;$('#tab4s').textContent=ch4ok?'눈꽃 탐정 대회':'3장을 끝내면 열려요';")
R("$('#title').classList.toggle('ch3',ch===3);","$('#title').classList.toggle('ch3',ch===3);$('#title').classList.toggle('ch4',ch===4);$('#cases4').hidden=ch!==4;")
R(" $('#tsub').textContent=ch===3?"," $('#tsub').textContent=ch===4?'눈꽃 마을 탐정 대회에서 우승하라!':ch===3?")
R(" if(ch===3){\n"," if(ch===4){\n  const have=bdHave();$('#mapH').textContent='모은 눈꽃 배지';$('#tmap').innerHTML=badgeArt(have);$('#mapN').textContent=have.length+'/3';\n  const hs=[13,14,15].filter(i=>sv.includes(i)&&CASES[i]).map(i=>CASES[i].star);\n  $('#starHints').textContent=hs.length?hs.join(' · '):'라운드마다 사건을 해결하면 눈꽃 배지를 받아요. 세 개를 모으면 결승!';\n  $('#cases4').innerHTML=CH4.map(([i,t,th])=>{const c=CASES[i],open=!!c&&(i===13||(i===16?[13,14,15].every(k=>sv.includes(k)):sv.includes(i-1)));\n   return `<button class=\"case${open?'':' lock'}${i===16?' fin':''}\" data-c=\"${i}\" ${open?'':'disabled'}><img class=\"th\" src=\"img/${th}\" alt=\"\"><span><b>${t}</b><small>${!c?'곧 열려요 · 준비 중':open?c.sub:i===16?'눈꽃 배지를 모두 모으면 열려요':`사건 ${jo(i-1,'을','를')} 해결하면 열려요`}</small></span><span class=\"go\">${!open?'잠김':sv.includes(i)?stars(save.stars[i]):'시작!'}</span></button>`}).join('');\n  $('#cases4').querySelectorAll('.case').forEach(b=>b.onclick=()=>startCase(+b.dataset.c));\n  return;\n }\n if(ch===3){\n")
# finish
R(" const ch2=c.ch===2,ch3=c.ch===3;"," const ch2=c.ch===2,ch3=c.ch===3,ch4=c.ch===4;")
R("$('#emapT').textContent=c.final?(ch3?","$('#emapT').textContent=c.final?(ch4?'눈꽃 탐정 대회 공동 우승!':ch3?")
R(":ch3?`달 카드 ${jo(n-8,'을','를')} 찾았어요!`:",":ch4?`${BADGE[n-13]} 눈꽃 배지를 받았어요!`:ch3?`달 카드 ${jo(n-8,'을','를')} 찾았어요!`:")
R("src=\"img/${ch3?'cg_ending3':","src=\"img/${ch4?'cg_ending4':ch3?'cg_ending3':")
R("alt=\"모두 함께 축하하는 모습\"></div>`:ch3?moonArt(moHave()):","alt=\"모두 함께 축하하는 모습\"></div>`:ch4?badgeArt(bdHave()):ch3?moonArt(moHave()):")
R("n===8?'3장 시작!':","n===8?'3장 시작!':n===12?'4장 시작!':")
# search meta
R("단서 합치기와 거짓말 찾기로 변장한 가짜를 밝혀낸다.","단서 합치기와 거짓말 찾기로 변장한 가짜를 밝혀낸다. 4장에서는 눈꽃 마을 어린이 탐정 대회에서 라이벌 탐정 은찬과 겨루며 발자국 순서와 증거 반박으로 사건을 푼다.")
open(p,'w').write(s);print('ok')
