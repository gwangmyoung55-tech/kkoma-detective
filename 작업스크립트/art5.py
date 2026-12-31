# 5장 그림 손질: 원본그림/5장 -> detective-game/img
import os
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage as nd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC=R+'/원본그림/5장/';OUT=R+'/detective-game/img/'
op=lambda n:Image.open(SRC+n+'.webp').convert('RGB')
def cut(im,th,holes=0,keep='big',sat=255):
    a=np.asarray(im).astype(int);mn=a.min(2);sp=a.max(2)-mn
    light=(mn>=th)&(sp<=sat)
    lab,_=nd.label(light)
    edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
    bg=np.isin(lab,list(edge))
    if holes:
        l2,n=nd.label((mn>=242)&~bg);sz=np.bincount(l2.ravel())
        for i in range(1,n+1):
            if sz[i]>=holes:bg|=l2==i
    fg=~bg;l3,n=nd.label(fg,np.ones((3,3)));sz=np.bincount(l3.ravel());sz[0]=0
    fg=l3==sz.argmax() if keep=='big' else np.isin(l3,[i for i in range(n+1) if sz[i]>=keep])
    fg=nd.binary_erosion(fg)
    al=Image.fromarray((fg*255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8))
    o=im.convert('RGBA');o.putalpha(al);return o
def trim(o,p=4):
    b=o.getchannel('A').point(lambda v:255*(v>20)).getbbox()
    return o.crop((max(0,b[0]-p),max(0,b[1]-p),min(o.width,b[2]+p),min(o.height,b[3]+p)))
sv=lambda o,n:o.save(OUT+n+'.webp',quality=88,method=6)
if __name__=='__main__':
    for n in ['fb_doyun','fb_bom']:
        o=trim(cut(op(n),178),2);sv(o.resize((round(o.width*900/o.height),900),Image.LANCZOS),n)
    A={'av_bom':[('av_bom',75,60,440),('av_bom_wink',565,60,440),('av_bom_tear',1045,60,440)],
       'av_doyun':[('av_doyun',120,45,560),('av_doyun_panic',735,45,560)]}
    for f,L in A.items():
        im=op(f)
        for i,(n,x,y,s) in enumerate(L):
            sv(im.crop((x,y,x+s,y+s)).resize((256,256),Image.LANCZOS),n)
    I={'items_common5':['snote','cmap','rticket','hpunch','abadge','stickers'],
       'items_train':['kimbap','emptybox','seatmap','pawtrail','lunchbag','timetable'],
       'items_maze':['camstar','camplain','mazemap','compass','wcan','jug'],
       'items_sea':['pearls','candy','balance','hmirror','shell','binoc'],
       'items_final5':['tcbox','oldletter','oldphoto','oldbadge','bomcap','branch']}
    H={'lunchbag':200,'wcan':200,'balance':60,'compass':100,'binoc':200,'timetable':300,'hpunch':200}
    for f,L in I.items():
        im=op(f)
        for i,n in enumerate(L):
            X=[0,430,735,1152] if f=='items_sea' else [0,384,768,1152];c=im.crop((X[i%3],i//3*432,X[i%3+1],i//3*432+432))
            sv(trim(cut(c,238 if n=='pawtrail' else 244 if n in('seatmap','stickers') else 232,H.get(n,0),keep=40 if n in('pawtrail','balance') else 400)),'it_'+n)
    for n in ['bg_title5','bg_traincar','bg_flowermaze','bg_lighthouse','bg_oldstation','cg_depart','cg_capsule','cg_ending5']:
        op(n).save(OUT+n+'.jpg',quality=88,optimize=True,progressive=True)
    for n in ['traincar','flowermaze','lighthouse','oldstation']:
        op('bg_'+n).resize((480,270),Image.LANCZOS).save(OUT+'th_'+n+'.jpg',quality=85)
