"""Oficina do cuco · direction in metres, X right, Z up, viewer at -Y.
The same data drives EEVEE and Remotion. Regenerate with Python 3.10+."""
import json,math,random
from pathlib import Path
from math import sin,cos,pi,atan2,sqrt
P=Path(__file__).resolve().parent
rnd=random.Random(216)
def smooth(x):
 x=max(0,min(1,x));return x**3*(10-15*x+6*x*x)
def step(t,a,b):return smooth((t-a)/(b-a))
def pulse(t,a,d):return max(0,1-((t-a)/d)**2)**2
D='28162A';B='462238';M='704032';W='B76033';R='9F3333';C='FFF1D0';G='F2B449';T='0B625D';A='63BBA4';L='F8D986';N='163444';E='FC9933';gray='72627D'
O=[];J={}
zero=(0,0,0);one=(1,1,1)
def obj(n,pos,dim=one,color=D,kind='group',parent=None,rot=zero,be=0):
 ix=len(O)
 O.append(dict(n=n,p=pos,d=dim,c=color,k=kind,a=parent,r=rot,b=be))
 return ix
def box(pos,d,c,par=None,be=0,rot=zero,n='Moldura'):return obj(n,pos,d,c,'box',par,rot,be)
def egg(pos,d,c,par=None,rot=zero,n='Esmalte'):return obj(n,pos,d,c,'egg',par,rot)
def disk(pos,w,h,c,par=None,rot=(pi/2,0,0),n='Disco'):return obj(n,pos,(w,w,h),c,'cyl',par,rot)
def dots(par,radius,count,w,dep,l,c,y=0):
 for i in range(count):
  a=i*pi*2/count
  box((sin(a)*radius,y,cos(a)*radius),(w,dep,l),c,par,.0015,(0,a,0),'Dente')
def gear(x,y,z,r,teeth,par=None):
 g=obj('Engrenagem',(x,y,z),parent=par)
 disk(zero,r*1.92,.049,'AB5924',g);dots(g,r,teeth,r*3.7/teeth,.048,r*.24,G)
 disk((0,-.027,0),r*1.79,.014,G,g)
 disk((0,-.036,0),r*1.51,.012,'8B401E',g)
 disk((0,-.048,0),r*.52,.024,G,g)
 for i in range(6):
  a=i*pi/3;box((sin(a)*.49*r,-.042,cos(a)*.49*r),(.13*r,.012,.65*r),G,g,.002,(0,a,0))
 disk((0,-.068,0),r*.31,.019,'4E2F32',g)
 box((0,-.079,0),(r*.206,.004,r*.039),L,g,rot=(0,.5,0))
 return g
# Timber walls, mouldings and shelves
box((0,2.66,2),(14,.18,7),'347070')
for i in range(-12,13):
 x=i*.464
 box((x,-.2,-.086),(.457,9,.169),rnd.choice(['8B5036','834435','884E30','995536']),be=.007)
 box((x,2.48,.625),(.452,.191,1.25),M,be=.014)
for z,d,h,c in [(1.25,.26,.09,G),(1.18,.31,.1,W),(.056,.36,.111,B),(3.66,.42,.18,M),(3.53,.46,.029,G)]:box((0,2.44,z),(14,d,h),c)
for x in [-4.45,-2.66,-.48,1.58,3.64]:
 box((x,2.3,2),(.205,.38,4),W,be=.022)
 box((x,2.074,2),(.075,.09,4),M)
 for z in [1.21,3.44]:box((x,2.24,z),(.31,.528,.114),G,be=.016)
for x in [-3.51,.53]:
 box((x,2.26,2.36),(1.51,.19,2.08),M,None,.05)
 box((x,2.13,2.36),(1.34,.135,1.94),'FFDF92*',be=.014)
 for j in range(3):
  box((x+(j-1)*.34,2,2.36),(.046,.069,1.94),M)
  box((x,2,2.36+.49*(j-1)),(1.38,.07,.048),M)
 box((x,2,1.33),(1.68,.58,.123),W,be=.016)
for x in [-1.56,2.61]:
 for z in [1.33,2.05,2.8]:
  box((x,2,z),(1.83,.78,.097),M,be=.022)
  box((x,1.604,z),(1.85,.03,.044),G)
  if z==2.8:continue
  for k in range(8):
   u=x-.723+.206*k;h=rnd.uniform(.32,.592)
   co=rnd.choice([N,R,T,'618284',W])
   box((u,1.94,z+h*.5+.05),(.183,.397,h),co,be=.014,n='Livro')
   for dz in [.11,.142,h-.02]:box((u,1.735,z+dz),(.17,.01,.015),L)
