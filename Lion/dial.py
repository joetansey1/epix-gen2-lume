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
red='#ff4130';ink='#1b1511'
for r,c in [(208,'#999899'),(206,'#0c0c0e'),(181,'#514332'),(179,'#b38b62')]:disk(208,208,r,c)
for j in range(-185,186):
 phase=random.uniform(0,6.28)
 for x in range(-180,180,2):
  y=j+3.8*sin(x/30+j/20)+1.7*sin(x/10-j/30)+.6*sin(x/4+phase)
  if x*x+y*y>176**2:continue
  k=1+.13*cos((x+y*.46)/48)+.09*sin(x/17+phase)+random.uniform(-.11,.11)
  def tone(v):return tuple(min(255,int(b*k*v)) for b in (183,141,91))
  for off,v in [(0,.8),(.45,1.12)]:
   d.line(((208+x)*S,(208+y+off)*S,(210+x)*S,(208+y+off+.28*cos(x/10))*S),tone(v),3)
for i in range(600):
 a=i*.6
 line(a,196 if i%50==0 else 181 if i%10==0 else 198 if i%5 else 194,204,red if i%5==0 and i%10 else white,1.6 if not i%10 else .6)
 if i%50==0:
  label(*pt(a,187),str(i//10 or 60).zfill(2),10,white,'NimbusSans-Bold',a)
  r=154 if i%150==0 and i else 134
  w=12 if not i else 8
  poly(a,[(r-3,0),(r,-w),(179,-w),(179,w),(r,w)],'#292728')
  poly(a,[(r,0),(r+2,-w+1),(178,-w+1),(178,w-1),(r+2,w-1)],'#73777b')
  poly(a,[(r,0),(r+2,-w+1),(178,-w+1),(174,0)],'#f7f7f5')
  poly(a,[(r+3,-w+4),(174,-w+4),(174,w-4),(r+3,w-4)],'#e9f2ef')
  if not i:line(a,r,178,ink,2)
for y,t,n in [(98,'GS',29),(121,'Grand Seiko',18),(232,'TENTAGRAPH',10),(245,'HI-BEAT 36000',9)]:
 label(208,y,t,n,ink,'NimbusRoman-Bold' if y<130 else 'NimbusSans-Bold')
for x,y,total,step in [(107,208,30,10),(309,208,60,15),(208,309,12,3)]:
 disk(x,y,50,'#efd19f');disk(x,y,49,'#392d23')
 for r in range(96,0,-1):
  v=16+int(36*exp(-(r-86)**2/32))+r%3*2
  disk(x,y,r/2,(v+103,v+67,v+37) if x==309 else (v,v,v+1))
 def q(i,r):
  a=i*2*pi/total
  return x+r*sin(a),y-r*cos(a)
 for j in range(total):
  l=8 if j%(5 if total!=12 else 3)==0 else 4
  d.line(tuple(round(k*S) for k in (*q(j,45-l),*q(j,45))),white,5 if l==8 else 3)
  if j%step==0:label(*q(j,29),str(j or total),13,white,'NimbusSans-Bold')
 if x!=309:
  d.line((x*S,(y+10)*S,x*S,(y-42)*S),red,3*S)
  disk(x,y,4,red);disk(x,y,1.4,'#444')
box((290,292,320,318),'#e3c394',1)
box((292,294,318,316),'#171416',1)
def save(name,n):im.resize((n,n),Image.Resampling.LANCZOS).save(name)
save('resources/dial.png',416)
label(305,305,'14',17,white,'NimbusSans-Bold')
d.line((315*S,200*S,285*S,240*S),white,2*S)
disk(309,208,4,white);disk(309,208,1.5,'#444')
for a,r,w in [(304,103,9),(48,172,7)]:
 poly(a,[(-12,-4),(r-19,-w),(r,0),(r-19,w),(-12,4)],'#343437')
 poly(a,[(-12,0),(r,0),(r-19,-w),(-12,-4)],'#ffffff')
 line(a,35,r-19,'#edfaff',6)
line(0,-18,198,red,1.6)
line(0,-18,-9,red,5)
disk(208,208,7,white);disk(208,208,3,'#55667a')
save('Preview.png',416);save('resources/icon.png',60)
# A fixed-size date atlas keeps all 31 dates aligned.
im=Image.new('RGB',(26*8*S,22*4*S),'#171416')
for i in range(31):label(i%8*26+13,i//8*22+11,str(i+1),17,white,'NimbusSans-Bold')
im.resize((208,88),Image.Resampling.LANCZOS).save('resources/dates.png')
