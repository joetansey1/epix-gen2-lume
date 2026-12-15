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
for r,c in [(208,gold),(206,ink),(203,paper),(198,ink),(197,paper),(185,ink),(184,paper)]:disk(208,208,r,c)
for i in range(60):
 line(pos(i,185),pos(i,198),ink,3 if i%5==0 else 1.2)
 if i%5==0:
  disk(*pos(i,191),3.7,ink)
  label(*pos(i,155),str(i//5 or 12),49,'#a32b22' if not i else ink,'C059-Bold')
label(208,104,'Ω',29)
label(208,128,'O M E G A',16,ink,'NimbusRoman-Bold')
for x,t in [(126,'STEPS'),(290,'FLOORS')]:
 for r,c in [(45,gold),(44,paper),(41,ink),(40,'#f6ebcf')]:disk(x,208,r,c)
 for i in range(30):
  a=i*pi/15
  line((x+36*sin(a),208-36*cos(a)),(x+40*sin(a),208-40*cos(a)),gold,1)
 label(x,194,t,11,ink,'NimbusSans-Bold')
label(208,294,'H E J A Z',15,blue,'NimbusRoman-Bold')
label(208,315,'1916',14,gold)
def save(name,n):im.resize((n,n),Image.Resampling.LANCZOS).save(name)
save('resources/dial.png',416)
label(126,218,'8426',19);label(290,218,'12',19)
for i,r,w in [(50.83,119,7),(10,176,5),(33,180,1)]:
 line(pos(i,-22),pos(i,r),blue if w>1 else '#ac3822',w)
disk(208,208,9,blue);disk(208,208,4,gold)
save('resources/icon.png',60)
save('../Preview.png',416)
