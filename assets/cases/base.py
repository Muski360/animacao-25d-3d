import bpy as b,math,random,os,sys,time
from math import sin,cos,pi,radians as rad
from mathutils import Vector
from pathlib import Path
D=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
r=s.render

r.engine='BLENDER_EEVEE'
r.resolution_x=1080;r.resolution_y=1920;r.resolution_percentage=100;r.fps=30
r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.compression=12
s.frame_end=300;s.eevee.taa_render_samples=16
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.world=b.data.worlds.new("Céu de verão");s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.42,.72,1.0,1)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.66
rng=random.Random(439)
M={};meshes={}
def mat(code):
 if code in M:return M[code]
 m=b.data.materials.new(code);M[code]=m;m.use_nodes=True
 rgb=tuple((int(code[i:i+2],16)/255)**2.22 for i in [0,2,4])+(1,)
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=rgb
 p.inputs['Roughness'].default_value=.29 if code.endswith('+') else .59
 if code.endswith('*'):p.inputs['Emission Color'].default_value=rgb;p.inputs['Emission Strength'].default_value=2.3
 if code.endswith('+'):p.inputs['Metallic'].default_value=.32
 m.diffuse_color=rgb
 return m
def put(name,geo,pos,par=None,rot=(0,0,0)):
 o=b.data.objects.new(name,geo);b.context.collection.objects.link(o);o.parent=par;o.location=pos;o.rotation_euler=rot
 return o
def group(n,p,par=None):return put(n,None,p,par)
def shape(n,p,dim,c,par=None,rot=(0,0,0),be=0,kind='box'):
 key=(kind,tuple(round(x,4) for x in dim),c,be)
 if key not in meshes:
  if kind=='box':b.ops.mesh.primitive_cube_add(size=1)
  elif kind=='egg':b.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=.5)
  elif kind=='ring':b.ops.mesh.primitive_torus_add(major_radius=.407,minor_radius=.093,major_segments=36,minor_segments=10)
  else:b.ops.mesh.primitive_cylinder_add(vertices=40,radius=.5,depth=1)
  ob=b.context.object;ob.dimensions=dim;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
  if be:
   v=ob.modifiers.new('Borda','BEVEL');v.width=be;v.segments=5;v.harden_normals=True
   b.ops.object.modifier_apply(modifier=v.name)
  for poly in ob.data.polygons:poly.use_smooth=kind in ('egg','ring') or (kind=='cyl' and abs(poly.normal.z)<.9)
  ob.data.materials.append(mat(c));meshes[key]=ob.data;b.data.objects.remove(ob,do_unlink=True)
 return put(n,meshes[key],p,par,rot)
def egg(n,p,d,c,par=None,rot=(0,0,0)):return shape(n,p,d,c,par,rot,kind='egg')
def cyl(n,p,w,h,c,par=None,rot=(0,0,0),be=0):return shape(n,p,(w,w,h),c,par,rot,be,'cyl')
def ring(n,p,w,c,par=None,rot=(pi/2,0,0)):return shape(n,p,(w,w,w*.19),c,par,rot,kind='ring')
font=b.data.fonts.load('C:/Windows/Fonts/ariblk.ttf') if Path('C:/Windows/Fonts/ariblk.ttf').is_file() else b.data.fonts[0] if len(b.data.fonts) else None
def text(label,p,size,c,par=None):
 f=b.data.curves.new(label,'FONT');f.body=label;f.font=font or f.font;f.size=size;f.align_x='CENTER';f.align_y='CENTER';f.extrude=.008;f.bevel_depth=.002;f.materials.append(mat(c))
 return put(label,f,p,par,(pi/2,0,0))
def key(o,frame,loc=None,rot=None,scale=None):
 for k,v in [('location',loc),('rotation_euler',rot),('scale',scale)]:
  if v!=None:setattr(o,k,v);o.keyframe_insert(data_path=k,frame=frame)
