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
ink='#171717'; paper='#fffdf5';blue='#12223b'
for r,c in [(208,'#67655f'),(206,'#c4c0b4'),(204,paper),(202,ink),(201,paper),(178,ink),(177,paper),(168,ink),(167,paper)]:disk(208,208,r,c)
for i in range(60):
 a=i*6
 line(a,168,178,ink,2.4 if i%5==0 else 1.1)
 label(*pt(a,190),str(i or 60),15 if i%5==0 else 12,'#b12821' if i%5==0 else ink,'NimbusSans-Bold',0,.86)
 if i%5==0 and i!=30:label(*pt(a,137,-12 if i==25 else 12 if i==35 else 0),str(i//5 or 12),51,ink,'C059-Bold',0,.87)
label(208,131,'HAMILTON',18,ink,'NimbusRoman-Bold')
for r,c in [(61,'#afa896'),(60,'#fffefa'),(58,ink),(57,paper),(51,ink),(50,paper)]:disk(208,328,r,c)
for i in range(60):
 a=i*pi/30
 def q(r):return 208+sin(a)*r,328-cos(a)*r
 d.line(tuple(round(k*S) for k in (*q(51),*q(58))),ink,8 if i%5==0 else 3)
 if i%10==0:label(*q(39),str(i or 60),15,ink,'C059-Roman')
def save(name,n):im.resize((n,n),Image.Resampling.LANCZOS).save(name)
save('resources/dial.png',416)
d.line((214*S,318*S,181*S,375*S),blue,2*S);disk(208,328,5,blue)
poly(305,[(-12,-3),(68,-4),(79,-2),(88,-11),(99,-9),(119,0),(99,9),(88,11),(79,2),(68,4),(-12,3)],blue)
poly(60,[(-12,-3),(124,-4),(175,0),(124,4),(-12,3)],blue)
disk(208,208,9,blue);disk(208,208,4,'#b69859');disk(208,208,2,ink)
save('Preview.png',416);save('resources/icon.png',60)
