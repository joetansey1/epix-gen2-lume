from PIL import Image,ImageDraw,ImageFont
from math import *
import random
random.seed(121)
S=4
im=Image.new('RGB',(416*S,)*2)
d=ImageDraw.Draw(im)
gold='#e7ba67';hi='#fff0b0';shadow='#795027';white='#f3f2de';dark='#091e18';lume='#e4f2da'
def disk(x,y,r,c):d.ellipse(tuple(round(k*S) for k in (x-r,y-r,x+r,y+r)),c)
def pt(a,r,w=0):
 a=radians(a)
 return (208+r*sin(a)+w*cos(a),208-r*cos(a)+w*sin(a))
def poly(a,p,c):d.polygon([(round(x*S),round(y*S)) for x,y in [pt(a,*q) for q in p]],c)
def line(a,r,t,c,w):d.line(tuple(round(k*S) for k in (*pt(a,r),*pt(a,t))),c,round(w*S))
def box(p,c,r):d.rounded_rectangle(tuple(x*S for x in p),r*S,c)
def label(x,y,t,n,c,f='NimbusSans-Regular',a=0,stretch=1):
 font=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/'+f+'.otf',int(n*S))
 b=font.getbbox(t)
 layer=Image.new('RGBA',(b[2]-b[0]+10,b[3]-b[1]+10))
 ImageDraw.Draw(layer).text((5-b[0],5-b[1]),t,font=font,fill=c)
 layer=layer.resize((int(layer.width*stretch),layer.height)).rotate(-a,expand=True,resample=Image.Resampling.BICUBIC)
 im.paste(layer,(round(x*S-layer.width/2),round(y*S-layer.height/2)),layer)
white='#faf9f4'; ivory='#dfc595'; black='#101114'
for r,c in [(208,'#929395'),(206,'#090a0d'),(177,'#67686a'),(175,'#212226'),(172,black)]:disk(208,208,r,c)
for r in range(171,0,-1):
 v=16+int(9*(1-r/171))
 disk(208,208,r,(v,v+1,v+3))
for r,v in [(156,39),(155,7),(153,15),(151,21)]:
 d.ellipse(((208-r)*S,)*2+((208+r)*S,)*2,outline=(v,v,v),width=S)
for j,c in enumerate('TACHYMETRE'):
 a=(j-4.5)*2.55
 label(*pt(a,194),c,11,white,'NimbusSans-Bold',a)
for n in [500,400,350,300,250,225,200,180,170,160,150,140,130,120,110,100,95,90,85,80,75,70,65,60]:
 a=21600/n
 label(*pt(a,194 if n!=60 else 182),str(n),12 if n!=60 else 9,white,'NimbusSans-Bold',a,.88)
 if n!=60:disk(*pt(a,182),1.3,white)
for n in range(61,131):
 if n%5:disk(*pt(21600/n,182),.65,white)
for i in range(300):
 a=i*1.2
 line(a,157 if i%5==0 else 163,169,white,1.5 if i%5==0 else .72)
 if i%25==0:
  line(a,134,163,ivory,5)
  if i==0:
   line(a,130,161,ivory,8)
   for w in (-6,6):disk(*pt(a,150,w),2,ivory)
label(208,98,'Ω',22,white,'NimbusRoman-Regular')
label(208,115,'OMEGA',16,white,'NimbusSans-Bold',0,1.04)
label(208,135,'Speedmaster',22,white,'Z003-MediumItalic')
label(208,150,'PROFESSIONAL',10,white)
for x,y,total,step in [(122,208,60,20),(294,208,30,10),(208,294,12,3)]:
 disk(x,y,42,'#37383a')
 for r in range(82,0,-1):
  v=12+int(15*exp(-(r-75)**2/12))+r%3*2
  disk(x,y,r/2,(v,v+1,v+3))
 def q(i,r):
  a=i*2*pi/total
  return x+r*sin(a),y-r*cos(a)
 for j in range(total):
  l=8 if j%(step/2 if total!=12 else 3)==0 else 4
  d.line(tuple(round(k*S) for k in (*q(j,39-l),*q(j,39))),white,5 if l==8 else 3)
  if j%step==0:label(*q(j,25),str(j or total),13,white)
 if x!=122:
  d.line((x*S,(y+10)*S,x*S,(y-36)*S),white,2*S)
  disk(x,y,4,white);disk(x,y,1.4,'#444')
label(185,360,'T SWISS',7,white,a=8)
label(231,360,'MADE T',7,white,a=-8)
def save(name,n):im.resize((n,n),Image.Resampling.LANCZOS).save(name)
save('resources/dial.png',416)
d.line((128*S,200*S,98*S,240*S),white,2*S)
disk(122,208,4,white);disk(122,208,1.5,'#444')
for a,r,w in [(304,106,5),(48,148,4)]:
 poly(a,[(-14,-3),(r-10,-w),(r,0),(r-10,w),(-14,3)],white)
 line(a,29,r-13,ivory,4)
line(0,-46,166,white,1.6)
poly(0,[(129,-5),(145,0),(129,5)],white)
line(0,-50,-27,white,4)
disk(208,208,7,white);disk(208,208,3,'#666')
save('Preview.png',416);save('resources/icon.png',60)