cream='FFF1CB';ink='152C45+';teal='0FA699+';gold='FFB52A+';red='FA4726+';glow='92FFFC*';black='0A1729+';wood='975338';white='FFF7DE';green='32866A'
# Fubá, carteiro a corda
root=group('FUBÁ • trajetória',(0,0,0));body=group('Tronco',(0,0,.86),root)
shape('Casaco',(0,0,0),(.71,.49,.65),teal,body,be=.16)
shape('Mochila',(0,.29,.03),(.62,.32,.56),wood,body,be=.085)
shape('Painel',(0,-.246,0),(.44,.045,.27),cream,body,be=.022)
text('07',(0,-.278,.01),.232,ink,body)
cyl('Gola',(0,0,.333),.54,.112,red,body,be=.032)
head=group('Cabeça',(0,0,.393),body)
shape('Capacete',(0,0,.369),(1.18,.79,.85),gold,head,be=.24)
shape('Armação',(0,-.327,.368),(1.08,.248,.689),cream,head,be=.116)
shape('Visor',(0,-.404,.37),(.976,.18,.557),black,head,be=.087)
eyes=[]
for j in [-1,1]:
 cyl('Fone',(j*.58,0,.362),.368,.126,ink,head,(0,pi/2,0),.04)
 cyl('Fone • tampa',(j*.653,0,.362),.267,.058,teal,head,(0,pi/2,0),.025)
 eyes.append(egg('Olho',(j*.204,-.499,.418),(.103,.04,.175),glow,head))
 egg('Sarda',(j*.332,-.493,.289),(.11,.028,.043),'FF7859*',head)
for i in range(25):
 x=(i-12)*.006;egg('Sorriso',(x,-.499,.233+7*x*x),(.032,.023,.032),glow,head)
antenna=group('Antena',(0,.03,.772),head)
cyl('Haste',(0,0,.138),.043,.31,ink,antenna)
egg('Sinal',(0,0,.32),(.185,)*3,red,antenna)
arms=[];feet=[];legs=[]
for j in [-1,1]:
 arm=group('Ombro',(j*.375,0,.203),body);arms.append(arm)
 egg('Articulação',(0,0,0),(.195,)*3,ink,arm)
 cyl('Manga',(0,0,-.183),.162,.265,gold,arm,be=.04)
 cyl('Punho',(0,0,-.333),.19,.068,cream,arm,be=.014)
 egg('Luva',(0,0,-.449),(.24,.244,.25),red,arm)
 egg('Polegar',(-j*.088,-.087,-.416),(.12,.12,.144),red,arm)
 foot=group('Pé',(j*.195,0,0),root);feet.append(foot)
 shape('Bota',(0,-.057,.141),(.335,.507,.238),red,foot,be=.102)
 shape('Sola',(0,-.058,.058),(.34,.516,.095),ink,foot,be=.042)
 legs.append(cyl('Perna',(0,0,0),.152,1,ink,root))
 cyl('Meia',(0,0,.248),.184,.087,cream,foot,be=.013)
ball=group('Bola listrada',(0,0,0))
b.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=64,radius=.3)
bo=b.context.object;bo.parent=ball
for color in (red,cream,teal):bo.data.materials.append(mat(color))
for poly in bo.data.polygons:
 poly.use_smooth=True
 a=abs(poly.center.z)
 poly.material_index=2 if a<.017 else 1 if .056<a<.107 else 0
# Praça dos Fornos
shape('Base',(0,1,-.18),(30,28,.3),'AC6752')
for row in range(-6,8):
 for col in range(-6,7):
  shape('Ladrilho',(col*1.01+.5*(row%2),row*.66,-.066),(1.002,.654,.132),rng.choice(['E4B189','DDA781','F0C59B','EFBB8B']),be=.012)
for i in range(-13,14):
 shape('Guia',(i*.6,1.95,.085),(.595,.28,.19),cream,be=.02)
