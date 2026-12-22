from pathlib import Path
P=Path(__file__).parent
src=(P/'base.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('# Fubá')])
exec(src[src.index('def light'):src.index('for f in range(1,301)')])
exec((P/'common.py').read_text())
from mathutils import Matrix,Quaternion
from math import sqrt,acos
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.21,.60,.95,1)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.62
ginger='E96B16';lightfur='FFAA42';ivory='FFF1D7';earpink='F28D7B';dark='381C26';pupil='1D1425';mint='148778';lemon='F4BE40'
# Build rings perpendicular to a common axis. Each row is a cross-section, not a rigid primitive.
def skin(n,rings,col,parent=None,axis=2,weights=None,nv=32):
 pts=[];faces=[];colors=[]
 for i,(x,y,z,u,v) in enumerate(rings):
  for q in range(nv):
   a=2*pi*q/nv;dx=u*cos(a);dy=v*sin(a)
   pts.append((x+dx,y+dy,z) if axis==2 else (x+dx,y,z-dy))
   if i:
    k=i*nv+q;l=i*nv+(q+1)%nv
    faces.append((k-nv,l-nv,l,k));colors.append(col(i,a+pi/nv) if callable(col) else col)
 faces.extend([tuple(reversed(range(nv))),tuple(range(len(pts)-nv,len(pts)))]);colors.extend([colors[0],colors[-1]])
 mesh=b.data.meshes.new(n);mesh.from_pydata(pts,[],faces);mesh.update()
 palette=list(dict.fromkeys(colors))
 for c in palette:mesh.materials.append(mat(c))
 for poly,c in zip(mesh.polygons,colors):poly.material_index=palette.index(c);poly.use_smooth=True
 obj=put(n,mesh,(0,0,0),parent)
 if weights:
  for i,row in enumerate(weights):
   for bone,w in row.items():
    if w>0:
     vg=obj.vertex_groups.get(bone) or obj.vertex_groups.new(name=bone)
     vg.add(list(range(i*nv,(i+1)*nv)),w,'REPLACE')
  deform=obj.modifiers.new('Esqueleto','ARMATURE');deform.object=rig;deform.use_deform_preserve_volume=True
 sub=obj.modifiers.new('Suavizar','SUBSURF');sub.levels=2;sub.render_levels=2
 if weights:obj.modifiers.move(1,0)
 b.context.view_layer.objects.active=obj;b.ops.object.modifier_apply(modifier=sub.name)
 return obj
# Spine and leg chains in rest space. Two-bone solutions computed with analytic knee poles.
root=group('PUPITO • deslocamento',(0,0,0))
rig=put('Pupito • ossos',b.data.armatures.new('Esqueleto'),(0,0,0),root)
b.context.view_layer.objects.active=rig;rig.select_set(True)
b.ops.object.mode_set(mode='EDIT')
def bone(n,p,q,parent=None):
 ed=rig.data.edit_bones;bt=ed.new(n);bt.head=p;bt.tail=q
 if parent:bt.parent=ed[parent]
bone('Pelve',(0,.39,.56),(0,.08,.56))
bone('Peito',(0,.08,.56),(0,-.42,.59),'Pelve')
bone('Nuca',(0,-.42,.59),(0,-.61,1.04),'Peito')
bone('Cauda',(0,.68,.63),(0,.99,.81),'Pelve')
chains=[]
for i in range(4):
 side=1 if i%2 else -1;pair=1 if i>1 else -1;x=.202*side;y=.405*pair
 a=Vector((x,y,.556));k=Vector((x,y-.115*pair,.35));end=Vector((x,y,.139))
 up='Coxa'+str(i);lo='Canela'+str(i)
 bone(up,a,k,'Pelve' if i>1 else 'Peito');bone(lo,k,end,up)
 chains.append((up,lo,a,k,end,pair))
