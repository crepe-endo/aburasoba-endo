from PIL import Image, ImageDraw, ImageFont
F='/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf'
s=4; ox,oy=120,90
im=Image.new('RGB',(365*s+330,100*s+260),'white'); d=ImageDraw.Draw(im)
f=ImageFont.truetype(F,22); fb=ImageFont.truetype(F,26)
ink=(23,24,27); ai=(28,50,86); g=(150,150,150)
# 背景ゾーン
d.rectangle([ox,oy,ox+132*s,oy+100*s],fill=(236,226,214))
d.rectangle([ox+132*s,oy,ox+170*s,oy+100*s],fill=(240,238,232))
d.rectangle([ox+170*s,oy,ox+365*s,oy+100*s],fill=(222,230,220))
for x,t in [(66,'背後：木の壁'),(151,'塗り壁'),(267,'背後：植栽')]:
    bb=d.textbbox((0,0),t,font=f); d.text((ox+x*s-(bb[2]-bb[0])/2,oy+100*s-34),t,font=f,fill=g)
d.rectangle([ox,oy,ox+365*s,oy+100*s],outline=ink,width=2)
# ロゴ
x0,y0,x1,y1=14,0,123,0  # 上からの位置（中心=下から42cm）
y0,y1=100-30-24,100-30
d.rectangle([ox+x0*s,oy+y0*s,ox+x1*s,oy+y1*s],outline=ai,width=3)
d.text((ox+x0*s+12,oy+y0*s+30),'ロゴ 幅109×高24cm',font=fb,fill=ai)
def dim_h(a,b,y,t):
    d.line([ox+a*s,y,ox+b*s,y],fill=ink,width=1)
    for x in(a,b): d.line([ox+x*s,y-8,ox+x*s,y+8],fill=ink)
    bb=d.textbbox((0,0),t,font=f); d.text((ox+(a+b)/2*s-(bb[2]-bb[0])/2,y-30),t,font=f,fill=ink)
def dim_v(a,b,x,t):
    d.line([x,oy+a*s,x,oy+b*s],fill=ink)
    for y in(a,b): d.line([x-8,oy+y*s,x+8,oy+y*s],fill=ink)
    d.text((x+10,oy+(a+b)/2*s-12),t,font=f,fill=ink)
dim_h(0,365,oy-40,'365cm')
dim_h(0,14,oy+100*s+50,'14')
dim_h(14,123,oy+100*s+50,'109')
dim_v(0,100,ox-90,'100cm')
dim_v(y1,100,ox+365*s+20,'下端から30cm')
dim_v(y0,y1,ox+x1*s+20,'24')
d.text((ox,oy+100*s+110),'ガラス正面図（歩道側から見た向き）　単位：cm',font=f,fill=g)
im.save('../dim.png')