for i,x in enumerate([-1.55,2.49]):
 g=gear(x,1.86,3.2,.28,17);gear(x+.409,1.86,3.074,.12,11)
for x in [-1.61,1.61]:
 disk((x,-.18,3.32),.024,1.14,D,rot=zero)
 disk((x,-.18,2.77),.136,.18,G,rot=zero)
 egg((x,-.18,2.633),(.344,.344,.366),'FFE198*')
 obj('Cúpula',(x,-.18,2.74),(.585,.585,.258),T,'cone')
 disk((x,-.18,2.617),.59,.043,G,rot=zero)
# table
for x in [-1.56,1.56]:
 for y in [.24,-.42]:
  box((x,y,.41),(.144,.163,.82),W,be=.02)
  box((x,y,.15),(.179,.202,.093),G,be=.012)
box((0,-.082,.722),(3.43,.76,.207),M,be=.025)
box((0,-.14,.817),(3.8,.94,.098),W,be=.02)
box((0,-.61,.81),(3.764,.008,.019),G)
for i in range(-2,3):
 x=i*.631;box((x,-.473,.698),(.598,.11,.151),W,be=.01)
 disk((x,-.545,.696),.066,.064,G)
for i in range(23):
 x=rnd.uniform(-1.62,1.62);box((x,rnd.uniform(-.58,.12),.867),(rnd.uniform(.07,.34),.004,.003),'DC8543')
# bracket clock, exposed brass train
clock=obj('Relógio',(0,-.22,1.383))
box((0,.14,0),(.895,.362,.953),M,clock,.058)
disk((0,.14,.34),.882,.346,M,clock)
for x in [-.415,.415]:
 disk((x,-.053,-.04),.092,.831,W,clock,zero)
 for z in [-.413,.344]:disk((x,-.051,z),.115,.072,G,clock,zero)
for z,w,c in [(-.47,1.023,B),(-.416,.97,G),(.029,.94,W)]:
 box((0,.057,z),(w,.517,.077),c,clock,.016)
for y,r,c in [(-.068,.827,G),(-.101,.758,B),(-.122,.715,C)]:
 disk((0,y,.343),r,.073,c,clock)
dial=obj('Mostrador',(0,-.164,.343),parent=clock)
dots(dial,.308,60,.008,.008,.026,M)
dots(dial,.276,12,.024,.012,.083,N,-.006)
hands=[]
for w,l,y,c in [(.031,.185,-.021,N),(.022,.279,-.039,R)]:
 h=obj('Ponteiro',(0,y,0),parent=dial);box((0,0,l*.36),(w,.012,l*1.23),c,h,.006);hands.append(h)
disk((0,-.061,0),.059,.03,G,dial)
box((0,-.05,-.207),(.694,.102,.358),N,clock,.03)
for i in [-1,1]:
 for j in [-1,1]:disk((i*.308,-.11,-.204+j*.138),.026,.014,G,clock)
g1=gear(-.114,-.142,-.207,.138,16,clock);g2=gear(.112,-.142,-.207,.083,10,clock)
def cookie(name,pos,par=None):
 cc=obj(name,pos,parent=par)
 disk(zero,.265,.05,'B75924',cc);disk((0,-.019,0),.254,.03,'FFAB40',cc)
 for i in range(10):
  q=i*2.4;r=.105*sqrt(i/10)
  egg((r*sin(q),-.04,r*cos(q)),(.029,.014,.027),'6D281B',cc)
 return cc