b.ops.object.mode_set(mode='OBJECT');rig.show_in_front=True;rig.data.display_type='OCTAHEDRAL'
rig.select_set(False)
spine=[(0,-.67,.61,.05,.08),(0,-.6,.60,.24,.243),(0,-.49,.61,.315,.336),(0,-.38,.62,.35,.369),(0,-.25,.584,.346,.341),(0,-.1,.559,.31,.295),(0,.235,.558,.31,.281),(0,.45,.56,.358,.337),(0,.606,.57,.318,.29),(0,.72,.574,.24,.226),(0,.79,.6,.05,.064)]
skin('Dorso contínuo',spine,lambda i,a:ivory if i<4 or sin(a)>.67 else ginger,root,1,[{'Pelve':smooth((y+.24)/.58),'Peito':1-smooth((y+.24)/.58)} for x,y,z,u,v in spine])
paws=[]
for i,(up,lo,a,k,end,pair) in enumerate(chains):
 rows=[];weights=[]
 for t,w in [(0,.064),(.13,.104),(.24,.092),(.40,.094),(.5,.111),(.64,.127),(.82,.151),(1,.142),(1.15,.055)]:
  pt=end.lerp(k,t*2) if t<.5 else k+(a-k)*((t-.5)*2)
  rows.append((*pt,w,w*1.12));u=smooth((t-.29)/.42);weights.append({up:u,lo:1-u})
 skin('Membro '+str(i),rows,lambda n,a:ivory if n<4 else ginger,root,2,weights)
 paw=group('Apoio '+str(i),tuple(end),root);paws.append(paw)
 egg('Pantufa',(0,-.041,-.037),(.23,.31,.204),ivory,paw)
 for j in [-1,0,1]:egg('Dedo',(j*.059,-.145,-.066),(.082,.13,.103),ivory,paw)
def attached(n,bn,p):
 ob=group(n,p,rig);ob.parent_type='BONE';ob.parent_bone=bn
 rest=rig.data.bones[bn];mt=rest.matrix_local.copy();mt.translation=rest.tail_local
 ob.matrix_basis=mt.inverted()@Matrix.Translation(p);return ob
tail=attached('Pompom','Cauda',(0,.68,.64))
egg('Cauda curta',(0,.122,.077),(.3,.39,.295),ginger,tail,rot=(.48,0,0))
egg('Ponta',(0,.235,.144),(.204,.18,.196),ivory,tail)
head=attached('Focinho • controle','Nuca',(0,-.605,1.011))
egg('Cabeça',(0,0,.03),(.972,.764,.832),ginger,head)
egg('Franja branca',(0,-.263,.096),(.181,.266,.668),ivory,head,rot=(-.17,0,0))
egg('Gola de pelo',(0,.076,-.29),(.708,.56,.37),ivory,head)
cyl('Coleira',(0,.046,-.323),.68,.112,mint,head,be=.028)
for j in [-1,1]:
 shape('Ponta do lenço',(j*.123,-.238,-.39),(.36,.103,.169),mint,head,(0,-.51*j,0),be=.048)
cyl('Medalha',(0,-.299,-.424),.151,.06,lemon,head,(pi/2,0,0),.012)
text('P',(0,-.335,-.421),.104,dark,head)
ears=[];eyes=[];brows=[]
for j in [-1,1]:
 ear=group('Orelha',(.273*j,.03,.235),head);ears.append(ear)
 for inside in [0,1]:
  k=.67 if inside else 1
  skin('Interior' if inside else 'Pavilhão',[(j*x,-.105*inside+y,z*k+.055*inside,u*k,v*k*(.67 if inside else 1)) for x,y,z,u,v in [(0,0,-.12,.143,.096),(0,0,.067,.226,.145),(.047,.018,.225,.183,.128),(.125,.04,.437,.108,.09),(.17,.06,.525,.058,.052),(.177,.06,.541,.022,.022)]],earpink if inside else ginger,ear)
 egg('Bochecha',(j*.216,-.198,-.094),(.49,.319,.365),ivory,head)
 egg('Ruivo',(j*.335,-.312,-.047),(.136,.032,.052),'FA9070',head,(0,0,j*.3))
 eye=group('Olhar',(j*.206,-.328,.084),head);eyes.append(eye)
 egg('Contorno',(0,0,0),(.173,.119,.208),dark,eye)
 egg('Íris',(0,-.03,-.016),(.146,.082,.161),'693218',eye)
 egg('Pupila',(0,-.054,.011),(.121,.065,.148),pupil,eye)
 egg('Brilho',(-.03,-.086,.055),(.05,.024,.054),'FFFDDC*',eye)
 egg('Brilho',( .026,-.086,-.016),(.022,.013,.023),'FFFDDC*',eye)
 brows.append(egg('Sobrancelha',(j*.214,-.298,.236),(.126,.041,.052),ivory,head))
