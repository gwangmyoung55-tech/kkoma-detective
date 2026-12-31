import os,zipfile
from PIL import Image
G='/home/user/detective-game/'
os.chdir(G+'prompts')
s=open('assets3.html').read()
head=s[:s.find('</style>')].replace('에셋 설정서 3','3장 그림 다시 받기')
head+='''.refs{display:grid;grid-template-columns:repeat(5,1fr);gap:2.5mm;margin:2mm 0 4mm}.refs figure{margin:0;background:#f4f6fb;border:1px solid #c9d2e6;border-radius:3mm;padding:2mm;text-align:center;page-break-inside:avoid}.refs img{width:100%;height:36mm;object-fit:contain}.refs figcaption{font-size:8.5pt;line-height:1.35}.refs b{display:block;color:#1d2b55}
.hana{display:flex;gap:5mm;align-items:flex-start}.hana .big{width:62mm;background:#f4f6fb;border-radius:4mm;padding:3mm}.hana .big img{width:100%}.hana ul{margin:0}
.poses{display:flex;gap:3mm;margin:3mm 0}.poses img{height:38mm;background:#f4f6fb;border-radius:3mm;padding:1.5mm}.faces img{height:22mm;width:22mm;border-radius:50%;margin-right:2mm}
.now{display:flex;gap:4mm;align-items:flex-start;margin:2mm 0}.now img{width:78mm;border-radius:3mm;border:2px solid #e8604f}.now div{flex:1;font-size:9.5pt}
</style></head><body>'''
STY=s[s.find('STYLE: Polished'):s.find('</div>',s.find('STYLE: Polished'))]
AV="AVOID: no text, no letters, no watermark, no logo, no signature, no photorealism, no 3D render, no scary or dark horror mood, no weapons, no blood, no extra fingers, no distorted hands, no brown flat cap, no newsboy cap, no necktie on Hana."
HL="Hana must look exactly like the attached Hana image: a 9-year-old girl with a brown bob haircut, a RED deerstalker detective hat with ear flaps and a little bow, a RED scarf, a beige double-breasted trench coat with a belt and a small brown satchel, a navy skirt, dark navy tights and red shoes, holding a magnifying glass."
KL="Kong is the orange tabby cat from the attached image, with a red bow tie and a little gold bell."
H=[head]
H.append('<div class="cover"><h1>꼬마탐정 하나<br>3장 그림 다시 받기</h1><p>하나의 모습이 원래와 다르게 나온 그림 4장을 다시 만들기 위한 안내서예요.</p><p>하나 기준 그림, 함께 첨부할 캐릭터 그림, 다시 받을 그림별 프롬프트를 모았어요. 첨부용 그림 파일은 함께 보내는 <b>3장_참고그림.zip</b>에 들어 있어요.</p><p style="margin-top:10mm;font-size:11pt;opacity:.85">구성: 사용법 · 하나 기준 그림 · 함께 첨부할 캐릭터 · 다시 받을 그림 4장</p></div>')
H.append(f'''<section><h2>1. 사용법</h2><ol>
<li><b>3장_참고그림.zip</b>을 풀면 캐릭터 그림 파일이 나와요. 프롬프트마다 적힌 "함께 첨부할 그림"을 Gemini에 같이 올려 주세요.</li>
<li><b>하나 그림(hana_stand.png)은 4장 모두 꼭 첨부</b>해 주세요. 이번에 하나가 갈색 납작 모자와 넥타이 차림으로 나온 건 하나 그림이 첨부되지 않아서예요.</li>
<li>프롬프트의 [STYLE], [AVOID] 자리에는 아래 문장을 넣어 주세요. 이번 [AVOID]에는 <b>"갈색 납작 모자, 넥타이 금지"</b>가 더 들어 있어요.</li>
<li>나온 그림에서 하나가 <b>빨간 탐정 모자 + 빨간 목도리</b>를 하고 있는지 먼저 확인해 주세요. 아니면 한 번 더 만들어 주세요.</li>
<li>크기는 모두 <b>가로 16:9</b>예요. 다 만든 그림은 이 대화에 올려 주시면 바로 바꿔 끼울게요.</li></ol>
<p class="ko">[STYLE] 자리에 넣는 문장</p><div class="p">{STY}</div>
<p class="ko">[AVOID] 자리에 넣는 문장 (이번 그림용)</p><div class="p">{AV}</div></section>''')
H.append(f'''<section class="sec"><h2>2. 하나 기준 그림</h2><div class="hana"><div class="big"><img src="../img/hana_stand.webp"></div><div><h3 style="margin-top:0">하나는 이렇게 생겼어요</h3><ul>
<li><b>빨간 탐정 모자</b> (귀덮개와 작은 리본이 달린 체크무늬 모자)</li><li><b>빨간 목도리</b></li><li>베이지색 <b>더블 단추 트렌치코트</b>, 허리띠, 작은 갈색 가방</li><li>남색 치마, 진한 남색 타이츠, <b>빨간 구두</b></li><li>갈색 단발머리, 큰 갈색 눈, 돋보기</li></ul>
<div class="tip"><b>이렇게 나오면 다시 만들어요:</b> 갈색 납작 모자(헌팅캡), 빨간 넥타이, 셔츠 깃이 보이는 옷</div>
<p class="ko">프롬프트에 함께 들어가는 하나 설명 문장</p><div class="p">{HL}</div></div></div>
<h3>다른 자세 (필요하면 함께 첨부)</h3><div class="poses"><img src="../img/hana_point.webp"><img src="../img/hana_cheer.webp"><img src="../img/hana_note.webp"></div>
<div class="faces"><img src="../img/av_hana_happy.webp"><img src="../img/av_hana_surprised.webp"><img src="../img/av_hana_thinking.webp"><img src="../img/av_hana_laugh.webp"></div></section>''')
cast=[('fb_kong','콩이','주황 줄무늬 고양이, 빨간 나비넥타이, 금방울'),('fb_minji','민지','긴 생머리, 분홍 리본, 분홍 가디건, 흰 원피스'),('fb_junho','준호','파란 모자, 파란 후드티, 청바지'),('fb_sua','수아','양갈래 머리, 보라색 니트, 흰 치마, 음표 가방'),('fb_minjae','민재','동그란 안경, 민트색 티셔츠, 반바지'),('fb_mungchi','뭉치','크림색 강아지, 빨간 목걸이'),('fb_guard','경비 아저씨','남색 경비복과 모자, 콧수염'),('fb_baker','빵집 사장님','단발, 별 머리핀, 민트 셔츠, 크림 앞치마'),('fb_librarian','사서 선생님','동그란 안경, 남색 가디건, 별 책갈피'),('fb_stationer','문구점 사장님','곱슬머리, 무지개 목도리, 청 앞치마'),('fb_curator','관장님','은발 곱슬머리, 반달 안경, 자주색 재킷'),('fb_rina','리나','긴 생머리 옆으로 묶음, 민트 리본, 남색 가디건, 왼손에 카드'),('fb_phantom','괴도 달그림자','실크해트, 은빛 달 가면, 남색 망토')]
H.append('<section class="sec"><h2>3. 함께 첨부할 캐릭터 그림</h2><p class="ko">zip 파일 안에 같은 이름의 PNG가 있어요. 그림마다 필요한 것만 골라 첨부하면 돼요.</p><div class="refs">'+''.join(f'<figure><img src="../img/{f}.webp"><figcaption><b>{n}</b>{f}.png<br>{d}</figcaption></figure>' for f,n,d in [('hana_stand','하나','빨간 탐정 모자, 빨간 목도리, 트렌치코트')]+cast)+'</div></section>')
def item(no,title,cur,prob,att,prompt,fn):
    return f'<div class="k"><h3>{no}. {title}</h3><div class="now"><img src="../img/{cur}"><div><b>지금 그림의 문제</b><br>{prob}<br><br><b>함께 첨부할 그림</b><br>{att}</div></div><div class="p">[STYLE] {prompt} [AVOID]</div><p class="fn">파일 이름: <b>{fn}</b></p></div>'
