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
from pathlib import Path
trench='Trench' in Path('resources/resources.xml').read_text()
ink='#191918';navy='#102744';blue='#254b79';red='#a72d1b'
paper='#fcf9ef' if trench else '#f1e7cf'
for r,c in [(208,'#49433b'),(207,'#c8c2b5'),(205,'#8f8776'),(203,paper)]:disk(208,208,r,c)
if not trench:
 for i in range(12500):
  x,y=pt(random.random()*360,202*sqrt(random.random()))
  disk(x,y,random.uniform(.1,.65),random.choice(['#dfd2b8','#eddec4','#f8efd9']))
for r in [199,184]:
 disk0=(208-r)*S;disk1=(208+r)*S
 d.ellipse((disk0,disk0,disk1,disk1),outline=ink,width=4)
for i in range(60):
 a=i*6
 line(a,184,199,ink,3 if i%5==0 else 1.3)
 if i%5:continue
 disk(*pt(a,191.5),4 if trench else 4.8,ink)
 if i==30 and trench:
  label(208,252,'18',18,red,'NimbusRoman-Bold')
  continue
 x,y=pt(a,148)
 t=str(i//5 or 12)
 if trench:
  f=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf',S*67)
  b=f.getbbox(t);tile=Image.new('RGBA',(b[2]-b[0]+20,b[3]-b[1]+20))
  ImageDraw.Draw(tile).text((10-b[0],10-b[1]),t,paper,font=f,stroke_width=8,stroke_fill=ink)
  tile=tile.resize(((61 if len(t)>1 else 39)*S,51*S))
  im.paste(tile,(int(x*S-tile.width/2),int(y*S-tile.height/2)),tile)
  label(*pt(a,106,(-17 if i==25 else 17 if i==35 else 0)),str(i//5+12 if i else 24),18,red,'NimbusRoman-Bold')
 else:label(x,y,t,52,ink,'NimbusSans-Bold',stretch=.93)
label(208,137 if trench else 117,'Ω',26,ink,'NimbusRoman-Regular')
label(208,156 if trench else 139,'OMEGA',16 if trench else 19,ink,'NimbusRoman-Bold' if trench else 'NimbusSans-Regular',stretch=1.1)
if trench:
 for r,c in [(62,'#c7bca9'),(61,'#fffdf8'),(59,ink),(58,paper),(51,ink),(50.3,paper)]:disk(208,328,r,c)
 for i in range(60):
  a=i*pi/30
  def q(r):return 208+sin(a)*r,328-cos(a)*r
  d.line(tuple(round(k*S) for k in (*q(51),*q(59))),ink,7 if i%5==0 else 3)
  if i%10==0:label(*q(39),str(i or 60),15,ink)
def save(path,n):im.resize((n,n),Image.Resampling.LANCZOS).save(path)
save('resources/dial.png',416)
with open('source/Shapes.mc','w') as f:
 print('class PeriodView extends TimeView { function initialize() { TimeView.initialize(); }',file=f)
 for j,(a,r,w) in enumerate([(305,124,10),(60,188,7)]):
  if trench:
   parts=[(navy,[(-15,-4),(r-62,-5),(r-38,-w),(r-20,-w+2),(r,0),(r-20,w-2),(r-38,w),(r-62,5),(-15,4)]),
   (paper,[(22,-2),(r-65,-2),(r-65,2),(22,2)]),
   (paper,[(r-59,-2),(r-40,3-w),(r-40,w-3),(r-59,2)]),
   (paper,[(r-36,3-w),(r-22,5-w),(r-10,0),(r-22,w-5),(r-36,w-3)])]
  else:
   parts=[(navy,[(-14,-3),(r-35,-w+3),(r,0),(r-35,w-3),(-14,3)]),(blue,[(0,0),(r-35,-w+4),(r-4,0)])]
  print('function hand'+str(j)+'(dc) {',file=f)
  for c,p in parts:
   poly(a,p,c)
   print('dc.setColor(0x'+c[1:]+',Graphics.COLOR_TRANSPARENT);dc.fillPolygon(['+','.join('point(%d,%d)'%q for q in p)+']);',file=f)
  print('}',file=f)
 print('}',file=f)
if trench:
 d.line((214*S,318*S,181*S,375*S),navy,2*S);disk(208,328,5,navy)
else:
 line(210,-44,195,red,2);line(210,-45,-26,red,4)
disk(208,208,9,navy);disk(208,208,4,'#b69859');disk(208,208,2,ink)
save('resources/icon.png',60);save('Preview.png',416)