crumb=cookie('Migalha',(.02,-.229,-.185),clock);O[crumb]['d']=(.381,)*3
# graphic characters with separate brows, lids, hair locks, sleeves and eyes
actors=[]
for i,x in enumerate([-.89,.92]):
 j=1-2*i;robe=[T,R][i];hair=['64272C','4A2532'][i];skin=['FFF2DA','FAD9AC'][i]
 base=obj(['Lia','Mestre'][i],(x,.42,0))
 for side in [-1,1]:
  box((side*.093,0,.327),(.064,.076,.54),D,base,.019)
  egg((side*.113,-.061,.064),(.177,.294,.13),D,base)
 torso=obj('Casaco',(0,0,.944),parent=base)
 obj('Traço',zero,(.641,.402,.825),D,'cone',torso)
 obj('Tecido',(0,-.02,.008),(.612,.41,.782),robe,'cone',torso)
 for z,w,c in [(-.348,.622,G),(-.17,.526,B),(.315,.325,G)]:
  egg((0,-.022,z),(w,.416 if z<-.3 else .36,.087),c,torso)
 for k in range(4):disk((0,-.214+k*.012,-.082+k*.097),.042,.02,G,torso)
 for side in [-1,1]:box((.074*side,-.173,.265),(.21,.067,.084),C,torso,.021,(0,-.83*side,0))
 skull=obj('Cabeça',(0,-.045,.716),parent=torso)
 egg((0,0,.021),(.794,.327,.784),D,skull)
 egg((0,-.052,.014),(.75,.307,.735),skin,skull)
 for side in [-1,1]:
  egg((side*.352,-.05,-.038),(.113,.104,.154),skin,skull)
  egg((side*.222,-.189,-.087),(.103,.012,.041),'F6A278',skull)
  egg((side*.302,-.106,.173),(.128,.123,.236),hair,skull,(0,.22*side,0))
 for k in range(5):
  a=(k-2)*.12
  egg((a,-.138,.325-.95*a*a),(.234,.125,.161),hair,skull,(0,.5*a-.17,0))
 if not i:
  egg((-.286,.018,.34),(.308,.239,.308),hair,skull)
  egg((-.231,-.093,.295),(.176,.077,.082),G,skull,(0,-.65,0))
  for side in [-1,1]:egg((side*.31,-.119,-.157),(.06,.038,.095),G,skull)
 else:
  disk((0,0,.379),.58,.144,N,skull,zero)
  disk((0,0,.347),.592,.035,G,skull,zero)
  for side in [-1,1]:egg((.101*side,-.226,-.103),(.234,.065,.077),hair,skull,(0,-.23*side,0))
 eyes=[];brows=[]
 for side in [-1,1]:
  eye=obj('Olho',(.121*side,-.206,.018),parent=skull);eyes.append(eye)
  egg(zero,(.054,.031,.09),D,eye)
  egg((-.009,-.015,.021),(.016,.012,.017),'FFFCDE*',eye)
  brows.append(box((side*.126,-.205,.122),(.159,.044,.037),D,skull,.015))
 mouth=egg((0,-.214,-.126-.05*i),(.093,.031,.046),D,skull,n='Fala')
 arms=[]
 for side in [-1,1]:
  sleeve=egg(zero,(.114,.107,.326),robe,None)
  end=egg(zero,(.066,.058,.294),D)
  hand=egg(zero,(.117,.104,.122),D,n='Mão')
  arms.append((sleeve,end,hand))
 actors.append((base,torso,skull,eyes,brows,mouth,arms))
bisc=cookie('Biscoito',(1.1,0,1.19))
for k in range(4):
 disk((-1.47+.02*k,-.19,.9+.051*k),.315,.043,[G,N][k%2],rot=zero)
for x in [1.35,1.52]:
 disk((x,-.211,1.003),.121,.27,T,rot=zero)
 disk((x,-.211,1.166),.081,.072,G,rot=zero)
spots=[[-1.61,-.18,2.47,1.45,'FFAE4A'],[1.61,-.18,2.47,1.55,'FFAD50'],[.08,-2.8,3.15,4.25,'FFF1CF'],[.51,1.75,2.63,3.9,'FFE699']]

def link(ix,a,b):
 x,y,z=[q-p for p,q in zip(a,b)]
 J[ix]={'p':[(p+q)*.5 for p,q in zip(a,b)],'r':[-atan2(y,sqrt(z*z+x*x)),atan2(x,z),0],'d':[*O[ix]['d'][:2],sqrt(x*x+y*y+z*z)+.047]}
def put(ix,p=None,r=None,d=None):J[ix]={k:v for k,v in dict(p=p,r=r,d=d).items() if v is not None}
def lerp(a,b,t):return [v+t*(w-v) for v,w in zip(a,b)]
def sample(t,path):
 for (a,x),(b,y) in zip(path,path[1:]):
  if t<=b:return lerp(x,y,step(t,a,b))
 return path[-1][1]
