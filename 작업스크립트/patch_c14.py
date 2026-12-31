p='/home/user/detective-game/index.html';s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
c=open('/tmp/claude-0/s/081042030113/scratchpad/ch4/case14.js').read().rstrip()
a="'av_grandpa','av_grandpa_sorry']\n}\n"
R(a,a.rstrip('\n')+',\n'+c+'\n')
R(" (사건 14는 곧 열려요!)","")
R("if(c.order)return orderStep();","if(c.order)return orderStep();if(c.truth)return rebutStep();")
R("done=true;b.classList.add('good');beep(1);fb(B.right,true,B.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};",
  "done=true;b.classList.add('good');beep(1);fb(B.right,true,B.btn);$('#fbGo').onclick=()=>{if(B.next==='truth')return truthStep();closeM();runScript('end')};")
R("const BADGE=[","""function truthStep(){
 const c=C(),T=c.truth,st=T.stmts.map(()=>-1);let hi=0;
 const draw=()=>$('#mb').querySelectorAll('.tstmt').forEach((el,i)=>{const v=st[i];el.querySelector('.tv').textContent=v===1?'진실':v===0?'거짓말':'?';el.classList.toggle('t1',v===1);el.classList.toggle('t0',v===0)});
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${T.lead}</p></div><div class="stmts">${T.stmts.map(([w,t],i)=>`<button class="stmt tstmt" data-i="${i}"><div class="av">${face(w)}</div><p><b>${CH[w].n}</b>"${t}"</p><span class="tv">?</span></button>`).join('')}</div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button><button class="pill" id="okBtn">다 정했어요</button></div><div class="fb"></div>`);
 $('#readBtn').onclick=()=>say(T.lead.replace(/<[^>]+>/g,'')+' '+T.stmts.map(([w,t])=>CH[w].n+'. '+t).join(' '),'hana');
 $('#hintBtn').onclick=()=>{fb(T.hints[Math.min(hi,T.hints.length-1)],true);hi++};
 $('#mb').querySelectorAll('.tstmt').forEach(b=>b.onclick=()=>{const i=+b.dataset.i;st[i]=st[i]===1?0:1;draw()});
 $('#okBtn').onclick=()=>{
  if(st.includes(-1)){beep(0);return fb('아직 정하지 않은 말이 있어. 말을 눌러서 진실인지 거짓말인지 정해 봐!',false)}
  if(st.join()!==T.ans.join()){S.miss++;beep(0);return fb(st.filter(v=>v===1).length!==1?'진실을 말한 사람은 딱 한 명이야! 진실이 몇 개인지 세어 봐.':T.wrong,false)}
  beep(1);$('#mb').querySelectorAll('.tstmt').forEach(b=>b.disabled=true);$('#okBtn').remove();fb('맞아! 진실은 준호의 말 하나뿐이고, 수아와 민지의 말은 거짓말이야.',true,'범인 찾기');$('#fbGo').onclick=truthAsk;
 };
}
function truthAsk(){
 const c=C(),T=c.truth;let done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','determined')}</div><p>${T.q}</p></div><div class="sus">${c.sus.map(x=>`<button class="scard" data-id="${x.id}"><div class="av">${face(x.id)}</div><b>${CH[x.id].n}</b><span>${x.note||''}</span></button>`).join('')}</div><div class="fb"></div>`);
 auto(T.q,'hana');
 $('#mb').querySelectorAll('.scard').forEach(b=>b.onclick=()=>{if(done)return;
  if(b.dataset.id!==c.culprit){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(T.qwrong,false)}
  done=true;beep(1);b.classList.add('got');fb(T.right,true,T.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};
 });
}
const BADGE=[""")
R(".stmt.rv{",".tstmt{position:relative;padding-right:96px}.tstmt .tv{position:absolute;right:12px;top:50%;transform:translateY(-50%);min-width:72px;padding:6px 8px;border-radius:12px;border:3px dashed #d9c7a0;text-align:center;font-size:17px;color:#b8a990}.tstmt.t1 .tv{border:3px solid #2f9e63;background:#e9f8ef;color:#2f9e63}.tstmt.t0 .tv{border:3px solid #c9493b;background:#fff1ee;color:#c9493b}.tstmt:disabled{opacity:1}\n.stmt.rv{")
open(p,'w').write(s);print('ok')
