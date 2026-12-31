import os
D=os.path.dirname(os.path.abspath(__file__));p=os.path.dirname(D)+'/detective-game/index.html';s=open(p,encoding='utf8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90])
    s=s.replace(a,b)
c=open(D+'/case17.js',encoding='utf8').read().rstrip()
i=s.index('const CH4=[');j=s.rindex('\n}\n};',0,i);s=s[:j]+'\n},\n'+c+'\n};'+s[j+5:]
# 캐릭터, 물건
R(" eunchan:{n:'은찬',bg:'#d9e2f5'},"," eunchan:{n:'은찬',bg:'#d9e2f5'},\n doyun:{n:'도윤 오빠',bg:'#d6e2f7'},\n bom:{n:'봄 할머니',bg:'#fbe3d6'},")
R("const AVX=new Set([","const AVX=new Set(['doyun_panic','bom_wink','bom_tear',")
R("const VP={","const VP={doyun:[1.0,1.04],bom:[.95,.92],")
R("'eunchan','seola','grandpa'];","'eunchan','seola','grandpa','doyun','bom'];")
R("const ITEMS={","const ITEMS={"+",".join(f"{k}:'img/it_{k}.webp'" for k in 'snote cmap rticket hpunch abadge stickers kimbap emptybox seatmap pawtrail lunchbag timetable camstar camplain mazemap compass wcan jug pearls candy balance hmirror shell binoc tcbox oldletter oldphoto oldbadge bomcap branch'.split())+",")
# 5장 시작 이야기
R(" prologue4:[",""" prologue5:[
  ['hana','봄이다! 별 탐정단 2기랑 은찬이랑 벚꽃 열차를 타고 소풍 가는 날이야!',{pose:'cheer'}],
  ['doyun','벚꽃 열차에 오신 걸 환영합니다! 저는 승무원 도윤이에요. 표를 보여 주세요. 앗, 펀치를 떨어뜨렸다!',{cg:'img/cg_depart.jpg'}],
  ['bom','호호, 어서 오렴. 나는 기관사 봄 할머니란다. 오늘은 이 벚꽃 열차가 마지막으로 달리는 날이야.',{cg:'img/cg_depart.jpg'}],
  ['hana','마지막이라고요? 그럼 더 특별한 소풍이네요!',{ex:'surprised'}],
  ['bom','그렇지. 오늘은 아주 특별한 일이 생길지도 모르겠구나.',{ex:'wink'}],
  ['eunchan','여행하면서 사건까지 생기면 완벽할 텐데. 하하!',{ex:'laugh'}],
  ['kong','킁킁... 어디서 아주 맛있는 냄새가 나. 야옹~'],
  ['doyun','종점은 바닷마을 너머 옛 기차역입니다. 자, 벚꽃 열차 출발!']],
 prologue4:[""")
R("||sc==='prologue4')","||sc==='prologue4'||sc==='prologue5')")
R("?'prologue4':'intro');","?'prologue4':n===17&&!save.solved.includes(17)?'prologue5':'intro');")
R("'4장 시작 이야기'));","'4장 시작 이야기'));\n COMMON.prologue5.forEach((l,i)=>add('c17_prologue5_'+p2(i+1),l[0],l[1],'5장 시작 이야기'));")
R("if(c.order)return orderStep();","if(c.order)return orderStep();if(c.seat)return seatStep();")
# 좌석표 추리
R("const hm=m=>","""function seatStep(){
 const c=C(),T=c.seat,at=Object.assign({},T.fixed),st={};let cur=null,hi=0,done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${T.lead}</p></div>
 <div class="seatw"><div class="stalk">${T.people.map(p=>`<button class="sfr" data-p="${p}"><span class="av">${face(p)}</span><span><b>${CH[p].n}</b>"${T.says[p]}"</span></button>`).join('')}</div>
 <div class="scar"><div class="shead">앞 (기관실)</div><div class="srw scol"><span></span><span>통로</span><span>창가</span></div>${Array.from({length:T.rows},(_,r)=>`<div class="srw"><span>${r+1}줄</span>${['a','w'].map(k=>`<button class="sseat" data-s="${r+k}" aria-label="${r+1}줄 ${k==='a'?'통로':'창가'}"></button>`).join('')}${r===T.bag?'<i class="sbag"><img src="img/it_lunchbag.webp" alt="">선반 위 도시락</i>':''}</div>`).join('')}</div></div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button><button class="pill" id="okBtn">다 앉혔어요</button></div><div class="fb"></div>`);
 const M=$('#mb'),where=p=>Object.keys(at).find(k=>at[k]===p);
 const draw=()=>{M.querySelectorAll('.sseat').forEach(b=>{const p=at[b.dataset.s];b.innerHTML=p?face(p)+`<b>${CH[p].n.replace('탐정 ','')}</b>`:'';b.classList.toggle('full',!!p);b.classList.toggle('fix',!!T.fixed[b.dataset.s])});
  M.querySelectorAll('.sfr').forEach(b=>{b.classList.toggle('cur',b.dataset.p===cur);b.classList.toggle('set',!!where(b.dataset.p))})};
 draw();
 $('#readBtn').onclick=()=>say(T.lead+' '+T.people.map(p=>CH[p].n+', '+T.says[p]).join(' '),'hana');
 $('#hintBtn').onclick=()=>{if(!done){fb(T.hints[Math.min(hi,T.hints.length-1)],true);hi++}};
 M.querySelectorAll('.sfr').forEach(b=>b.onclick=()=>{if(done)return;cur=cur===b.dataset.p?null:b.dataset.p;draw();if(cur)auto(T.says[cur],cur)});
 M.querySelectorAll('.sseat').forEach(b=>b.onclick=()=>{const k=b.dataset.s;if(done||T.fixed[k])return;
  if(!cur){if(at[k]){cur=at[k];delete at[k];draw()}else fb('먼저 친구 얼굴을 누르고, 그다음 자리를 눌러 봐!',true);return}
  const o=where(cur);if(o)delete at[o];at[k]=cur;cur=null;draw()});
 $('#okBtn').onclick=()=>{
  if(T.people.some(p=>!where(p)))return fb('아직 앉지 못한 친구가 있어. 모두 앉혀 볼까?',true);
  const bad=T.order.find(p=>where(p)!==T.ans[p]);
  if(bad){S.miss++;beep(0);return fb(`${CH[bad].n}의 말을 다시 읽어 봐! "${T.says[bad]}"`,false)}
  done=true;cur=null;draw();beep(1);$('#okBtn').remove();M.querySelector('.scar').classList.add('ok');fb(T.right,true,'다음');$('#fbGo').onclick=seatAsk;
 };
}
function seatAsk(){
 const c=C(),T=c.seat,L=c.sus.concat({id:c.culprit});let done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','determined')}</div><p>${T.q}</p></div><div class="sus">${L.map(x=>`<button class="scard" data-id="${x.id}"><div class="av">${face(x.id)}</div><b>${CH[x.id].n.replace('조수 고양이 ','')}</b><span>${T.tag[x.id]}</span></button>`).join('')}</div><div class="fb"></div>`);
 auto(T.q,'hana');
 $('#mb').querySelectorAll('.scard').forEach(b=>b.onclick=()=>{if(done)return;
  if(b.dataset.id!==c.culprit){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(T.qwrong,false)}
  done=true;beep(1);b.classList.add('got');fb(T.ok,true,T.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};
 });
}
const NOTE=['첫 번째','두 번째','세 번째'];
function ntHave(){return [17,18,19].filter(i=>save.solved.includes(i)).map(i=>i-16)}
function noteArt(have){return '<div class="moons badges">'+[1,2,3].map(i=>have.includes(i)?`<div class="mc bd nt"><img src="img/it_snote.webp" alt="${NOTE[i-1]} 쪽지"><i>${NOTE[i-1]} 쪽지</i></div>`:`<div class="mc q"><span>?</span></div>`).join('')+'</div>'}
const hm=m=>""")
R(" const at=Object" if 0 else "at=Object.assign({},T.fixed),st={};","at=Object.assign({},T.fixed);")
R(".trails{width:",""".seatw{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;align-items:start}.stalk{display:grid;gap:7px}
.sfr{display:flex;gap:9px;align-items:center;text-align:left;padding:5px 10px;border:3px solid #e4d6b8;border-radius:16px;background:#fff;font-size:16px;line-height:1.25;min-height:56px}.sfr .av{width:46px;height:46px;flex:none}.sfr b{display:block;font-weight:400;color:#8a5a2b;font-size:15px}.sfr.set{background:#eef6e6;border-color:#b5d49a}.sfr.cur{background:#fff6d4;border-color:#f2b41f;box-shadow:0 0 0 3px rgba(242,180,31,.35)}
.scar{border:4px solid #d98ca0;border-radius:34px 34px 18px 18px;background:#fdf1ee;padding:8px 12px 12px}.shead{text-align:center;color:#a4506a;font-size:15px}.srw{display:grid;grid-template-columns:34px 1fr 1fr;gap:8px;align-items:center;margin-top:6px;color:#8a7a62;font-size:15px;position:relative}.scol{text-align:center;margin-top:0;font-size:14px}
.sseat{height:62px;border-radius:16px 16px 10px 10px;border:3px dashed #dba5b0;background:#fff;display:flex;align-items:center;justify-content:center;gap:5px;font-size:15px;color:var(--navy2)}.sseat img{width:46px;height:46px;border-radius:50%}.sseat b{font-weight:400}.sseat.full{border-style:solid;background:#ffe9ec}.sseat.fix{background:#ffe7c2;border-color:#e0b265;cursor:default}
.sbag{grid-column:2/4;font-style:normal;display:flex;align-items:center;justify-content:center;gap:6px;font-size:14px;color:#a4506a}.sbag img{width:30px}.scar.ok .srw:last-child .sseat{background:#fff6d4;border-color:#f2b41f}
@media (max-width:600px){.seatw{grid-template-columns:minmax(0,1fr)}}
.mc.bd.nt img{width:96%}
#title.ch5{background:linear-gradient(90deg,rgba(12,18,44,0) 0,rgba(12,18,44,.12) 42%,rgba(12,18,44,.78) 66%),url(img/bg_title5.jpg) center/cover var(--navy)}#title.ch5 .hero{visibility:hidden}
#tmap .mc.q{border-color:#c9bba6;color:#b8a990;background:#efe4cf}#tmap .mc.bd i{color:var(--navy2);white-space:nowrap;font-size:12px}
.chtabs{gap:6px}.chtabs .chtab{padding:6px 3px}.chtabs .chtab small{word-break:keep-all;line-height:1.2}
@media (max-width:820px),(orientation:portrait){#title.ch5{background:linear-gradient(rgba(12,18,44,0) 0,rgba(12,18,44,.05) 24%,rgba(12,18,44,.92) 43%),url(img/bg_title5.jpg) center top/auto 44% no-repeat var(--navy)}}
.trails{width:""")
# 제목 화면
R('<small id="tab4s">눈꽃 탐정 대회</small></button>','<small id="tab4s">눈꽃 탐정 대회</small></button><button class="chtab" id="tab5">5장<small id="tab5s">벚꽃 열차의 쪽지</small></button>')
R('<div class="cases" id="cases4" hidden></div>','<div class="cases" id="cases4" hidden></div>\n   <div class="cases" id="cases5" hidden></div>')
R("$('#tab4').onclick=()=>{save.ch=4;store();renderTitle()};","$('#tab4').onclick=()=>{save.ch=4;store();renderTitle()};\n$('#tab5').onclick=()=>{save.ch=5;store();renderTitle()};")
R("const CH4=[[","const CH5=[[17,'사건 17. 벚꽃 열차의 텅 빈 도시락','th_traincar.jpg'],[18,'사건 18. 꽃 미로의 사라진 카메라','th_flowermaze.jpg'],[19,'사건 19. 등대 마을의 가짜 진주','th_lighthouse.jpg'],[20,'최종 사건. 옛 역의 타임캡슐','th_oldstation.jpg']];\nconst CH4=[[")
R("ch4ok=sv.includes(12),ch=ch4ok","ch4ok=sv.includes(12),ch5ok=sv.includes(16),ch=ch5ok&&save.ch===5?5:ch4ok")
R("[1,2,3,4].forEach(i=>$('#tab'+i).classList.toggle('on',ch===i));","[1,2,3,4,5].forEach(i=>$('#tab'+i).classList.toggle('on',ch===i));$('#tab5').disabled=!ch5ok;$('#tab5s').textContent=ch5ok?'벚꽃 열차의 쪽지':'4장을 끝내면 열려요';")
R("$('#title').classList.toggle('ch4',ch===4);","$('#title').classList.toggle('ch4',ch===4);$('#title').classList.toggle('ch5',ch===5);$('#cases5').hidden=ch!==5;")
R(" $('#tsub').textContent=ch===4?"," $('#tsub').textContent=ch===5?'벚꽃 열차에 숨은 쪽지의 주인을 찾아라!':ch===4?")
i=s.index(" if(ch===4){\n");j=s.index(" if(ch===3){\n",i);b=s[i:j]
for x,y in [('ch===4','ch===5'),('bdHave','ntHave'),('badgeArt','noteArt'),('모은 눈꽃 배지','모은 수수께끼 쪽지'),('[13,14,15]','[17,18,19]'),('i===13','i===17'),('i===16','i===20'),('CH4','CH5'),('cases4','cases5'),('라운드마다 사건을 해결하면 눈꽃 배지를 받아요. 세 개를 모으면 결승!','역마다 벚꽃 스티커가 붙은 쪽지가 숨어 있어요. 세 장을 모아 봐요!'),('눈꽃 배지를 모두 모으면','쪽지 세 장을 모두 모으면')]:
    assert x in b,x
    b=b.replace(x,y)
s=s[:i]+b+s[i:]
# 마무리 화면
R("ch4=c.ch===4;","ch4=c.ch===4,ch5=c.ch===5;")
R("c.final?(ch4?'눈꽃","c.final?(ch5?'30년 전 타임캡슐을 찾았어요!':ch4?'눈꽃")
R(":ch4?`${BADGE[n-13]}",":ch5?`${NOTE[n-17]} 쪽지를 찾았어요!`:ch4?`${BADGE[n-13]}")
R("img/${ch4?'cg_ending4'","img/${ch5?'cg_ending5':ch4?'cg_ending4'")
R("</div>`:ch4?badgeArt(bdHave())","</div>`:ch5?noteArt(ntHave()):ch4?badgeArt(bdHave())")
R("n===12?'4장 시작!':","n===12?'4장 시작!':n===16?'5장 시작!':")
R("발자국 순서와 증거 반박으로 사건을 푼다.","발자국 순서와 증거 반박으로 사건을 푼다. 5장에서는 벚꽃 열차를 타고 좌석표를 맞추며 수수께끼 쪽지의 주인을 찾는다.")
open(p,'w',encoding='utf8').write(s);print('ok')
