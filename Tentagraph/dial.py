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
white='#faf9f4'; ivory='#eee8cd'; black='#101114'
for r,c in [(208,'#929395'),(206,'#090a0d'),(177,'#67686a'),(175,'#212226'),(172,black)]:disk(208,208,r,c)
disk(208,208,172,'#071321')
for i in range(3000):
 a=i*.12
 k=.56+.32*cos(radians(2*a-95))+.1*sin(radians(5*a))
 for r in range(18,164,12):
  b=k+random.uniform(-.23,.23)
  line(a,r,min(r+random.randint(13,22),163),(max(4,int(14*b)),int(31+56*b),int(58+85*b)),random.uniform(.4,1.7))
for i in range(5200):
 a=random.random()*360;r=random.uniform(40,159)
 line(a,r,min(163,r+random.randint(2,13)),random.choice(['#0a2341','#0d3358','#42729e','#123f70']),.28)
for j,c in enumerate('TACHYMETER'):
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
  r=126 if i%75 else 150
  if i==0:r=129
  w=10 if i==0 else 6
  poly(a,[(r,-w),(156,-w),(156,w),(r,w)],'#738396')
  poly(a,[(r,-w),(156,-w),(154,-w+2),(r+2,-w+2)],'#fafafa')
  poly(a,[(r+2,-w+2),(154,-w+2),(154,w-2),(r+2,w-2)],'#dee7ec')
  line(a,r+2,155,'#445267',2)
  line(a,155,160,'#e2fff4',w*1.6)
label(208,98,'GS',27,'#e6ecf0','NimbusRoman-Bold')
label(208,120,'Grand Seiko',17,white,'NimbusRoman-Bold')
label(208,234,'TENTAGRAPH',9,white,'NimbusSans-Bold')
label(208,246,'HI-BEAT 36000',8,white)
for x,y,total,step in [(107,208,30,10),(309,208,60,15),(208,309,12,3)]:
 disk(x,y,47,'#68829b')
 for r in range(92,0,-1):
  v=12+int(15*exp(-(r-85)**2/12))+r%3*2
  disk(x,y,r/2,(v-5,v+10,v+32))
 def q(i,r):
  a=i*2*pi/total
  return x+r*sin(a),y-r*cos(a)
 for j in range(total):
  l=8 if j%(5 if total!=12 else 3)==0 else 4
  d.line(tuple(round(k*S) for k in (*q(j,43-l),*q(j,43))),white,5 if l==8 else 3)
  if j%step==0:label(*q(j,28),str(j or total),13,white)
 if x!=309:
  d.line((x*S,(y+10)*S,x*S,(y-40)*S),white,2*S)
  disk(x,y,4,white);disk(x,y,1.4,'#444')

box((290,292,320,318),'#b2c2ce',1)
box((292,294,318,316),'#061122',1)
def save(name,n):im.resize((n,n),Image.Resampling.LANCZOS).save(name)
save('resources/dial.png',416)
label(305,305,'14',17,white,'NimbusSans-Bold')
d.line((315*S,200*S,285*S,240*S),white,2*S)
disk(309,208,4,white);disk(309,208,1.5,'#444')
for a,r,w in [(304,103,9),(48,157,6)]:
 poly(a,[(-12,-4),(r-19,-w),(r,0),(r-19,w),(-12,4)],'#929fad')
 poly(a,[(-12,0),(r,0),(r-19,-w),(-12,-4)],'#ffffff')
 line(a,35,r-19,'#edfaff',6)
line(0,-18,168,white,1.6)
line(0,-18,-9,white,5)
disk(208,208,7,white);disk(208,208,3,'#55667a')
save('Preview.png',416);save('resources/icon.png',60)
# A fixed-size date atlas keeps all 31 dates aligned.
im=Image.new('RGB',(26*8*S,22*4*S),'#061122')
for i in range(31):label(i%8*26+13,i//8*22+11,str(i+1),17,white,'NimbusSans-Bold')
im.resize((208,88),Image.Resampling.LANCZOS).save('resources/dates.png')