H.append('<section class="sec"><h2>4. 다시 받을 그림 4장</h2>')
H.append(item('4-1','가짜가 펑! 사라지는 장면 (가장 중요)','cg_poof.jpg','하나가 갈색 납작 모자에 넥타이 차림이에요. 이 그림은 사건 9, 10, 11에서 세 번 나와서 가장 중요해요.','hana_stand.png, fb_kong.png, fb_phantom.png',
 f'Use the attached images as references for the characters. {HL} {KL} Dynamic magical indoor scene: the small child-sized phantom thief Moon Shadow from the attached image (black top hat with a mint green ribbon, silver crescent mask, navy cape) leaping upward and away in a big burst of pastel smoke, silver confetti and sparkles, cape spread wide like wings, top hat tipped in a playful farewell; a discarded rubber disguise mask and a navy calling card with a silver crescent moon fluttering down. In the lower left corner Hana and Kong look up in surprise. Softly blurred museum interior. 16:9 horizontal.','cg_poof.png'))
H.append(item('4-2','가면을 벗는 리나','cg_unmask.jpg','하나가 갈색 납작 모자 차림이에요. 리나는 잘 나왔어요(왼손에 카드, 민트 리본).','hana_stand.png, fb_kong.png, fb_rina.png, fb_phantom.png',
 f'Use the attached images as references for the characters. {HL} {KL} Night scene in a moonlit museum hall with a glass skylight: Rina, the shy 9-year-old girl from the attached image with a long black low side ponytail tied with a mint green ribbon, navy cardigan and white collared dress, has just taken off the silver crescent mask and top hat of the phantom thief, holding the mask in her right hand and a fan of playing cards in her LEFT hand, navy cape still on her shoulders, smiling bashfully with pink cheeks. Hana and Kong in the left foreground look amazed. Silver moonlight and sparkles. 16:9 horizontal.','cg_unmask.png'))