shape('Calçada',(0,3.4,.047),(18,2.72,.25),'E0A779')
for j in range(-2,3):
 x=j*4.28
 shape('Sobrado',(x,5.22,2.74),(4.25,3.5,5.6),['FAB76A','70BFA8','FFD67B','EC8668','83B6CA'][j+2],be=.05)
 for z in [.345,3.07,5.48]:shape('Friso',(x,3.41,z),(4.28,.24,.178),cream,be=.024)
 for dx in [-1,1]:
  for z in [1.34,4.26]:
   v=x+dx*.93
   shape('Moldura',(v,3.39,z),(1.53,.15,1.85),cream,be=.034)
   shape('Vidro',(v,3.296,z),(1.34,.07,1.68),'204D60+',be=.023)
   for a in [-1,0,1]:shape('Caixilho',(v+.62*a,3.22,z),(.056,.085,1.67),green)
   for h in [-.71,.41]:shape('Travessa',(v,3.22,z+h),(1.32,.065,.064),green)
   shape('Peitoril',(v,3.21,z-.9),(1.65,.46,.116),cream,be=.025)
   if z>3:
    for f in [-1,1]:shape('Veneziana',(v+f*.882,3.225,z),(.28,.143,1.72),green,be=.022)
   if z<2 and not j:
    for a in [-1,0,1]:egg('Pão',(v+.37*a,3.06,.647),(.362,.29,.26),gold)
 for a in range(-6,7):
  co=(red if j%2==0 else teal) if a%2 else cream
  shape('Toldo',(x+a*.306,2.985,2.526),(.307,.983,.095),co,rot=(.31,0,0),be=.018)
  shape('Babado',(x+a*.306,2.524,2.29),(.307,.122,.264),co,be=.051)
 shape('Placa',(x,3.163,2.929),(3.24,.195,.533),ink,be=.062)
 text(['FLOR','LIVROS','PÃO & SOL','CAFÉ','FEIRA'][j+2],(x,3.05,2.942),.423,cream)
 for a in range(-7,8):cyl('Telha',(x+a*.285,3.79,5.67),.302,1.39,'B84C2E',rot=(pi/2+.24,0,0))
for x in [-4.5,-2.13,2.06,4.7]:
 cyl('Vaso',(x,2.302,.408),.665,.496,'C35A38',be=.051)
 cyl('Borda',(x,2.302,.629),.731,.125,'EC9762',be=.026)
 cyl('Tronco',(x,2.302,1.355),.15,1.64,wood)
 for i in range(14):
  a=i*2.4
  egg('Folhas',(x+.48*sin(a),2.3+.418*cos(a),2.08+.58*sin(i*4)),(.977,.999,1.115),rng.choice(['479848','66B341','A0CB47','137047']))
  egg('Tangerina',(x+.563*sin(a),1.79+.296*cos(a),2.04+.69*sin(i*4)),(.185,)*3,'FF8016')
for x in [-1.47,1.427]:
 cyl('Jardineira',(x,2.67,.35),.42,.41,teal,be=.033)
 for a in range(9):
  egg('Folha',(x+.173*cos(a*2.4),2.67+.17*sin(a*2.4),.64),(.17,.19,.49),green,rot=(0,.68*cos(a*2.4),0))
  egg('Flor',(x+.2*cos(a*2.4),2.67+.19*sin(a*2.4),.88+.088*sin(a)),(.129,)*3,'FF5873' if a%2 else gold)
for n in range(-6,6):
 x=(n+.5)*.5
 cyl('Cordão',(x,1.42,3.48+.068*(x*x+.0625)),.016,math.hypot(.5,.068*x)+.015,ink,rot=(0,pi/2-math.atan(.136*x),0))
for i in range(13):
 x=(i-6)*.5
 v=b.data.meshes.new('Bandeirola');v.from_pydata([(-.209,0,.04),(.209,0,.04),(0,0,-.366)],[],[(0,1,2)]);v.materials.append(mat([red,cream,teal,gold][i%4]))
 put('Festa',v,(x,1.42,3.44+.068*x*x))
def light(name,kind,pos,power,color):
 d=b.data.lights.new(name,kind);d.energy=power;d.color=color;o=put(name,d,pos);o.rotation_euler=(Vector((0,0,1))-o.location).to_track_quat('-Z','Y').to_euler();return d
