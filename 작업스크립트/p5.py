import sys,os,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
sys.path.insert(0,'/tmp/claude-0/s/081042030113/scratchpad/proc4')
Z='/tmp/claude-0/s/081042030113/scratchpad/ch4/zip/'
O='/home/user/detective-game/img/'
def src(n):
    im=Image.open(Z+n).convert('RGBA');bg=Image.new('RGBA',im.size,(255,255,255,255));bg.alpha_composite(im);return bg.convert('RGB')
def cutout(im,crop=True,t=(232,218,182),shadow=False):
    a=np.array(im).astype(int)
    bgish=(a[...,0]>t[0])&(a[...,1]>t[1])&(a[...,2]>t[2])
    if shadow:  # neutral gray-ish floor shadow
        mx=a.max(axis=2);mn=a.min(axis=2);bgish|=((mx-mn)<14)&(mn>150)
    lab,n=nd.label(bgish)
    edge=set(np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])))-{0}
    fg=~np.isin(lab,list(edge))
    fg=nd.binary_opening(fg,iterations=1)
    lab2,n2=nd.label(fg)
    if n2>1:
        sz=nd.sum(fg,lab2,range(1,n2+1));keep=[i+1 for i,s in enumerate(sz) if s>max(sz)*0.02];fg=np.isin(lab2,keep)
    al=np.array(Image.fromarray((fg*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)))
    out=Image.fromarray(np.dstack([a.astype(np.uint8),al]),'RGBA')
    return out.crop(out.getbbox()) if crop else out
def sw(im,name,maxw=None,maxh=None,q=86):
    im=im.copy();im.thumbnail((maxw or 99999,maxh or 99999),Image.LANCZOS)
    im.save(O+name,'WEBP',quality=q,method=6);print(name,im.size,os.path.getsize(O+name)//1024,'KB')
def sj(im,name,w):
    im=im.copy();im.thumbnail((w,9999),Image.LANCZOS);im.save(O+name,'JPEG',quality=82,optimize=True,progressive=True);print(name,im.size,os.path.getsize(O+name)//1024,'KB')
res=[]
for n,sh in [('fb_eunchan',0),('fb_seola',1),('fb_grandpa',1)]:
    c=cutout(src(n+'.png'),shadow=sh);sw(c,n+'.webp',maxh=900);res.append(c)
for n in ['snowfield','rink','postoffice','clocktower']:
    sj(src('bg_'+n+'.png'),'bg_'+n+'.jpg',1600);sj(src('bg_'+n+'.png'),'th_'+n+'.jpg',480)
sj(src('bg_title4.png'),'bg_title4.jpg',1600)
for n in ['cg_contest','cg_workshop','cg_ending4']:sj(src(n+'.png'),n+'.jpg',1344)
# avatars
for f,boxes,names in [('av_eunchan_sheet',[(40,74,483,587),(532,76,961,587),(1010,74,1439,587)],['eunchan','eunchan_pout','eunchan_laugh']),
                      ('av_seola_sheet',[(51,73,654,684),(690,73,1293,684)],['seola','seola_worried']),
                      ('av_grandpa_sheet',[(79,115,645,654),(690,125,1278,654)],['grandpa','grandpa_sorry'])]:
    im=src(f+'.png')
    for (x0,y0,x1,y1),nm in zip(boxes,names):
        w,h=x1-x0,y1-y0;s=min(w,h)-8;cx=(x0+x1)//2;x=cx-s//2;y=y0+4
        c=im.crop((x,y,x+s,y+s)).resize((256,256),Image.LANCZOS);c.save(O+'av_'+nm+'.webp','WEBP',quality=88,method=6);res.append(c.convert('RGBA'));print('av_'+nm)
# items
for f,names in [('items_common4.png',['trophy','code','badge','glove','yarn','smedal']),('items_snow.png',['qcard','rscarf','sruler','sled','cocoa','prints']),('items_rink.png',['mbox','key','skates','mitten','sscale','medals']),('items_post.png',['envelope','stamps','rstamp','parcel','postcard','thread']),('items_tower.png',['trophy2','tools','tkey','gear','tea','gift'])]:
    sh=cutout(src(f),crop=False);a=np.array(sh)[...,3]>40
    lab,n=nd.label(nd.binary_dilation(a,iterations=14))
    objs=sorted([s for s in nd.find_objects(lab) if (s[0].stop-s[0].start)*(s[1].stop-s[1].start)>12000],key=lambda s:((s[0].start+s[0].stop)//2//432,s[1].start))
    print(f,len(objs))
    for s,nm in zip(objs,names):
        c=sh.crop((s[1].start,s[0].start,s[1].stop,s[0].stop));c=c.crop(c.getbbox());sw(c,'it_'+nm+'.webp',maxw=420,maxh=420);res.append(c)
sheet=Image.new('RGBA',(10*140,5*140),(255,214,200,255))
for k,c in enumerate(res):
    c=c.copy();c.thumbnail((130,130));sheet.alpha_composite(c,((k%10)*140+5,(k//10)*140+5))
sheet.save('/tmp/claude-0/s/081042030113/scratchpad/ch4/rv/check.png')
