p='/home/user/detective-game/index.html';s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
c10=open('/tmp/claude-0/s/081042030113/scratchpad/ch3/case10.js').read().rstrip()
a="'av_curator','av_curator_worried','av_rina','av_rina_laugh','av_phantom']\n}\n"
R(a,a.rstrip('\n')+',\n'+c10+'\n')
R(" (사건 10은 곧 열려요!)","")
R("function accuse(){\n const c=C();if(c.lie)return lieStep();","function accuse(){\n const c=C();if(c.lie)return lieStep();if(c.grid)return gridStep();")
R("function footPic(){","""function gridStep(){
 const c=C(),G=c.grid,st={};G.rows.forEach(r=>st[r]=G.cols.map(()=>0));let hi=0;
 const cl=c.clues.filter(x=>S.found[x.k]&&c.need.includes(x.k));
 const draw=()=>{$('#lg').innerHTML=`<tr><th></th>${G.cols.map(([n,col])=>`<th><i style="background:${col}"></i>${n}</th>`).join('')}</tr>`+G.rows.map(r=>`<tr><th><div class="av">${face(r)}</div>${CH[r].n}</th>${st[r].map((v,j)=>`<td><button class="lc v${v}" data-r="${r}" data-j="${j}" aria-label="${CH[r].n} ${G.cols[j][0]}">${v===1?'○':v===2?'×':''}</button></td>`).join('')}</tr>`).join('');
  $('#lg').querySelectorAll('.lc').forEach(b=>b.onclick=()=>{const r=b.dataset.r,j=+b.dataset.j;st[r][j]=(st[r][j]+1)%3;draw()})};
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${G.lead}</p></div><ul class="gclues">${cl.map(x=>`<li><b>${x.c}</b> ${x.t}</li>`).join('')}</ul><table class="lgrid" id="lg"></table>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button><button class="pill" id="okBtn">다 채웠어요</button></div><div class="fb"></div>`);
 draw();
 $('#readBtn').onclick=()=>say(G.lead.replace(/<[^>]+>/g,'')+' '+cl.map(x=>x.t).join(' '),'hana');
 $('#hintBtn').onclick=()=>{fb(G.hints[Math.min(hi,G.hints.length-1)],true);hi++};
 $('#okBtn').onclick=()=>{
  const bad=G.rows.find(r=>st[r].filter(v=>v===1).length!==1||st[r][G.ans[r]]!==1);
  if(bad){S.miss++;beep(0);const n=st[bad].filter(v=>v===1).length;
   return fb(n===0?`${CH[bad].n}의 줄에 ○가 하나도 없어. 단서를 다시 읽어 봐!`:n>1?`${CH[bad].n}의 줄에 ○가 두 개 이상이야. 한 사람은 탁자 하나만!`:`${CH[bad].n}의 ○ 자리를 다시 생각해 봐. 콩이 힌트를 눌러도 좋아!`,false)}
  beep(1);G.rows.forEach(r=>{st[r]=st[r].map((v,j)=>j===G.ans[r]?1:2)});draw();$('#mb').querySelectorAll('.lc').forEach(b=>b.disabled=true);$('#okBtn').remove();
  fb('추리 표 완성! 누가 어느 탁자에 있었는지 모두 알아냈어.',true,'다음');
  $('#fbGo').onclick=()=>gridAsk();
 };
}
function gridAsk(){
 const c=C(),G=c.grid;let done=false;
 modal(`<div class="lead"><div class="av sm">${face('hana','determined')}</div><p>${G.q}</p></div><div class="sus">${c.sus.map(x=>`<button class="scard" data-id="${x.id}"><div class="av">${face(x.id)}</div><b>${CH[x.id].n}</b><span>${G.cols[G.ans[x.id]][0]} 탁자</span></button>`).join('')}</div><div class="fb"></div>`);
 $('#mb').querySelectorAll('.scard').forEach(b=>b.onclick=()=>{
  if(done)return;if(b.dataset.id!==c.culprit){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(G.wrong,false)}
  done=true;beep(1);b.classList.add('got');fb(G.right,true,G.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};
 });
}
function beakerPic(n){let t='';for(let i=1;i<=5;i++){const y=170-i*26;t+=`<line x1="118" y1="${y}" x2="138" y2="${y}" stroke="#4a6a8a" stroke-width="2"/><text x="146" y="${y+5}" font-size="13" fill="#4a6a8a">${i*100}</text>`}
 return `<svg viewBox="0 0 260 200" width="260" height="200" style="display:block;margin:0 auto"><rect x="108" y="${170-n*26}" width="84" height="${n*26}" fill="#8fd0f5" opacity=".85"/><path d="M100 22 L100 172 Q100 182 110 182 L190 182 Q200 182 200 172 L200 22" fill="none" stroke="#4a6a8a" stroke-width="5"/><path d="M92 22 L208 22" stroke="#4a6a8a" stroke-width="5" stroke-linecap="round"/>${t}<text x="40" y="190" font-size="14" fill="#7a5a12">(mL)</text></svg>`}
function scalePic(n){let t='';for(let i=0;i<=10;i++){const a=(-120+i*24)*Math.PI/180,x1=130+Math.sin(a)*80,y1=120-Math.cos(a)*80,x2=130+Math.sin(a)*(i%5?70:64),y2=120-Math.cos(a)*(i%5?70:64);t+=`<line x1="${x1.toFixed(1)}" y1="${y1.toFixed(1)}" x2="${x2.toFixed(1)}" y2="${y2.toFixed(1)}" stroke="#2a1f1d" stroke-width="${i%5?2:3.5}"/>`;if(i%5===0)t+=`<text x="${(130+Math.sin(a)*50).toFixed(1)}" y="${(126-Math.cos(a)*50).toFixed(1)}" text-anchor="middle" font-size="14">${i===0?'0':i===5?'500g':'1kg'}</text>`}
 const a=-120+n*24;return `<svg viewBox="0 0 260 200" width="260" height="200" style="display:block;margin:0 auto"><rect x="50" y="30" width="160" height="165" rx="26" fill="#e9e4da" stroke="#9c8f7a" stroke-width="4"/><circle cx="130" cy="120" r="88" fill="#fffaf0" stroke="#9c8f7a" stroke-width="4"/>${t}<line x1="130" y1="120" x2="130" y2="52" stroke="#e8604f" stroke-width="4" stroke-linecap="round" transform="rotate(${a} 130 120)"/><circle cx="130" cy="120" r="7" fill="#e8604f"/><rect x="70" y="8" width="120" height="16" rx="8" fill="#c8a14a"/></svg>`}
function magnetPic(){let g='';for(let k=0;k<3;k++){const x=20+k*82;g+=`<g transform="translate(${x},20)"><path d="M10 0 h20 v60 a20 20 0 0 0 40 0 v-60 h-0 h20 v60 a40 40 0 0 1 -80 0z" fill="#e8604f" transform="scale(.82)"/><rect x="8" y="0" width="17" height="14" fill="#cfd6e0"/><rect x="49" y="0" width="17" height="14" fill="#cfd6e0"/>${[0,1,2,3].map(i=>`<rect x="${4+i*17}" y="${100+(i%2)*10}" width="10" height="26" rx="5" fill="none" stroke="#6b7a8a" stroke-width="3"/>`).join('')}</g>`}
 return `<svg viewBox="0 0 270 170" width="270" height="170" style="display:block;margin:0 auto">${g}</svg>`}
function footPic(){""")
R(".moons{display:flex;",""".lgrid{border-collapse:separate;border-spacing:6px;margin:6px auto}.lgrid th{font-weight:400;font-size:17px;color:var(--navy2)}.lgrid th i{display:block;width:30px;height:12px;border-radius:6px;margin:0 auto 3px}.lgrid tr th:first-child{text-align:left;display:flex;align-items:center;gap:8px;min-width:120px}.lgrid .av{width:46px;height:46px;flex:0 0 46px}
.lc{width:64px;height:56px;border-radius:14px;background:#fff;border:3px solid var(--line);font-size:32px;line-height:1}.lc.v1{color:#2f9e63;border-color:#2f9e63;background:#e9f8ef}.lc.v2{color:#c9493b;background:#fff1ee}.lc:disabled{opacity:1}
.gclues{margin:4px 0 6px;padding-left:22px;font-size:16px;line-height:1.5}.gclues b{font-weight:400;color:var(--coralD)}b.o{color:#2f9e63}b.x{color:#c9493b}
.moons{display:flex;""")
open(p,'w').write(s);print('ok')
