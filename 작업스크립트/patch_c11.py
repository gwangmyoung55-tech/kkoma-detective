p='/home/user/detective-game/index.html';s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
c=open('/tmp/claude-0/s/081042030113/scratchpad/ch3/case11.js').read().rstrip()
a="'it_mint','it_wrapper','av_curator_worried','av_rina_laugh']\n}\n"
R(a,a.rstrip('\n')+',\n'+c+'\n')
R(" (사건 11은 곧 열려요!)","")
R("if(c.grid)return gridStep();","if(c.grid)return gridStep();if(c.tl)return tlStep();")
R("function beakerPic(n){","""const hm=m=>`${Math.floor(m/60)}시${m%60?' '+(m%60)+'분':''}`;
function tlStep(){
 const c=C(),T=c.tl,got={},span=T.to-T.from,X=m=>((m-T.from)/span*100).toFixed(2)+'%';
 let ticks='';for(let m=T.from;m<=T.to;m+=15)ticks+=`<span style="left:${X(m)}">${hm(m)}</span>`;
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${T.lead}</p></div>
 <div class="tl"><div class="tlh"><div></div><div class="tlax">${ticks}</div></div>${T.rows.map(([id,act,st,du,op,src],i)=>`<div class="tlr" data-i="${i}"><div class="tln"><div class="av">${face(id)}</div><p><b>${CH[id].n}</b>${act}<small>${hm(st)}부터 ${du}분 · ${src}</small></p></div><div class="tlt"><div class="tlbar" style="left:${X(st)};width:0"></div><div class="tlop">끝난 시각: ${op.map(m=>`<button class="pill2" data-m="${m}">${hm(m)}</button>`).join('')}</div></div></div>`).join('')}
 <div class="tlnow" style="left:calc(var(--tlx) + (100% - var(--tlx)) * ${(T.at-T.from)/span})" hidden><b>${hm(T.at)}</b></div></div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div><div id="tlq"></div>`);
 $('#readBtn').onclick=()=>say(T.lead.replace(/<[^>]+>/g,''),'hana');
 $('#hintBtn').onclick=()=>{const r=T.rows.find((_,i)=>!got[i]);if(r)fb(`${CH[r[0]].n}: ${hm(r[2])}에서 ${r[3]}분이 지나면 몇 시 몇 분일까? 긴바늘이 ${r[3]/5}칸 숫자만큼 움직여!`,true)};
 $('#mb').querySelectorAll('.tlr').forEach(row=>{const i=+row.dataset.i,[id,,st,du]=T.rows[i];
  row.querySelectorAll('.pill2').forEach(b=>b.onclick=()=>{if(got[i])return;
   if(+b.dataset.m!==st+du){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(`${hm(st)}에서 ${du}분이 지나면? 다시 계산해 봐!`,false)}
   got[i]=1;beep(1);b.classList.add('on');row.querySelector('.tlbar').style.width=(du/span*100).toFixed(2)+'%';row.querySelector('.tlbar').textContent=`~${hm(st+du)}`;row.querySelector('.tlop').classList.add('done');
   {const f=$('#mb .fb');f.className='fb';f.innerHTML=''}
   if(Object.keys(got).length===T.rows.length)setTimeout(tlAsk,700);
  })});
 function tlAsk(){
  $('#mb').querySelector('.tlnow').hidden=false;$('#hintBtn').parentNode.remove();let done=false;
  $('#tlq').innerHTML=`<h3 class="q">${T.q}</h3><div class="sus">${c.sus.map(x=>`<button class="scard" data-id="${x.id}"><div class="av">${face(x.id)}</div><b>${CH[x.id].n}</b><span>${x.alibi}</span></button>`).join('')}</div><div class="fb" id="tlfb"></div>`;
  auto(T.q,'hana');
  $('#tlq').querySelectorAll('.scard').forEach(b=>b.onclick=()=>{if(done)return;const f=$('#tlfb');
   const show=(t,ok,btn)=>{f.className='fb '+(ok?'ok':'no');f.innerHTML=`<div class="av sm">${face('kong')}</div><p>${t}</p>${btn?`<button class="pill" id="fbGo">${btn}</button>`:''}`;auto(t,'kong')};
   if(b.dataset.id!==c.culprit){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return show(T.wrong,false)}
   done=true;beep(1);b.classList.add('got');show(T.right,true,T.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};f.scrollIntoView({block:'nearest'});
  });
  $('#tlq').scrollIntoView({block:'nearest',behavior:'smooth'});
 }
}
function beakerPic(n){""")
R(".moons{display:flex;",""".tl{--tlx:210px;position:relative;margin:6px 0}.tlh{display:grid;grid-template-columns:var(--tlx) 1fr}.tlax{position:relative;height:24px;border-bottom:3px solid #c9bba6}.tlax span{position:absolute;transform:translateX(-50%);font-size:14px;color:#7a6a55;white-space:nowrap}
.tlr{display:grid;grid-template-columns:var(--tlx) 1fr;align-items:center;border-bottom:2px dashed #eadfca;padding:6px 0}.tln{display:flex;gap:8px;align-items:center}.tln .av{width:52px;height:52px;flex:0 0 52px}.tln p{margin:0;font-size:16px;line-height:1.3}.tln b{display:block;font-weight:400;color:var(--navy2);font-size:18px}.tln small{display:block;font-size:13px;color:#8a7a62}
.tlt{position:relative;min-height:62px}.tlbar{position:absolute;top:4px;height:24px;border-radius:12px;background:linear-gradient(90deg,#7fc6ff,#4d86d9);color:#fff;font-size:13px;line-height:24px;text-align:right;padding-right:6px;white-space:nowrap;transition:width .6s ease-out;overflow:hidden;box-sizing:border-box}
.tlop{position:absolute;left:0;right:0;bottom:0;display:flex;gap:6px;align-items:center;justify-content:flex-end;font-size:14px;color:#7a6a55}.tlop.done{opacity:.55}.pill2{min-height:34px;padding:2px 10px;border-radius:12px;background:#fff;border:3px solid var(--line);font-size:16px}.pill2.on{border-color:#2f9e63;background:#e9f8ef}.pill2.bad{animation:shake .35s;border-color:var(--coral)}
.tlnow{position:absolute;top:0;bottom:0;width:0;border-left:4px solid #e8604f;pointer-events:none}.tlnow b{position:absolute;top:-4px;left:4px;background:#e8604f;color:#fff;font-weight:400;font-size:13px;padding:1px 6px;border-radius:8px;white-space:nowrap}
.tix{text-align:center;font-size:44px;letter-spacing:6px}.tpair{display:flex;align-items:center;justify-content:center;gap:10px}.tpair .clk{width:150px;height:150px}.tpair b{font-size:34px;color:var(--coralD)}
.cardgrid{display:grid;grid-template-columns:repeat(4,34px);gap:6px;justify-content:center}.cardgrid i{height:46px;border-radius:5px;background:#1d2b55;border:2px solid #c9d2ee;box-shadow:inset 0 0 0 3px #1d2b55,inset 0 0 0 4px #8a97c2}
@media (max-width:820px){.tl{--tlx:150px}.tln .av{display:none}}
.moons{display:flex;""")
open(p,'w').write(s);print('ok')
