import os
D=os.path.dirname(os.path.abspath(__file__));p=os.path.dirname(D)+'/detective-game/index.html';s=open(p,encoding='utf8').read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90])
    s=s.replace(a,b)
c=open(D+'/case18.js',encoding='utf8').read().rstrip()
i=s.index('const CH5=[');j=s.rindex('\n}\n};',0,i);s=s[:j]+'\n},\n'+c+'\n};'+s[j+5:]
R(" (사건 18은 곧 열려요!)","")
R("if(c.seat)return seatStep();","if(c.seat)return seatStep();if(c.route)return routeStep();")
R("const NOTE=[","""/* 꽃 미로 지도: 가로 6칸 x 세로 5칸, 정문은 왼쪽 아래 (0,0), 위가 북쪽 */
const MZ={w:6,h:5,s:60,x:24,y:30},mzX=x=>MZ.x+x*MZ.s+MZ.s/2,mzY=y=>MZ.y+(MZ.h-1-y)*MZ.s+MZ.s/2;
function mazeSvg(paths,marks,cam){
 let g='';for(let y=0;y<MZ.h;y++)for(let x=0;x<MZ.w;x++)g+=`<rect class="mcell" data-c="${x},${y}" x="${mzX(x)-27}" y="${mzY(y)-27}" width="54" height="54" rx="10" fill="${(x+y)%2?'#eef7dc':'#e3f1cb'}" stroke="#a9cb84" stroke-width="2"/>`;
 const star=(x,y)=>{let p=[];for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,q=i%2?9:20;p.push((x+Math.cos(a)*q).toFixed(1)+','+(y+Math.sin(a)*q).toFixed(1))}return `<polygon points="${p.join(' ')}" fill="#ffd34d" stroke="#c48a12" stroke-width="2.5" stroke-linejoin="round"/>`};
 const W=MZ.x*2+MZ.w*MZ.s,H=MZ.y*2+MZ.h*MZ.s;
 return `<svg viewBox="0 0 ${W} ${H}" class="mzmap" role="img" aria-label="꽃 미로 지도"><rect x="2" y="2" width="${W-4}" height="${H-4}" rx="20" fill="#cfe6ae" stroke="#7fa85a" stroke-width="3"/>${g}
 <g font-size="17" fill="#3f6226" text-anchor="middle"><text x="${W/2}" y="23">북</text><text x="${W/2}" y="${H-10}">남</text><text x="${W-14}" y="${H/2+6}">동</text><text x="14" y="${H/2+6}">서</text></g>
 <g pointer-events="none">${cam?star(mzX(cam[0]),mzY(cam[1])):''}
 ${paths.map(p=>{const P=p.pts.map(([x,y])=>[mzX(x)+p.o,mzY(y)+p.o]),e=P[P.length-1];return (P.length>1?`<polyline points="${P.map(q=>q.join()).join(' ')}" fill="none" stroke="${p.c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity=".88"/>`:'')+`<circle cx="${e[0]}" cy="${e[1]}" r="9" fill="${p.c}" stroke="#fff" stroke-width="3"/>`}).join('')}
 ${(marks||[]).map(([t,x,y])=>`<text x="${mzX(x)}" y="${mzY(y)+10}" text-anchor="middle" font-size="30" fill="#1d2b55">${t}</text>`).join('')}<text x="${mzX(0)}" y="${mzY(0)+25}" text-anchor="middle" font-size="16" fill="#c2405f" stroke="#fff" stroke-width="5" stroke-linejoin="round" paint-order="stroke">정문</text></g></svg>`}
function routePts(legs,n){let x=0,y=0;const P=[[0,0]];legs.slice(0,n).forEach(([d,k])=>{x+=d==='동'?k:d==='서'?-k:0;y+=d==='북'?k:d==='남'?-k:0;P.push([x,y])});return P}
const routeAll=(T,n)=>T.people.map((p,i)=>({c:p.c,o:(i-1.5)*6,pts:routePts(p.legs,n(i))}));
function routeStep(){
 const c=C(),T=c.route;let pi=0,li=0,missed=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${T.lead}</p></div>
 <div class="routew"><div class="stalk">${T.people.map(p=>`<div class="sfr rfr" data-p="${p.id}" style="--rc:${p.c}"><span class="av">${face(p.id)}</span><span><b>${CH[p.id].n}</b>${p.legs.map(([d,n])=>`<em>${d}쪽 ${n}칸</em>`).join('')}</span></div>`).join('')}</div><div id="mzBox"></div></div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 const say1=()=>{const p=T.people[pi],[d,n]=p.legs[li];return `${CH[p.id].n}의 길이야. ${li?'거기서 ':'정문에서 '}${d}쪽으로 ${n}칸!`};
 const draw=()=>{$('#mzBox').innerHTML=mazeSvg(routeAll(T,i=>i<pi?9:i===pi?li:0).filter((_,i)=>i<=pi),[],T.cam);
  $('#mb').querySelectorAll('.rfr').forEach((el,i)=>{el.classList.toggle('cur',i===pi);el.classList.toggle('set',i<pi);el.querySelectorAll('em').forEach((e,j)=>{e.classList.toggle('now',i===pi&&j===li);e.classList.toggle('ok',i<pi||(i===pi&&j<li))})});
  $('#mzBox').querySelectorAll('.mcell').forEach(r=>r.onclick=()=>pick(r.dataset.c))};
 const pick=k=>{if(pi>=T.people.length)return;
  const p=T.people[pi],P=routePts(p.legs,li+1),want=P[li+1].join();
  if(k!==want){if(!missed){S.miss++;missed=true}beep(0);return fb(`앗, 그 칸이 아니야. ${say1()} 지금 있는 칸은 세지 말고 다음 칸부터 세어 봐.`,false)}
  missed=false;li++;beep(1);
  if(li===p.legs.length){li=0;pi++}
  draw();
  if(pi===T.people.length){fb('네 명의 길을 모두 그렸어! 이제 별 칸을 지나간 길을 찾아보자.',true,'다음');$('#fbGo').onclick=routeAsk}
  else fb(li?`좋아! ${say1()}`:`길 하나 완성! 다음은 ${say1()}`,true)};
 draw();
 $('#hintBtn').onclick=()=>{if(pi<T.people.length)fb(say1()+' 위쪽이 북쪽, 오른쪽이 동쪽이야.',true)};
 $('#readBtn').onclick=()=>say(T.lead+(pi<T.people.length?' '+say1():''),'hana');
}
function routeAsk(){
 const c=C(),T=c.route;let done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','determined')}</div><p>${T.q}</p></div><div class="pic">${mazeSvg(routeAll(T,()=>9),[],T.cam)}</div><div class="sus">${c.sus.map(x=>`<button class="scard" data-id="${x.id}"><div class="av">${face(x.id)}</div><b>${CH[x.id].n}</b><span><i class="rdot" style="background:${T.people.find(p=>p.id===x.id).c}"></i>${T.tag[x.id]}</span></button>`).join('')}</div><div class="fb"></div>`);
 auto(T.q,'hana');
 $('#mb').querySelectorAll('.scard').forEach(b=>b.onclick=()=>{if(done)return;
  if(b.dataset.id!==c.culprit){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(T.qwrong,false)}
  done=true;beep(1);b.classList.add('got');fb(T.ok,true,'들어 보자');$('#fbGo').onclick=rebutStep;
 });
}
const NOTE=[""")
R(".mc.bd.nt img{width:96%}",""".mc.bd.nt img{width:96%}
.routew{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:14px;align-items:center}.mzmap{width:min(100%,420px);display:block;margin:0 auto}#mzBox .mcell{cursor:pointer}.pic .mzmap{max-height:300px}
.rfr b{color:var(--rc)}.rfr.cur{border-color:var(--rc);box-shadow:0 0 0 3px rgba(0,0,0,.08)}.rfr em{font-style:normal;display:inline-block;margin:2px 4px 0 0;padding:1px 7px;border-radius:9px;background:#f3ead6;font-size:15px}.rfr em.ok{background:#d9edc8}.rfr em.now{background:var(--rc);color:#fff}.rdot{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:5px}
@media (max-width:600px){.routew{grid-template-columns:minmax(0,1fr)}}""")
R("<i>${NOTE[i-1]} 쪽지</i>","<i>${NOTE[i-1]}</i>")
R("좌석표를 맞추며 수수께끼","좌석표를 맞추고 꽃 미로 지도에서 길을 찾으며 수수께끼")
open(p,'w',encoding='utf8').write(s);print('ok')