H.append(item('4-3','3장 표지 그림','bg_title3.jpg','하나가 갈색 납작 모자에 넥타이 차림이에요. 오른쪽 3분의 1은 제목 자리로 비워 두어야 해요.','hana_stand.png, fb_kong.png',
 f'Use the attached images as references for the characters. {HL} {KL} Hana on the left third of the picture holding up a navy calling card with a silver crescent moon to her magnifying glass, Kong sitting on her shoulder, in front of a grand children\'s museum at night with a dinosaur skeleton silhouette visible through the glowing windows, a full moon and a small caped silhouette with a top hat standing on the rooftop. Leave the right third of the picture as calm night sky and building for a title. 16:9 horizontal.','bg_title3.png'))
H.append(item('4-4','별 탐정단 2기 결성 (마지막 장면)','cg_ending3.jpg','하나 모습이 다르고, 친구들과 사장님들 얼굴도 기존 캐릭터와 많이 달라요. 사람이 많은 그림이라 첨부할 그림이 많아요. 한 번에 안 되면 아이들 그림만 먼저 첨부해서 만들어 보세요.','hana_stand.png, fb_kong.png, fb_rina.png, fb_minji.png, fb_junho.png, fb_sua.png, fb_minjae.png, fb_mungchi.png, fb_curator.png, fb_guard.png, fb_baker.png, fb_librarian.png, fb_stationer.png',
 f'Use the attached images as references and keep every character exactly as designed. {HL} {KL} Joyful group photo in front of a children\'s museum on a sunny morning. Front row, left to right: Minjae (round glasses, mint t-shirt), Junho (blue cap, blue hoodie), Hana in the center holding up a gold star badge with Kong on her shoulder, Rina (long black side ponytail with mint ribbon, navy cardigan, playing card in her LEFT hand) smiling shyly, Sua (low pigtails, lavender sweater), Minji (long straight hair with a pink bow and a party hat, pink cardigan), and Mungchi the cream puppy at their feet. Back row: the museum director grandmother (silver curly hair, half-moon glasses, plum blazer), the security guard (navy uniform and cap, mustache), the baker (bob hair with gold star hairpin, cream apron), the librarian (round glasses, navy cardigan) and the stationery shop owner (curly hair, rainbow scarf, denim apron), all clapping and smiling. Confetti and golden sparkles. 16:9 horizontal.','cg_ending3.png'))
H.append('<div class="tip"><b>꼭 확인할 것:</b> ① 하나의 빨간 탐정 모자와 빨간 목도리 ② 리나가 카드를 <b>왼손</b>에 들었는지 ③ 빵집 사장님의 별 머리핀 ④ 친구들 옷 색이 기존 그림과 같은지</div></section></body></html>')
open('regen3.html','w').write(''.join(H))
# zip of white-background PNGs
z=zipfile.ZipFile(G+'3장_참고그림.zip','w',zipfile.ZIP_DEFLATED)
for f,_,_ in [('hana_stand',0,0),('hana_point',0,0),('hana_cheer',0,0)]+cast:
    im=Image.open(G+f'img/{f}.webp').convert('RGBA');bg=Image.new('RGBA',(im.width+60,im.height+60),(255,255,255,255));bg.alpha_composite(im,(30,30))
    p=f'/tmp/claude-0/s/081042030113/scratchpad/ch3/{f}.png';bg.convert('RGB').save(p);z.write(p,f+'.png')
z.close();print('ok')