# Rounded muzzle with native relative facial shape key for jaw
jaw=egg('Mandíbula',(0,-.324,-.16),(.309,.23,.164),ivory,head)
jaw.shape_key_add(name='Base');opened=jaw.shape_key_add(name='Abrir')
for v in opened.data:v.co.z-=.119*smooth((.12-v.co.y)/.18)
lip=group('Boca',(0,-.417,-.135),head)
egg('Lábios',(0,0,0),(.216,.08,.182),dark,lip)
egg('Língua',(0,-.037,-.048),(.14,.031,.076),'FF7992',lip)
for j in [-1,1]:
 egg('Bigode',(j*.075,-.384,-.076),(.207,.198,.129),ivory,head)
 for dx,dz in [(0,0),(.029,.019),(.023,-.022)]:egg('Sardas',(j*(.107+dx),-.477+dx*.43,-.066+dz),(.013,.01,.013),wood,head)
egg('Trufa',(0,-.477,-.012),(.178,.124,.112),dark,head)
egg('Reflexo',(-.022,-.534,.006),(.054,.012,.017),'A88B78',head)

# Campo das margaridas
shape('Grama',(0,0,-.163),(60,55,.319),'87BD57')
shape('Trilha',(0,-1,-.052),(2.45,13,.097),'EAC389',be=.044)
for j in range(96):
 egg('Pedrinha',(rng.uniform(-1.1,1.1),rng.uniform(-3,4),-.009),(rng.uniform(.025,.13),.061,.028),rng.choice(['CE995E','FAD79F']))
for a in [-1,1]:
 for q in range(4):
  x=a*(1.69+q*1.62)
  for k in range(3):
   y=k*3.1-1
   egg('Moita',(x,y,.115),(.81,1.23,.571),rng.choice(['67A842','378959','BCDB51']))
  x*=1.3
  egg('Serra',(x,8.4+rng.random()*3,.17),(7.4,5.8,3+rng.random()*2),'73BDA1')
 for q in range(21):
  x=a*rng.uniform(1.06,1.69);y=rng.uniform(-2.9,3.9);z=rng.uniform(.12,.54)
  cyl('Haste',(x,y,z/2),.018,z,green)
  for i in range(6):
   u=i*pi/3
   egg('Margarida',(x+.053*sin(u),y-.04,z+.053*cos(u)),(.062,.024,.087),cream if q%3 else 'FF8881',rot=(0,u,0))
  egg('Semente',(x,y-.071,z),(.071,.041,.071),lemon)
for j in range(-8,9):
 x=j*.556
 shape('Piquete',(x,3.66,.38),(.33,.115,.779),cream,be=.048)
for z in [.15,.53]:shape('Cerca',(0,3.75,z),(12,.116,.131),wood,be=.012)
for x,y in [(-2.42,2.62),(2.36,2.76),(4.1,1.2),(-4.7,1.6)]:
 cyl('Tronco',(x,y,1.24),.33,2.5,wood)
 for k in range(7):
  a=k*2.4;egg('Pomar',(x+.69*cos(a),y+.61*sin(a),2.17+.19*k),(1.86,1.55,1.72),['489459','74AE34','90CE45'][k%3])
 for k in range(6):
  a=k*2.4;egg('Tangerina',(x+.7*cos(a),y-.83,2.48+.53*sin(a)),(.16,)*3,'F9791E')
for j in range(10):
 x=rng.uniform(-10,10)
 for k in range(3):egg('Nuvem',(x+.75*k,11,4.64+j*.38),(.99+k*.62,.85,.97),cream)
ball=group('Bola',(0,0,0))
exec(src[src.index('b.ops.mesh.primitive_uv_sphere_add(segments=64'):src.index('# Praça dos Fornos')])
ball.scale=(.65,)*3
setup('Pupito',[head,lip,ball,b.data.objects["Trufa"],*paws])
pose=rig.pose.bones
def drive(n,f,mt):
 ob=pose[n];bone=ob.bone
 if ob.parent:
  local=(ob.parent.matrix@ob.parent.bone.matrix_local.inverted()@bone.matrix_local).inverted()@mt
 else:local=bone.matrix_local.inverted()@mt
 prev=ob.rotation_quaternion.copy()
 ob.matrix_basis=local
 if ob.rotation_quaternion.dot(prev)<0:ob.rotation_quaternion.negate()
 for path in ['location','rotation_quaternion','scale']:ob.keyframe_insert(data_path=path,frame=f)
 if n in ['Pelve','Peito'] or n.startswith('Coxa'):b.context.view_layer.update()
def rotate(n,pt,rot):
 m=rig.data.bones[n].matrix_local
 return Matrix.Translation(pt)@rot@Matrix.Translation(-m.translation)@m
def axis(x,y,z):
 return Matrix.Rotation(z,4,'Z')@Matrix.Rotation(y,4,'Y')@Matrix.Rotation(x,4,'X')
