from PIL import Image,ImageDraw,ImageFont
from math import sin,cos,pi
s=4
im=Image.new('RGB',(416*s,416*s),'black')
d=ImageDraw.Draw(im)
ink='#202327';gold='#a37639';blue='#103659';paper='#fff6df'
def disk(x,y,r,c):
 d.ellipse(tuple(round(k*s) for k in (x-r,y-r,x+r,y+r)),fill=c)
def pos(i,r):
 a=i*pi/30
 return (208+r*sin(a),208-r*cos(a))
def line(p,q,c,w):
 d.line(tuple(round(k*s) for k in (*p,*q)),c,round(w*s))
def label(x,y,t,n,c=ink,f='C059-Roman'):
 font=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/'+f+'.otf',n*s)
 a,b,u,v=font.getbbox(t)
 d.text((x*s-(a+u)/2,y*s-(b+v)/2),t,c,font=font)
paper='#f6efdb';ink='#201b17';red='#993a22'
for r,c in [(208,'#675947'),(206,'#ae9d7e'),(204,paper),(197,ink),(196,paper),(187,ink),(186.3,paper)]:disk(208,208,r,c)
for i in range(300):
 line(pos(i/5,197),pos(i/5,202),ink,.65)
 if i%5==0:line(pos(i/5,187),pos(i/5,197),ink,1.8 if i%25==0 else 1)
for i in range(12):
 x,y=pos(i*5,155)
 t=str(i or 12)
 f=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/'+('NimbusRoman-Bold' if i in (0,1,11) else 'NimbusSans-Bold')+'.otf',72*s)
 a,b,u,v=f.getbbox(t)
 tile=Image.new('RGBA',(u-a+16,v-b+16))
 ImageDraw.Draw(tile).text((8-a,8-b),t,paper,font=f,stroke_width=6,stroke_fill=ink)
 w=(61 if len(t)>1 else 40)*s
 tile=tile.resize((w,54*s),Image.Resampling.LANCZOS)
 im.paste(tile,(int(x*s-w/2),int((y-27)*s)),tile)
for x in (96,308):
 for r,c in [(67,'#fffdfa'),(66,'#b8aa8e'),(65,paper),(63,ink),(62.3,paper)]:disk(x,208,r,c)
 def p(i,r):return x+r*sin(i*pi/30),208-r*cos(i*pi/30)
 if x==96:
  for i in range(60):
   line(p(i,51 if i%5==0 else 58),p(i,63),ink,1.5 if i%5==0 else .8)
   if i%10==0:label(*p(i,48),str(i or 60),15)
 else:
  disk(x,208,46,ink);disk(x,208,45.3,paper)
  for i in range(15):
   line(p(i*4,59),p(i*4,63),ink,1)
   label(*p(i*4,53),str(i or 15),12,ink,'C059-Bold')
  line((x,214),(x,148),ink,2)
  d.polygon([(x*s,160*s),((x-6)*s,179*s),((x+6)*s,179*s)],ink)
  disk(x,208,7,ink)
for i in range(12):
 x,y=pos(i*5,101 if i not in (3,9) else 126)
 if i in (2,4,8,10):x+=9 if i<6 else -5;y+=14 if i in (2,10) else -14
 label(x,y,str(12+i if i else 24),17,red,'NimbusRoman-Bold')
label(208,133,'Ω',23)
label(208,150,'O M E G A',11,ink,'NimbusRoman-Bold')
def save(name,n):im.resize((n,n),Image.Resampling.LANCZOS).save(name)
save('resources/dial.png',416)
line((96,236),(96,149),ink,1.6);disk(96,208,7,ink)
for i,r in [(50.7,145),(8,182)]:
 def q(l,w):
  x,y=pos(i,l);a=i*pi/30
  return (round((x+w*cos(a))*s),round((y+w*sin(a))*s))
 d.polygon([q(l,w) for l,w in [(0,0),(38,5),(r-25,1),(r-25,-1),(38,-5)]],ink)
 d.ellipse(tuple(round(v*s) for v in [pos(i,r-17)[0]-10,pos(i,r-17)[1]-10,pos(i,r-17)[0]+10,pos(i,r-17)[1]+10]),outline=ink,width=3*s)
 d.polygon([q(r-9,5),q(r+2,0),q(r-9,-5)],ink)
line((208,13),(208,310),ink,2)
for y,r in [(208,15),(66,6),(296,4)]:disk(208,y,r,ink)
save('resources/icon.png',60)
save('../Lawrence.png',416)
