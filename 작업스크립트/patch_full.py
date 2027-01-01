# 전체화면 버튼 넣기. 실행: python3 patch_full.py
import os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../detective-game/index.html')
s=open(P,encoding='utf-8',newline='').read()
def rep(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
IC='<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="fo" d="M4 9V4h5M15 4h5v5M20 15v5h-5M9 20H4v-5"/><path class="fi" d="M9 4v5H4M20 9h-5V4M15 20v-5h5M4 15h5v5"/></svg>'
rep('/* game */\n','''/* 전체화면 버튼 */
.fsb{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-width:48px}.fsb[hidden]{display:none}.fsb svg{flex:none}
.fsb .fi,.fsb.on .fo{display:none}.fsb.on .fi{display:inline}
#title .fsb{position:absolute;top:14px;right:16px;z-index:2;background:rgba(29,43,85,.8);border-color:var(--gold);color:#fff}
.bar .fsb{padding:6px 9px}
/* game */
''')
rep('<section id="title" class="screen on">\n','<section id="title" class="screen on">\n <button class="ib fsb" id="fsBtn" hidden>'+IC+'<span>전체화면</span></button>\n')
rep('  <button class="pill" id="noteBtn">','  <button class="ib fsb" id="fsBtn2" hidden>'+IC+'</button>\n  <button class="pill" id="noteBtn">')
rep("$('#noteBtn').onclick=notebook;\n","""$('#noteBtn').onclick=notebook;
/* 전체화면: 지원하지 않는 기기에서는 버튼을 숨김 */
{const D=document,R=D.documentElement,B=[$('#fsBtn'),$('#fsBtn2')],cur=()=>D.fullscreenElement||D.webkitFullscreenElement;
const req=R.requestFullscreen||R.webkitRequestFullscreen,out=D.exitFullscreen||D.webkitExitFullscreen;
const draw=()=>{const on=!!cur(),t=on?'전체화면 끄기':'전체화면';B.forEach(b=>{b.classList.toggle('on',on);b.setAttribute('aria-label',t);b.title=t});$('#fsBtn span').textContent=on?'작게 보기':'전체화면'};
const fail=()=>{B.forEach(b=>b.hidden=true);modal('<h3>전체화면을 켤 수 없어요</h3><p class="vtip">이 화면에서는 전체화면이 안 돼요. 게임은 그대로 할 수 있어요!</p>')};
if(req&&out&&(D.fullscreenEnabled||D.webkitFullscreenEnabled)){B.forEach(b=>{b.hidden=false;b.onclick=async()=>{const on=cur();try{await(on?out.call(D):req.call(R))}catch(e){if(!on)fail()}}});
 D.addEventListener('fullscreenchange',draw);D.addEventListener('webkitfullscreenchange',draw);draw()}}
""")
open(P,'w',encoding='utf-8',newline='').write(s)
