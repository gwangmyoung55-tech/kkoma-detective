import os
D=os.path.dirname(os.path.abspath(__file__));p=os.path.dirname(D)+'/detective-game/index.html';s=open(p,encoding='utf8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90])
    s=s.replace(a,b)
c=open(D+'/case19.js',encoding='utf8').read().rstrip()
i=s.index('const CH5=[');j=s.rindex('\n}\n};',0,i);s=s[:j]+'\n},\n'+c+'\n};'+s[j+5:]
R(" (사건 19는 곧 열려요!)","")
R("if(c.route)return routeStep();","if(c.route)return routeStep();if(c.weigh)return weighStep();")
R("/* 꽃 미로 지도:","""/* 저울 추리: 가짜를 미리 정하지 않고, 남은 후보가 가장 많은 쪽으로 저울이 기운다. 그래서 두 번을 잘 써야만 하나로 좁혀진다 */
function weighStep(){
 const c=C(),W=c.weigh;let pos=Array(9).fill(0),cand=[0,1,2,3,4,5,6,7,8],used=0,tilt=0,log=[],hi=0,done=false,ms=false;
 const nm=i=>i+1,at=k=>pos.map((v,i)=>v===k?i:-1).filter(i=>i>=0);
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${W.lead}</p></div>
 <div class="wg"><div class="wbeam"><svg viewBox="0 0 400 74" aria-hidden="true"><path d="M200 20v54" stroke="#b5852f" stroke-width="12" stroke-linecap="round"/><path d="M60 24v50M340 24v50" stroke="#c9973a" stroke-width="4"/><g id="wArm"><path d="M60 26 Q200 6 340 26" fill="none" stroke="#c9973a" stroke-width="11" stroke-linecap="round"/></g><circle cx="200" cy="18" r="11" fill="#e0b254" stroke="#8a6420" stroke-width="3"/></svg></div>
 <div class="wpans"><div class="wpan" id="wL"></div><div class="wpan" id="wR"></div></div><div class="wtray"><small>진주 상자</small><div id="wT"></div></div></div>
 <ol class="wlog" id="wLog"></ol><div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button><button class="ib" id="rsBtn">처음부터 다시</button><button class="pill" id="okBtn"></button></div><div class="fb"></div>`);
 const M=$('#mb'),P=i=>`<button class="prl" data-i="${i}" aria-label="진주 ${nm(i)}">${nm(i)}</button>`;
 const draw=()=>{$('#wL').innerHTML='<small>왼쪽</small><div>'+at(1).map(P).join('')+'</div>';$('#wR').innerHTML='<small>오른쪽</small><div>'+at(2).map(P).join('')+'</div>';$('#wT').innerHTML=at(0).map(P).join('');
  $('#wL').style.transform=`translateY(${tilt*13}px)`;$('#wR').style.transform=`translateY(${-tilt*13}px)`;$('#wArm').setAttribute('transform',`rotate(${-tilt*5} 200 18)`);
  $('#wLog').innerHTML=log.map((x,i)=>`<li><i>${i?'두 번째':'첫 번째'}</i>${x}</li>`).join('');
  const b=$('#okBtn');if(b){b.hidden=used>=2;b.textContent=`저울 재기 (${2-used}번 남음)`}
  M.querySelectorAll('.prl').forEach(b=>b.onclick=()=>tapP(+b.dataset.i))};
 const reset=()=>{pos.fill(0);cand=[0,1,2,3,4,5,6,7,8];used=0;tilt=0;log=[];ms=false;draw();$('#mb .fb').className='fb';$('#mb .fb').innerHTML=''};
 const tapP=i=>{if(done)return;
  if(used<2){tilt=0;pos[i]=(pos[i]+1)%3;return draw()}
  if(cand.length===1&&cand[0]===i){done=true;beep(1);M.querySelectorAll(`.prl[data-i="${i}"]`).forEach(b=>b.classList.add('fake'));$('#rsBtn').remove();fb(`찾았다! ${nm(i)}번 진주가 가짜야! 저울을 딱 두 번만 쓰고 찾아냈어.`,true,'다음');$('#fbGo').onclick=weighAsk;return}
  if(!ms){S.miss++;ms=true}beep(0);
  fb(cand.length>1?`아직 가짜일 수 있는 진주가 ${cand.length}개나 남았어. '처음부터 다시'를 누르고 3개씩 묶어서 재 봐!`:'그 진주는 진짜야. 저울이 어느 쪽으로 기울었는지 기록을 다시 살펴봐!',false)};
 $('#okBtn').onclick=()=>{const L=at(1),Rr=at(2);if(used>=2)return;
  if(!L.length||!Rr.length)return fb('진주를 눌러서 양쪽 접시에 올려 봐!',true);
  if(L.length!==Rr.length)return fb('양쪽에 같은 수만큼 올려야 공평하게 비교할 수 있어!',true);
  const g=[[1,cand.filter(i=>L.includes(i))],[2,cand.filter(i=>Rr.includes(i))],[0,cand.filter(i=>!pos[i])]],ord=used?[0,1,2]:[2,0,1];
  const m=Math.max(...g.map(x=>x[1].length)),r=ord.map(k=>g.find(x=>x[0]===k)).find(x=>x[1].length===m);
  cand=r[1];used++;tilt=r[0]===0?0:r[0]===1?-1:1;
  const t=x=>x.map(nm).join(', ');log.push(`${t(L)} <b>${r[0]===0?'= 무게가 같아요 =':r[0]===1?'← 왼쪽이 가벼워요':'오른쪽이 가벼워요 →'}</b> ${t(Rr)}`);beep(1);draw();
  fb(used<2?(r[0]?'저울이 기울었어! 위로 올라간 쪽이 더 가벼워. 이제 진주를 다시 옮겨서 한 번 더 재 보자.':'양쪽 무게가 똑같아! 그럼 가짜는 어디에 있을까? 진주를 다시 옮겨서 한 번 더 재 보자.'):'저울을 두 번 다 썼어! 기록을 보고 가짜 진주를 눌러 봐.',true)};
 $('#rsBtn').onclick=()=>{if(!done)reset()};
 $('#readBtn').onclick=()=>say(W.lead,'hana');
 $('#hintBtn').onclick=()=>{if(!done){fb(W.hints[Math.min(hi,W.hints.length-1)],true);hi++}};
 draw();
}
function weighAsk(){
 const c=C(),W=c.weigh;let done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','determined')}</div><p>${W.q}</p></div><div class="pic"><table class="tbl"><tr><th>이름</th><th>산 사탕</th><th>먹은 사탕</th><th>남은 사탕</th></tr>${W.rows.map(r=>`<tr><td>${CH[r[0]].n}</td>${r.slice(1).map(n=>`<td>${n}개</td>`).join('')}</tr>`).join('')}</table></div><div class="sus">${c.sus.map(x=>`<button class="scard" data-id="${x.id}"><div class="av">${face(x.id)}</div><b>${CH[x.id].n}</b><span>${W.tag[x.id]}</span></button>`).join('')}</div><div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 auto(W.q,'hana');$('#readBtn').onclick=()=>say(W.q,'hana');$('#hintBtn').onclick=()=>{if(!done)fb(W.qhint,true)};
 $('#mb').querySelectorAll('.scard').forEach(b=>b.onclick=()=>{if(done)return;
  if(b.dataset.id!==c.culprit){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(b.dataset.id==='rina'?'리나는 사탕을 사지 않았어. 표에 있는 친구들을 살펴봐!':W.qwrong,false)}
  done=true;beep(1);b.classList.add('got');fb(W.ok,true,W.btn);$('#fbGo').onclick=()=>{closeM();runScript('reveal')};
 });
}
/* 꽃 미로 지도:""")
R(".routew{display:grid;",""".wg{max-width:520px;margin:0 auto}.wbeam svg{display:block;width:100%;margin-bottom:-14px}#wArm{transition:transform .4s}.wpans{display:grid;grid-template-columns:1fr 1fr;gap:18px}.wpan{border:4px solid #c9973a;border-top-width:2px;border-radius:14px 14px 46px 46px;background:#fff4d8;min-height:92px;padding:4px 12px 12px;text-align:center;transition:transform .4s}.wpan small,.wtray small{display:block;font-size:14px;color:#8a6a34}.wpan>div,#wT{display:flex;flex-wrap:wrap;gap:6px;justify-content:center}
.wtray{margin-top:24px;border-radius:18px;background:#26366b;padding:6px 12px 12px;text-align:center;min-height:84px}.wtray small{color:#cfd8f5}.prl{width:48px;height:48px;border-radius:50%;border:2px solid #cfc6bb;background:radial-gradient(circle at 34% 30%,#fff 0 18%,#f6efe8 45%,#dccfc6 100%);font-size:20px;color:#5b4a3f;padding:0;box-shadow:0 2px 4px rgba(0,0,0,.25)}.prl.fake{background:radial-gradient(circle at 34% 30%,#fff 0 15%,#ffe1ec 45%,#f6a8c4 100%);border-color:#e0578a;box-shadow:0 0 0 5px rgba(242,180,31,.7)}
.wlog{margin:10px auto 4px;max-width:520px;padding:0;list-style:none;text-align:center;font-size:17px;min-height:1.5em}.wlog i{font-style:normal;background:#f3ead6;border-radius:9px;padding:1px 9px;margin-right:9px;font-size:15px}.wlog b{font-weight:400;color:#c2405f;margin:0 6px}#okBtn[hidden]{display:none}
.mirq{display:flex;justify-content:center;gap:44px;font-size:76px;line-height:1.3;color:var(--navy2)}.mirq span:first-child{color:#e8604f}.mirn{max-width:460px;margin:6px auto;padding:26px 16px;border-radius:14px;background:#ffe3ea;border:3px solid #eaa3b5;text-align:center;font-size:36px;color:#7a2f47}.mirn span{display:inline-block;transform:scaleX(-1)}.opts.one{grid-template-columns:minmax(0,1fr)}
.routew{display:grid;""")
R("꽃 미로 지도에서 길을 찾으며 수수께끼","꽃 미로 지도에서 길을 찾고 저울 두 번으로 가짜 진주를 찾으며 수수께끼")
open(p,'w',encoding='utf8').write(s);print('ok')