light('Verão','SUN',(-5,-4,9),3.1,(1,.78,.58)).angle=.13
light('Janela','AREA',(3,-4,5),425,(.83,.93,1)).size=5
light('Recorte','AREA',(-1,2,4),560,(1,.79,.45)).size=3
cam=put('Câmera',b.data.cameras.new('Lente'),(0,-5,1.3));s.camera=cam;cam.data.lens=47
def smooth(x):x=max(0,min(x,1));return x*x*(3-2*x)
def bump(x):return max(0,1-x*x)**2
def arc(t,a,z,h):
 v=(t-a)/(z-a);return max(0,4*v*(1-v)*h)
for f in range(1,301):
 t=(f-1)/30
 walk=min(1,t/3)
 phi=walk*6*pi
 swing=sin(phi)
 kick=bump((t-5.17)/.285)
 duck=bump((t-4.81)/.32)
 nod=bump((t-3.54)/.48)+.52*bump((t-7.25)/.72)
 wave=smooth((t-7.3)/.58)*(1-smooth((t-9.42)/.54))
 turn=.10*(1-smooth((t-2.42)/.58))-.13*wave
 py=1.47-1.47*walk
 key(root,f,(0,py,0),(0,0,turn))
 bz=.867+.04*abs(swing)+.009*sin(4*t)-.081*duck
 key(body,f,(0,0,bz),(.11*duck-.169*kick,.042*swing-.12*wave,.058*swing))
 key(head,f,rot=(.25*nod+.16*smooth((t-3.4)/.4)-.16*smooth((t-5)/.49)-.13*bump((t-5.74)/.45),.13*nod-.12*wave,.41*smooth((t-2.82)/.6)-.43*smooth((t-3.6)/.87)-.48*smooth((t-5.14)/.95)+.51*smooth((t-6.68)/.84)))
 key(antenna,f,rot=(.16*sin(2*phi)+.32*kick,.14*sin(5*t)+.31*wave*sin(10*t),0))
 for eye in eyes:key(eye,f,scale=(1,1,1-.932*max(bump((t-q)/.099) for q in [1,3.1,4.72,6.68,8.7,9.82])))
 for i,j in enumerate([-1,1]):
  key(arms[i],f,rot=(j*.54*swing+.19*kick,-j*(.22+.53*kick+(.39*duck)+(wave*(2.13+.4*sin(t*11)) if j==1 else 0)),0))
  z=max(0,swing*j)*.102
  step=(t*2)%2
  q=(step+i)%2
  y=.245*(q-.5 if q<=1 else .5-smooth(q-1))*min(1,t*6,max(0,(3-t)*6))
  if j==1:z+=kick*.216+duck*.086;y+=.18*duck-.398*kick
  key(feet[i],f,(j*.195,y,z))
  pt=Vector((j*.195,y,z+.218));v=Vector((j*.195,0,bz-.197))-pt
  key(legs[i],f,pt+v/2,v.to_track_quat('Z','Y').to_euler(),(1,1,v.length))
 v=smooth((t-3.01)/1.69)
 x=2.8-2.56*v-1.56*max(0,t-5.16);y=-.973-1.1*max(0,t-5.16)
 z=.306+arc(t,3.01,3.85,.78)+arc(t,3.85,4.49,.28)+arc(t,4.49,4.71,.048)+arc(t,5.16,6.08,1.275)+arc(t,6.08,6.69,.46)
 key(ball,f,(x,y,z),(0,x/.3,.39))
 if t<3:cx,cy,cz=1.38-1.59*walk,py-5.46+.71*walk,1.19+.35*walk;aim=(0,py,1.18)
 elif t<5.3:cx,cy,cz=-1.18+.33*(t-3),-5.46,1.06;aim=(.449-.23*v,0,1.119)
 elif t<7.3:cx,cy,cz=1.4-.73*(t-5.3),-6.29,1.95;aim=(-.43,0,1.17)
 else:cx,cy,cz=.29-.22*(t-7.3),-4.22+.16*(t-7.3),1.65;aim=(0,0,1.21)
 loc=Vector((cx,cy,cz));key(cam,f,loc,(Vector(aim)-loc).to_track_quat('-Z','Y').to_euler())
s.frame_set(1);s.render.filepath='//frames/f_';b.ops.file.pack_all()
b.ops.wm.save_as_mainfile(filepath=str(D/'Fuba.blend'))

