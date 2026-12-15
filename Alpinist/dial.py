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
for r,c in [(208,'#5d685e'),(206,'#0a231c'),(178,'#8f926f'),(177,'#071e17')]:disk(208,208,r,c)
for i in range(5400):
 a=i/15; k=.42+.46*cos(radians(2*a+68))+.08*sin(radians(a))+random.uniform(-.045,.045)
 line(a,0,175,(int(5+34*k),int(47+65*k),int(32+38*k)),1)
for i in range(120):
 a=i*3
 if i%5==0:
  j=i//5
  t=['N','NE','E','SE','S','SW','W','NW'][j//3] if j%3==0 else str(a)
  label(*pt(a,195),t,15 if i%30==0 else 10,'#ff5942' if not i else white,'NimbusSans-Bold' if i%15==0 else 'NimbusSans-Regular',a)
 line(a,180,185 if i%5==0 else 182,white,.85)
for i in range(60):
 a=i*6
 line(a,164 if i%5 else 161,174,white,1 if i%5 else 2)
 if i%5:
  line(a+3,170,174,white,.65)
  continue
 disk(*pt(a,167),5,dark);disk(*pt(a,167),3.5,lume)
 if i%10==0:
  x,y=pt(a,136)
  for dx,dy,c in [(1,2,dark),(0,1,shadow),(-.6,-.6,hi),(0,0,gold)]:
   label(x+dx,y+dy,str(i//5 or 12),39,c,'C059-Bold',0,.89)
 elif i!=15:
  poly(a,[(155,-10),(155,10),(111,0)],shadow)
  poly(a,[(154,-9),(154,0),(114,0)],hi)
  poly(a,[(154,0),(154,9),(114,0)],gold)
label(208,126,'SEIKO',23,'#041811','NimbusRoman-Bold',0,1.1)
label(208,125,'SEIKO',23,hi,'NimbusRoman-Bold',0,1.1)
for k in (-1,1):
 poly(0,[(-54,-10*k),(-54,-5*k),(-70,10*k),(-70,5*k)],white)
 poly(0,[(-54,-10*k),(-61,-10*k),(-64,-7*k),(-64,-2*k),(-62,-4*k),(-61,-7*k)],white)
label(208,287,'Automatic',16,white,'Z003-MediumItalic',0,1.13)
label(208,303,'20 BAR',10,white,'NimbusSans-Bold',0,1.12)
for p,c in [((321,191,362,225),dark),((322,192,361,224),gold),((323,193,360,223),shadow),((324,194,359,222),'#fcf9f0')]:box(p,c,4)
def save(name,n):im.resize((n,n),Image.Resampling.LANCZOS).save(name)
save('resources/dial.png',416)
label(341,208,'14',23,'#131711','NimbusSans-Bold')
hands=[
[(shadow,[(-12,-4),(60,-8),(76,-14),(91,-9),(111,0),(91,9),(76,14),(60,8),(-12,4)]),
(gold,[(-10,-3),(60,-7),(76,-13),(91,-8),(111,0),(91,8),(76,13),(60,7),(-10,3)]),
(hi,[(13,0),(60,-7),(76,-13),(91,-8),(111,0)]),
(lume,[(23,-3),(58,-5),(58,5),(23,3)]),
(lume,[(62,-5),(75,-10),(75,10),(62,5)]),
(lume,[(79,-10),(90,-6),(99,0),(90,6),(79,10)])],
[(shadow,[(-12,-4),(128,-7),(164,0),(128,7),(-12,4)]),
(gold,[(-10,-3),(128,-6),(164,0),(128,6),(-10,3)]),
(hi,[(10,0),(128,-6),(164,0)]),
(lume,[(26,-2),(125,-4),(145,0),(125,4),(26,2)])]]
with open('hands.inc','w') as out:
 for j,parts in enumerate(hands):
  a=[305,60][j]
  print('function draw'+str(j)+'(dc,sleeping) {',file=out)
  for c,p in parts:
   poly(a,p,c)
   print(('if (!sleeping) ' if c!=lume else '')+'{dc.setColor('+('sleeping ? 0x66CBA3 : ' if c==lume else '')+'0x'+c[1:]+',-1);dc.fillPolygon(['+','.join('point(%d,%d)'%q for q in p)+']);}',file=out)
  print('}',file=out)
line(211,-38,172,gold,1.5)
disk(*pt(211,133),7,gold);disk(*pt(211,133),5,lume)
disk(208,208,9,shadow);disk(208,208,7,hi);disk(208,208,4,gold);disk(208,208,2,dark)
save('../Alpinist.png',416);save('resources/icon.png',60)
from pathlib import Path
Path('source/Dial.mc').write_text(Path('base.inc').read_text()+Path('hands.inc').read_text()+'}\n')
