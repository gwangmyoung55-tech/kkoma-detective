p='/home/user/detective-game/index.html';s=open(p).read()
def R(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:80])
    s=s.replace(a,b)
c=open('/tmp/claude-0/s/081042030113/scratchpad/ch4/case15.js').read().rstrip()
a="'av_junho']\n}\n"
R(a,a.rstrip('\n')+',\n'+c+'\n')
R(" (사건 15는 곧 열려요!)","")
R("if(c.truth)return rebutStep();","if(c.truth)return rebutStep();if(c.cipher)return cipherStep();")
R("const BADGE=[","""function codeTab(t){return '<div class="ctab">'+t.map((g,i)=>`<span><i>${i+1}</i>${g}</span>`).join('')+'</div>'}
function cipherStep(){
 const c=C(),X=c.cipher,T=X.table,sol={},order=[];
 X.words.forEach(w=>w.forEach(n=>{if(X.blanks.includes(n))order.push(n)}));
 let step=0;
 const letter=()=>'<div class="cletter">'+X.words.map(w=>'<span class="cw">'+w.map(n=>{const b=X.blanks.includes(n),got=!b||sol[n],cur=b&&!sol[n]&&order[step]===n;return `<span class="cc${b?' bl':''}${cur?' cur':''}${b&&sol[n]?' ok':''}"><i>${n}</i><b>${got?T[n-6]:'?'}</b></span>`}).join('')+'</span>').join('')+`<span class="cw sm">${X.smudge}</span></div>`;
 const draw=()=>{
  const n=order[step];
  $('#cbox').innerHTML=letter();
  if(n==null){$('#cq').innerHTML='';$('#copts').innerHTML='';beep(1);fb(X.done,true,X.btn);$('#fbGo').onclick=rebutStep;return}
  const r=n-5,opts=[r,Math.min(20,n),r+1>20?r-1:r+1].map(v=>[v,T[v-1]]);
  const sh=[opts[0],opts[2],opts[1]].sort((a,b)=>((a[0]*7)%5)-((b[0]*7)%5));
  $('#cq').innerHTML=`편지 숫자 <b>${n}</b>에서 5를 빼면? 그 번호의 글자를 골라요.`;
  $('#copts').innerHTML=sh.map(([v,g])=>`<button class="opt" data-v="${v}">${v}번 · ${g}</button>`).join('');
  $('#copts').querySelectorAll('.opt').forEach(b=>b.onclick=()=>{
   if(+b.dataset.v!==r){S.miss++;beep(0);b.classList.remove('bad');void b.offsetWidth;b.classList.add('bad');return fb(`${n}에서 5를 거꾸로 세어 봐! ${n-1}, ${n-2}, ...`,false)}
   beep(1);sol[n]=1;step++;$('#mb .fb').innerHTML='';draw();
  });
 };
 modal(`<div class="lead"><div class="av sm">${face('hana','thinking')}</div><p>${X.lead}</p></div><div id="cbox"></div>${codeTab(T)}<h3 class="q" id="cq"></h3><div class="opts" id="copts"></div>
 <div class="row"><button class="ib" id="hintBtn">콩이 힌트</button><button class="ib" id="readBtn">읽어 주기</button></div><div class="fb"></div>`);
 $('#readBtn').onclick=()=>say(X.lead.replace(/<[^>]+>/g,''),'hana');
 $('#hintBtn').onclick=()=>{const n=order[step];if(n!=null)fb(`${n} - 5 = ${n-5}! 암호표에서 ${n-5}번 글자를 찾아봐.`,true)};
 draw();
}
const BADGE=[""")
R(".stmt.rv{",".ctab{display:grid;grid-template-columns:repeat(10,1fr);gap:4px;max-width:560px;margin:6px auto}.ctab span{background:#fff;border:2px solid #e6d6b3;border-radius:8px;text-align:center;font-size:19px;line-height:1.1;padding:2px 0}.ctab i{display:block;font-style:normal;font-size:12px;color:#9a8a70}\n.cletter{display:flex;flex-wrap:wrap;gap:6px 14px;justify-content:center;background:#fffaf0;border:3px solid #e0c99a;border-radius:16px;padding:10px;margin:6px auto;max-width:620px}.cw{display:flex;gap:3px}.cw.sm{font-size:22px;color:#9fb5cf;align-items:flex-end;letter-spacing:2px}.cc{min-width:38px;text-align:center;border-radius:8px;background:#f3ecdd}.cc i{display:block;font-style:normal;font-size:13px;color:#7c6a4f}.cc b{display:block;font-weight:400;font-size:22px;color:var(--navy2)}.cc.bl{background:#fff1c9}.cc.cur{outline:3px solid #f2b41f;animation:pulse 1s infinite}.cc.ok b{color:#2f9e63}\n.stmt.rv{")
open(p,'w').write(s);print('ok')
