from PIL import Image, ImageDraw, ImageFont
import numpy as np
S=10; W,H=365,100
FB='/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf'
FM='/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
col=(255,255,255,240)
def spaced(d,x,y,t,f,track):
    for ch in t:
        d.text((x,y),ch,font=f,fill=col); x+=d.textlength(ch,font=f)+track
    return x-track
def width(d,t,f,track): return sum(d.textlength(c,font=f) for c in t)+track*(len(t)-1)
L=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(L)
x0=14
cap1=12.0; cap2=7.0; gap=5.0     # 1行目キャップ高12cm、2行目7cm
f1=ImageFont.truetype(FB,int(cap1*S/0.727)); f2=ImageFont.truetype(FM,int(cap2*S/0.727))
t1,t2='CREPE ENDO','× UMACHA'
tr1=cap1*S*0.06; tr2=cap2*S*0.18
total=cap1+gap+cap2; top=100-42-total/2
a1=f1.getbbox('E'); a2=f2.getbbox('U')
spaced(d,x0*S,top*S-a1[1],t1,f1,tr1)
w1=width(d,t1,f1,tr1)/S
w2=width(d,t2,f2,tr2)
# 2行目は1行目と幅をそろえる
tr2=(w1*S-sum(d.textlength(c,font=f2) for c in t2))/(len(t2)-1)
spaced(d,x0*S,(top+cap1+gap)*S-a2[1],t2,f2,tr2)
print('logo w=%.1f h=%.1f top=%.1f bottom_from_glass=%.1f'%(w1,total,top,100-top-total))
im=Image.open('../before.jpg').convert('RGBA')
quad=[(290,510),(1300,515),(1300,782),(290,782)]; src=[(0,0),(W*S,0),(W*S,H*S),(0,H*S)]
A=[];B=[]
for (x,y),(X,Y) in zip(quad,src):
    A+=[[x,y,1,0,0,0,-X*x,-X*y],[0,0,0,x,y,1,-Y*x,-Y*y]];B+=[X,Y]
c=np.linalg.solve(np.array(A,float),np.array(B,float))
im.alpha_composite(L.transform(im.size,Image.PERSPECTIVE,list(c),Image.BICUBIC))
im.convert('RGB').save('../mock.jpg',quality=92)
