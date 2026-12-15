"""Render native 416 px night UI assets. Run from this directory or the source bundle."""
from PIL import Image,ImageDraw,ImageFilter,ImageChops,ImageFont
from pathlib import Path
from math import sin,cos,pi
import re,sys
root=Path(__file__).resolve().parent.parent
# Linear falloff is approximated by two Gaussian lobes and an inset core.
pal={'Alpinist':('baffe1','38d98d'),'Moon':('e0e9a5','92b559'),'Reduced':('b5f8bf','60cc81'),
 'Tentagraph':('bcffed','44cfa9'),'Lion':('c6ffda','4fe49a'),'Lawrence':('d6dc97','a7ad53'),
 'Trench':('e4e4a3','acb559'),'Rail':('c6b794','8f714b'),'RAF':('abb9b6','57838a'),'Hejaz':('badfbd','60976e')}
S=4
def rgb(hexstr):return bytes.fromhex(hexstr)
def canvas(size):
 global mask,d
 mask=Image.new('L',tuple(i*S for i in size));d=ImageDraw.Draw(mask)
def circle(x,y,r,c=255):
 d.ellipse(tuple(round(z*S) for z in (x-r,y-r,x+r,y+r)),fill=c)
def polygon(p,c=255):d.polygon([(round(x*S),round(y*S)) for x,y in p],c)
def render(name,transparent=False):
 m=mask.resize(tuple(i//S for i in mask.size),Image.Resampling.LANCZOS)
 edge=m.filter(ImageFilter.GaussianBlur(.85))
 near=m.filter(ImageFilter.GaussianBlur(2.45))
 far=m.filter(ImageFilter.GaussianBlur(6.7))
 def mul(im,f):return im.point(lambda v: min(255,round(v*f)))
 def add(*args):
  out=args[0]
  for t in args[1:]:out=ImageChops.add(out,t)
  return out
 glow=add(mul(near,.65),mul(far,.58))
 glow=ImageChops.multiply(glow,ImageChops.invert(m))
 body=ImageChops.multiply(m,edge.point(lambda x:135+x*.47))
 channels=[add(mul(body,v/255),mul(glow,w/255)) for v,w in zip(rgb(core),rgb(aura))]
 if transparent:
  # Store unassociated alpha for overlays so crossing hands and indices remain visible.
  alpha=add(m,glow)
  data=[bytes(c.tobytes()) for c in channels]
  channels=[Image.frombytes('L',m.size,bytes(min(255,int(255*v/max(1,a))) for v,a in zip(c,alpha.tobytes()))) for c in data]
  out=Image.merge('RGBA',(*channels,alpha))
 else:out=ImageChops.add(Image.merge('RGB',channels),base)
 out.save(res/(name+'.png'))
def marker(r,w):
 return 208+r*sin(a)+w*cos(a),208-r*cos(a)+w*sin(a)
def ring(x,y,r,n):
 bg.ellipse((x-r,y-r,x+r,y+r),outline='#121716')
 for j in range(n):
  b=2*pi*j/n
  bg.line([(x+u*sin(b),y-u*cos(b)) for u in (r-1,r-(6 if j%5==0 else 3))],fill='#26302d')
def night():
 global a,base,bg
 canvas((416,416))
 base=Image.new('RGB',(416,416),(1,2,2));bg=ImageDraw.Draw(base)
 vintage=face in ['Lawrence','Trench','RAF','Rail','Hejaz']
 for i in range(12):
  a=i*pi/6
  if face=='Alpinist':circle(*marker(167,0),3.5)
  elif vintage:
   if face in ['Trench','Lawrence']:
    if face=='Trench' and i==6:continue
    x,y=marker(148 if face=='Trench' else 155,0)
    t=str(i or 12)
    f=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf',60*S)
    b=f.getbbox(t);tile=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8))
    ImageDraw.Draw(tile).text((4-b[0],4-b[1]),t,255,font=f,stroke_width=0)
    tile=tile.resize(((56 if len(t)>1 else 33)*S,44*S))
    mask.paste(tile,(int(x*S-tile.width/2),int(y*S-tile.height/2)))
   elif face=='Rail':polygon([marker(r,w) for r,w in [(168,-1.2),(178,-1.2),(178,1.2),(168,1.2)]])
   else:circle(*marker(191,0),4 if face=='RAF' else 3.7)
  else:
   if face in ['Moon','Reduced']:
    start=130 if not i else 151 if face=='Reduced' and i%3==0 else 136 if face=='Reduced' else 134
    end=163;w=4 if not i else 2.5
    if not i:
     for z in [-6,6]:circle(*marker(150,z),2)
   elif face=='Lion':
    start=137 if not i else 157 if i%3==0 else 137;end=174;w=8 if not i else 4
   else:start=155;end=160;w=8 if not i else 4.8
   polygon([marker(start,-w),marker(end,-w),marker(end,w),marker(start,w)])
   if not i and face=='Lion':polygon([marker(136,-1),marker(175,-1),marker(175,1),marker(136,1)],0)
 if face in ['Rail','Trench','Lawrence']:
  for x,y,r in ([(96,208,66),(308,208,66)] if face=='Lawrence' else [(208,328,60)]):
   circle(x,y,r,0);ring(x,y,r-3,60 if x!=308 else 15)
  if face=='Lawrence':bg.line((308,154,308,218),'#45504a',2)
 if face in ['Moon','Reduced','Lion','Tentagraph']:
  off=86 if face=='Moon' else 101
  r=39 if face=='Moon' else 43
  for x,y,n in [(208-off,208,60 if face=='Moon' else 30),(208+off,208,30 if face=='Moon' else 60),(208,208+off,12)]:
   ring(x,y,r,n)
   if n!=60:bg.line((x,y-r+3,x,y+8),'#394440',2)
 if face=='Hejaz':
  for x in [126,290]:ring(x,208,40,30)
 if face=='Alpinist':bg.rounded_rectangle((322,192,361,224),4,fill='#07100e',outline='#24322a')
 if face in ['Lion','Tentagraph']:bg.rectangle((290,292,320,318),outline='#1e2926')
 render('night')
 for j in range(2):
  canvas((64,240))
  def hand(p,c=255):polygon([(32+y,210-x) for x,y in p],c)
  if face in ['Alpinist','Trench','RAF','Rail']:
   src=(root/face/'source'/('Dial.mc' if face=='Alpinist' else 'Shapes.mc')).read_text()
   block=src.split('function '+('draw' if face=='Alpinist' else 'hand')+str(j)+'(')[1].split('\n}')[0]
   for line in block.splitlines():
    if face=='Alpinist' and '0xe4f2da' not in line:continue
    if face=='Trench' and '0xfcf9ef' not in line:continue
    if face=='RAF' and '0x254b79' in line:continue
    p=[(int(x),int(y)) for x,y in re.findall(r'point\((-?\d+),(-?\d+)\)',line)]
    if p:hand(p)
  elif face=='Lawrence':
   r=[145,182][j]
   hand([(0,0),(38,5),(r-25,1),(r-25,-1),(38,-5)])
   circle(32,227-r,10);circle(32,227-r,7,0)
   hand([(r-9,5),(r+2,0),(r-9,-5)])
  elif face=='Hejaz':
   r,w=[(119,3.5),(176,2.5)][j];hand([(-22,-w),(r,-w),(r,w),(-22,w)])
  else:
   start,end,w=([29,[93,135][j],2] if face in ['Moon','Reduced'] else [35,[84,153 if face=='Lion' else 138][j],3])
   hand([(start,-w),(end,-w),(end,w),(start,w)])
  render(['hour','minute'][j],True)
 if face=='Alpinist':
  canvas((32,32));circle(16,16,5);render('pip',True)
 if face in ['Tentagraph','Lion']:
  atlas=Image.new('RGB',(208,88),'#030604');ad=ImageDraw.Draw(atlas)
  f=ImageFont.truetype('/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf',16)
  for j in range(31):ad.text((j%8*26+13,j//8*22+12),str(j+1),font=f,anchor='mm',fill='#75847c')
  atlas.save(res/'dimdate.png')
for face in sys.argv[1:] or pal:
 core,aura=pal[face];res=root/face/'resources';night()
