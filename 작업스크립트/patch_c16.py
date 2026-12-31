p='/home/user/detective-game/index.html';s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
c=open('/tmp/claude-0/s/081042030113/scratchpad/ch4/case16.js').read().rstrip()
a="'av_eunchan_laugh','av_grandpa','av_rina_surprised']\n}\n"
R(a,a.rstrip('\n')+',\n'+c+'\n')
R("결승은 12시, 시계탑 앞에서 열려요! (최종 사건은 곧 열려요!)","결승은 12시, 시계탑 앞에서 열려요!")
R("if(c.cipher)return cipherStep();","if(c.cipher)return cipherStep();if(c.defend)return defendStep(0);")
R("const BADGE=[","""function defendStep(i){
 const c=C(),D=c.defend,B=D.rounds[i],cl=c.clues.filter(x=>S.found[x.k]);let done=false;
 modal(`<div class="dprog">${D.rounds.map((_,j)=>`<span class="${j<i?'ok':j===i?'cur':''}">${j<i?'✔':'의심 '+(j+1)}</span>`).join('')}</div><div class="stmts"><div class="stmt rv"><div class="av">${face(B.who,B.ex)}</div><p><b>${CH[B.who].n}</b>"${B.text}"</p></div></div><div class="lead" style="margin-top:10px"><div class="av sm">${face('hana','determined')}</div><p>${B.q}</p></div><div class="evs">${cl.map(x=>`<button class="ev" data-k="${x.k}"><b>${x.c}</b>${x.t}</button>`).join('')}</div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 auto(B.text,B.who);
 $('#readBtn').onclick=()=>say(B.text,B.who);
 $('#hintBtn').onclick=()=>{if(!done)fb(B.hint,true)};
 $('#mb').querySelectorAll('.ev').forEach(b=>b.onclick=()=>{if(done)return;
  if(b.dataset.k!==B.ev){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(B.wrong,false)}
  done=true;b.classList.add('good');beep(1);const last=i===D.rounds.length-1;
  fb(B.right+(last?' '+D.done:''),true,last?'진짜 범인 찾기':'다음 의심');$('#fbGo').onclick=()=>last?defendAsk():defendStep(i+1);
 });
}
function defendAsk(){
 const c=C(),D=c.defend;let done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','determined')}</div><p>${D.q}</p></div><div class="sus">${c.sus.map(x=>`<button class="scard" data-id="${x.id}"><div class="av">${face(x.id)}</div><b>${CH[x.id].n}</b><span>${x.who}</span></button>`).join('')}</div><div class="fb"></div>`);
 auto(D.q,'hana');
 $('#mb').querySelectorAll('.scard').forEach(b=>b.onclick=()=>{if(done)return;
  if(b.dataset.id!==c.culprit){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(b.dataset.id==='eunchan'?'은찬은 방금 증거로 범인이 아니라고 밝혔잖아!':D.qwrong,false)}
  done=true;beep(1);b.classList.add('got');fb(D.right,true,D.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};
 });
}
const BADGE=[""")
R(".stmt.rv{",".dprog{display:flex;gap:8px;justify-content:center;margin-bottom:8px}.dprog span{padding:3px 14px;border-radius:14px;background:#efe6d3;color:#8a7a62;font-size:15px}.dprog .cur{background:#fff1c9;color:var(--navy2);outline:3px solid #f2b41f}.dprog .ok{background:#e9f8ef;color:#2f9e63}\n.stmt.rv{")
open(p,'w').write(s);print('ok')
