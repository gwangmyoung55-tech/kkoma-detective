import os
D=os.path.dirname(os.path.abspath(__file__));p=os.path.dirname(D)+'/detective-game/index.html';s=open(p,encoding='utf8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90])
    s=s.replace(a,b)
c=open(D+'/case20.js',encoding='utf8').read().rstrip()
i=s.index('const CH5=[');j=s.rindex('\n}\n};',0,i);s=s[:j]+'\n},\n'+c+'\n};'+s[j+5:]
i=s.index("title:'사건 19 ·");j=s.index(" (최종 사건은 곧 열려요!)",i);s=s[:j]+s[j+len(" (최종 사건은 곧 열려요!)"):]
R("if(c.defend)return defendStep(0);","if(c.place)return placeStep();if(c.defend)return defendStep(0);")
R("last?'진짜 범인 찾기'","last?(D.lastBtn||'진짜 범인 찾기')")
R("b.dataset.id==='eunchan'?'은찬은 방금 증거로 범인이 아니라고 밝혔잖아!'","b.dataset.id===(D.clear||'eunchan')?(D.cmsg||'은찬은 방금 증거로 범인이 아니라고 밝혔잖아!')")
R("/* 저울 추리:","""/* 쪽지 세 장이 가리키는 곳 맞추기, 끝나면 누명 벗기기로 */
function placeStep(){
 const c=C(),T=c.place;let i=0,hi=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${T.lead}</p></div><div class="pnotes">${T.notes.map((n,k)=>`<div class="pnote"><small>${NOTE[k]} 쪽지</small>"${n}"<b>?</b></div>`).join('')}</div>
 <div class="pspots">${T.spots.map(([n,d],k)=>`<button class="ev pspot" data-i="${k}"><b>${n}</b>${d}</button>`).join('')}</div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 const M=$('#mb'),N=M.querySelectorAll('.pnote'),draw=()=>N.forEach((e,k)=>{e.classList.toggle('cur',k===i);e.classList.toggle('ok',k<i);if(k<i)e.querySelector('b').textContent=T.spots[T.ans[k]][0]});draw();
 $('#hintBtn').onclick=()=>{if(i<T.notes.length)fb(T.hints[i],true)};
 $('#readBtn').onclick=()=>say(T.lead+(i<T.notes.length?' '+T.notes[i]:''),'hana');
 M.querySelectorAll('.pspot').forEach(b=>b.onclick=()=>{if(i>=T.notes.length||b.classList.contains('good'))return;
  if(+b.dataset.i!==T.ans[i]){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(T.wrong,false)}
  b.classList.add('good');beep(1);i++;draw();
  if(i<T.notes.length)fb(`좋아! 다음 쪽지는 "${T.notes[i]}"야.`,true);else{fb(T.right,true,'다음');$('#fbGo').onclick=()=>defendStep(0)}});
}
/* 저울 추리:""")
R("$('#actors').classList.toggle('cgon',!!o.cg);","$('#actors').classList.toggle('cgon',!!o.cg);$('#actors').classList.toggle('low',!!o.low);$('#actors').classList.toggle('low2',o.low===2);")
R(".bubble.toR::before{left:auto;right:-17px;transform:rotate(-135deg)}",""".bubble.toR::before{left:auto;right:-17px;transform:rotate(-135deg)}
/* 장면 그림에서 얼굴을 가리지 않도록 말풍선을 아래로 */
@media (min-width:821px) and (orientation:landscape){.actors.low .bubble{top:auto;bottom:3%;left:18%;right:18%;padding-bottom:9px}.actors.low .bubble::before{display:none}.actors.low2 .bubble{left:64%;right:1.5%}}""")
R(".wg{max-width:520px;",""".pnotes{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-bottom:14px}.pnote{background:#ffe3ea;border:3px solid #efb9c6;border-radius:14px;padding:9px 10px 11px;text-align:center;font-size:18px;line-height:1.35;color:#7a2f47;opacity:.55;word-break:keep-all}.pnote small{display:block;font-size:14px;color:#b0607a}.pnote b{display:block;font-weight:400;margin-top:5px;padding:3px 6px;border-radius:10px;background:#fff;color:#b8a990}.pnote.cur{opacity:1;border-color:#f2b41f;box-shadow:0 0 0 4px rgba(242,180,31,.35)}.pnote.ok{opacity:1}.pnote.ok b{background:#dff3d2;color:#3d6b22}.pspots{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
@media (max-width:600px){.pnotes{grid-template-columns:minmax(0,1fr)}.pspots{grid-template-columns:repeat(2,minmax(0,1fr))}}
.lkr{display:grid;grid-template-columns:repeat(6,54px);gap:6px;justify-content:center}.lkr span{height:58px;border-radius:7px;background:#b98a58;border:3px solid #7d5630;color:#fff6e2;display:grid;place-items:center;font-size:20px}.secq{text-align:center;font-size:44px;color:var(--navy2);padding:16px 0}.secq b{font-weight:400;color:#e8604f}
.wg{max-width:520px;""")
R("가짜 진주를 찾으며 수수께끼 쪽지의 주인을 찾는다.","가짜 진주를 찾고, 쪽지 세 장을 맞춰 30년 전 타임캡슐과 쪽지의 주인을 찾는다.")
open(p,'w',encoding='utf8').write(s);print('ok')