def path(t):return .98-.95*smooth((t-1.38)/2.92)
for f in range(1,241):
 t=(f-1)/30
 step=(t-1.18)/.66;phase=2*pi*step;weight=smooth((t-1.28)/.33)*(1-smooth((t-4.12)/.32))
 y=path(t);key(root,f,(0,y,0))
 dip=bump((t-5.27)/.568)
 swing=.024*sin(phase)*weight;hop=-.016*cos(phase*2)*weight
 turn=.28*bump((t-.36)/.51)-.18*bump((t-1.1)/.51)+.28*bump((t-6.54)/1.04)
 for n,w in [('Pelve',1),('Peito',-1)]:
  bt=rig.data.bones[n]
  drive(n,f,rotate(n,bt.head_local+Vector((swing*w,0,hop+.007*sin(5*t)-.033*dip)),axis(.07*dip,.022*sin(phase)*weight,w*swing)))
 for i,(up,lo,a,k,end,pair) in enumerate(chains):
  u=step-[0,.5,.63,.13][i];q=u%1;at=t-q*.66
  py=path(at-.19)*(1-smooth(q/.43))+path(at+.47)*smooth(q/.43)
  # Dar folga às patas mesmo nas passadas curtas de partida e parada.
  stride=abs(path(at-.19)-path(at+.47))
  clearance=max(weight,min(1,stride/.18))
  lift=.089*sin(pi*min(1,q/.43))**2*clearance
  eff=end+Vector((0,py-y,lift))
  key(paws[i],f,eff,rot=(.22*lift/.09,0,0))
  sh=a+Vector((-pair*swing,0,hop-.033*dip))
  v=eff-sh;L=v.length;pole=Vector((0,-pair,0))
  perp=(pole-pole.project(v)).normalized()
  l1=(a-k).length;l2=(k-end).length
  d=(l1*l1-l2*l2+L*L)/(2*L)
  bend=sh+v.normalized()*d+perp*sqrt(max(.0001,l1*l1-d*d))
  for n,st,en in [(up,sh,bend),(lo,bend,eff)]:
   rest=rig.data.bones[n]
   drive(n,f,rotate(n,st,(rest.tail_local-rest.head_local).rotation_difference(en-st).to_matrix().to_4x4()))
 target=Vector((-swing,-.42-.113*dip,.59+hop-.234*dip+.008*sin(5*t)))
 drive('Nuca',f,rotate('Nuca',target,axis(.048*sin(5*t)+.47*dip+.13*bump((t-3)/1.3),-.134*cos(3*t),turn)))
 bt=rig.data.bones['Cauda'];drive('Cauda',f,rotate('Cauda',bt.head_local+Vector((swing,0,hop)),axis(.08*cos(11*t),0,.54*sin(14*t))))
 vol,rnd=voice[f-1];opened.value=vol;opened.keyframe_insert(data_path='value',frame=f)
 key(lip,f,(0,-.417,-.135-.045*vol),scale=(.89-.21*rnd,1,.15+vol*.85))
 for i,j in enumerate([-1,1]):
  key(ears[i],f,rot=(.101*sin(phase+.3)*weight+.10*turn,-.16*j*bump((t-.85-.15*j)/.47)+.06*sin(6*t+j),-.11*j))
  blink=max(bump((t-k)/.103) for k in [1.13,3.7,5.39,6.38,7.8])
  key(eyes[i],f,scale=(1,1,1-.935*blink))
  key(brows[i],f,rot=(0,j*(.21+.22*cos(t*4))+turn,.2*j))
 bx=1.48-1.46*smooth((t-1.48)/2.62)
 by=-1.44-1.91*smooth((t-5.28)/1.7)
 key(ball,f,(bx,by,.197+arc(t,1.52,2.25,.25)+arc(t,2.25,2.9,.11)+arc(t,2.9,3.51,.044)+arc(t,5.35,6.07,.15)+arc(t,6.07,6.38,.065)),(bx*0-(by+1.44)/.195,bx/.195,.35))
 if t<2.55:camera(f,(1.73-.83*smooth(t/2.55),y-4.48+.35*smooth(t/2.55),1.31),(0,y-.35,.969),1.08)
 elif t<5.92:camera(f,(-3.79+.69*smooth((t-2.55)/3.37),-4.05,1.54),(.024,-.4,.71),1.08)
 else:camera(f,(.65-.61*smooth((t-5.92)/2),-4.15+.57*smooth((t-5.92)/2),1.1),(0,-.48,.953),1.13)
finish('Pupito')