def run(name,voice):
 frames=[]
 for f in range(240):
  J.clear()
  t=f/30
  # wrist points at clock; master retracts cookie after being noticed
  point=step(t,1.44,2.95)-step(t,5.5,6.58)
  recoil=pulse(t,4.38,.45);guilt=step(t,5.51,6.93)
  chomp=pulse(t,.86,.56)
  vb=voice[f]
  spin=.6*(min(t,2.15)+max(0,t-5.41))+.16*pulse(t,4.24,.13)+.09*recoil*sin(39*t)
  put(g1,r=[0,spin,0]);put(g2,r=[0,-spin*1.6+.13,0])
  put(hands[0],r=[0,-.87+.025*t,0]);put(hands[1],r=[0,1.16+.11*sum(step(t,n+.10,n+.21) for n in [0,1,2,3,4,5.5,6.5,7.5]),0])
  u=step(t,4.62,5.46)
  put(crumb,p=[.018+.018*recoil*sin(39*t)-.145*u,-.229-.086*u,-.185+.027*sin(17*t)*recoil-.245*u],r=[0,spin,0])
  for i,(base,torso,skull,eyes,brows,mouth,arms) in enumerate(actors):
   j=1-2*i;x=O[base]['p'][0]
   glance=step(t,1.14,1.57)-step(t,5.41,6.07)
   lean=(.094*point-.09*pulse(t,1.23,.36)) if not i else (.083*chomp-.094*guilt)
   h=.944+.013*sin(t*4+i)+(.027*vb[0] if not i else -.055*chomp)
   put(torso,p=[0,0,h],r=[0,lean,.10*j*glance])
   nod=.08*sin(6*t+i)+.16*glance+.09*vb[0]*(1-i)
   put(skull,r=[nod,(-.197*pulse(t,.94,.61)+.165*step(t,5.47,6.1)) if not i else -.22*guilt+.067*sin(5*t),-.045*j*glance])
   for k,z in enumerate([-1,1]):
    blink=max(pulse(t,v,.116) for v in [.27+i*.71,1.39+i*.44,5.72+i*.38,7.39+i*.13])
    put(eyes[k],p=[.12*z+j*(.037+.023*glance),-.211,.006-.046*glance+.033*guilt*i],d=[1,1,max(.08,(1-blink)*(1+.36*i*guilt))])
    put(brows[k],p=[.126*z,-.204,.114+.045*guilt*i+.037*(1-i)*pulse(t,.71,.57)*z],r=[0,z*(.22-.48*i*guilt)-.11*sin(t*5+i),0])
   put(mouth,d=[.092-.04*vb[1]*(1-i),.032,(.023+.09*vb[0]) if not i else (.018+.058*chomp+.059*guilt)])
   for k,side in enumerate([-1,1]):
    start=[x+.155*side+.014*lean,.398,h+.205]
    elbow=[x+.31*side,.202,h+.026+.042*sin(t*4+side)]
    wrist=[x+.271*side,.037,1.006+.044*sin(4*t+k)]
    if not i and k==1:
     elbow=lerp(elbow,[-.62,-.15,1.131],point)
     wrist=lerp(wrist,[-.387,-.487,1.18],point)
    if i and k==1:
     elbow=lerp([1.145,.162,1.098],[1.19,.58,1.044],guilt)
     wrist=sample(t,[(0,[1.109,.018,1.283]),(.82,[.95,.077,1.373]),(1.52,[1.19,.023,1.202]),(5.59,[1.19,.042,1.192]),(6.57,[1.295,.225,1.082]),(7.18,[.881,.734,1.046])])
     put(bisc,p=[wrist[0]-.045,wrist[1]-.039,wrist[2]+.106],r=[0,t*.24,guilt*.28])
    link(arms[k][0],start,elbow);link(arms[k][1],elbow,wrist);put(arms[k][2],p=wrist)
  cam={}
  for o in 'VH':
   # distance controls field height, then a real move into the mechanism
   m=1 if o=='V' else .637
   path=[(0,[-.16,1.424,6.47*m,.21]),(1.69,[-.424,1.47,5.15*m,-.13]),(2.68,[-.274,1.274,3.93*m,-.213]),(3.92,[.018,1.212,1.379*m,-.128]),(5.24,[-.009,1.167,1.112*m,.041]),(6.61,[.16,1.391,6.4*m,.229]),(8,[.13,1.445,6.13*m,.017])]
   tx,tz,dist,dx=sample(t,path)
   cam[o]=[[tx+dx,-.448-dist,tz+.091*dist],[tx,-.448,tz]]
  frames.append(dict(k=J.copy(),cam=cam))
 result=dict(objects=O,frames=frames,lights=spots,fps=30,watch=[actors[0][2],actors[1][2],crumb,g1,bisc])
 fpath=P/(name+'.json')
 fpath.write_text(json.dumps(result,separators=(',',':')))
 print(len(O),len(frames),fpath.stat().st_size)
if __name__=='__main__':
 v=json.loads((P/'Oficina.json').read_text())['mouth']['Oficina']
 run('clockscene',v)



