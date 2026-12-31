p='/home/user/detective-game/index.html';s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
c=open('/tmp/claude-0/s/081042030113/scratchpad/ch3/case12.js').read().rstrip()
a="'it_moon3','it_train','av_attendant','av_attendant_flustered','av_rina_surprised']\n}\n"
R(a,a.rstrip('\n')+',\n'+c+'\n')
R("정체를 밝힐 차례예요! (최종 사건은 곧 열려요!)","정체를 밝힐 차례예요!")
R("if(sc.startsWith('r_')&&count()","if(sc==='reveal'&&C().pz.code)return C().pz.code();\n if(sc.startsWith('r_')&&count()")
# multi grid
R("const bad=G.rows.find(r=>st[r].filter(v=>v===1).length!==1||st[r][G.ans[r]]!==1);",
  "const A=r=>[].concat(G.ans[r]);const bad=G.multi?G.rows.find(r=>!st[r].every((v,j)=>(v===1)===A(r).includes(j))):G.rows.find(r=>st[r].filter(v=>v===1).length!==1||st[r][G.ans[r]]!==1);")
R("if(bad){S.miss++;beep(0);const n=st[bad].filter(v=>v===1).length;\n   return fb(",
  "if(bad){S.miss++;beep(0);const n=st[bad].filter(v=>v===1).length;\n   if(G.multi)return fb(`${CH[bad].n}의 줄을 다시 살펴봐! 단서에 ${CH[bad].n}의 이름이 나오는 흔적에만 ○를 그려요.`,false);\n   return fb(")
R("G.rows.forEach(r=>{st[r]=st[r].map((v,j)=>j===G.ans[r]?1:2)});","G.rows.forEach(r=>{st[r]=st[r].map((v,j)=>A(r).includes(j)?1:2)});")
R("fb('추리 표 완성! 누가 어느 탁자에 있었는지 모두 알아냈어.',true,'다음');","fb(G.multi?'조건 표 완성! 누가 어떤 흔적을 가졌는지 모두 정리했어.':'추리 표 완성! 누가 어느 탁자에 있었는지 모두 알아냈어.',true,'다음');")
R("<span>${G.cols[G.ans[x.id]][0]} 탁자</span>","<span>${G.multi?'○ '+[].concat(G.ans[x.id]).length+'개':G.cols[G.ans[x.id]][0]+' 탁자'}</span>")
R("done=true;beep(1);b.classList.add('got');fb(G.right,true,G.btn);$('#fbGo').onclick=()=>{closeM();runScript('end')};\n });\n}\nconst hm=",
  "done=true;beep(1);b.classList.add('got');fb(G.right,true,G.btn);$('#fbGo').onclick=()=>{closeM();runScript(G.after||'end')};\n });\n}\nconst hm=")
R("function beakerPic(n){","""function handPic(){const P=[['rina',1],['minjae',1],['junho',1],['minji',0],['sua',0]];
 return '<div class="hands">'+P.map(([id,l])=>`<div><svg viewBox="0 0 60 70" width="60" height="70" style="transform:scaleX(${l?-1:1})"><g fill="${l?'#f0664f':'#4d86d9'}"><rect x="8" y="30" width="40" height="34" rx="14"/><rect x="12" y="10" width="8" height="30" rx="4"/><rect x="22" y="4" width="8" height="34" rx="4"/><rect x="32" y="6" width="8" height="32" rx="4"/><rect x="42" y="14" width="7" height="26" rx="3.5"/><rect x="-2" y="34" width="20" height="8" rx="4" transform="rotate(35 8 38)"/></g></svg><b>${CH[id].n}</b></div>`).join('')+'</div>'}
function mintGraph(){const D=[['rina',8],['minjae',6],['minji',3],['junho',0],['sua',0]];
 return '<table class="tbl pg"><caption>민트 사탕을 먹은 개수</caption>'+D.map(([id,n])=>`<tr><th>${CH[id].n}</th><td>${'<i class="bg"></i>'.repeat(Math.floor(n/5))}${'<i class="sm"></i>'.repeat(n%5)}</td></tr>`).join('')+'</table><p class="pgk"><i class="bg"></i> 5개 &nbsp; <i class="sm"></i> 1개</p>'}
function beakerPic(n){""")
R(".moons{display:flex;",""".hands{display:flex;gap:10px;justify-content:center}.hands div{display:flex;flex-direction:column;align-items:center;font-size:16px}.hands b{font-weight:400}.hp{font-size:52px;line-height:1.1}.hp.l{filter:hue-rotate(-30deg) saturate(3);transform:scaleX(-1)}.hp.r{filter:hue-rotate(190deg) saturate(2.5)}
.pg td{text-align:left;min-width:180px}.pg i,.pgk i{display:inline-block;border-radius:50%;background:radial-gradient(circle at 35% 30%,#e9fff6,#5cc9a7);border:2px solid #2f9e83;margin:0 2px;vertical-align:middle}.pg i.bg,.pgk i.bg{width:30px;height:30px}.pg i.sm,.pgk i.sm{width:16px;height:16px}.pgk{text-align:center;margin:4px 0 0;font-size:15px}
.frames3{display:flex;gap:10px;justify-content:center}.frames3 i{width:84px;height:100px;border:8px solid #d6a73c;background:#f5ecd6;border-radius:4px}.frames3 i.m{box-shadow:6px 6px 0 -2px #7fe0c2}
.moons.lk .mc{width:90px}
.moons{display:flex;""")
open(p,'w').write(s);print('ok')
