import os
os.chdir('/home/user/detective-game/prompts')
s=open('assets3.html').read()
head=s[:s.find('</style>')].replace('에셋 설정서 3','에셋 설정서 6')+'''.refrow{display:flex;gap:3mm;margin:2mm 0}.refrow img{height:34mm;background:#f4f6fb;border-radius:3mm;padding:1.5mm}</style>'''
STYLE=s[s.find('STYLE: Polished'):s.find('</div>',s.find('STYLE: Polished'))]
AV="AVOID: no text, no letters, no watermark, no logo, no signature, no photorealism, no 3D render, no scary or dark horror mood, no weapons, no blood, no extra fingers, no distorted hands, no brown flat cap, no newsboy cap, no necktie on Hana."
REF="Use the attached image as the reference. Keep the exact same character design: same face, hair, clothes and colors."
HL="Hana must look exactly like the attached Hana image: a 9-year-old girl with a brown bob haircut, a RED deerstalker detective hat with ear flaps and a little bow, a RED scarf, a beige double-breasted trench coat with a belt and a small brown satchel, a navy skirt, dark navy tights and red shoes, holding a magnifying glass."
KL="Kong is the orange tabby cat from the attached image, with a red bow tie and a little gold bell."
EL="Eunchan is the boy from the attached image: round silver glasses, navy beret with a silver star pin, navy duffle coat with toggle buttons, silver-gray scarf."
REFS="Use the attached images as references and keep every character exactly as designed."
rows=[]
def item(no,title,tag,ko,prompt,fn,where,att=None):
    rows.append(f'<tr><td>{no}</td><td>{fn}</td><td>{"필수" if tag else "있으면 좋음"}</td><td>{where}</td><td>☐</td></tr>')
    t='<span class="tag t1">필수</span>' if tag else '<span class="tag t2">있으면 좋음</span>'
    a=f'<p class="ko"><b>함께 첨부할 그림:</b> {att}</p>' if att else ''
    return f'<div class="k"><h3>{no}. {title} {t}</h3><p class="ko">{ko}</p>{a}<div class="p">[STYLE] {prompt} [AVOID]</div><p class="fn">파일 이름: <b>{fn}</b></p></div>'

