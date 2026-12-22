from pathlib import Path
import json
P=Path(__file__).parent
src=(P/'base.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('# Fubá')])
exec(src[src.index("cam=put("):src.index('for f in range(1,301)')])
exec((P/'common.py').read_text())
scene=json.loads((P/'clockscene.json').read_text())
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.52,.52,.72,1)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.53
obs=[]
for node in scene['objects']:
 n,p,d,c,k,a,rot,be=[node[z] for z in ('n','p','d','c','k','a','r','b')]
 parent=None if a==None else obs[a]
 if k=='group':
  o=group(n,p,parent);o.rotation_euler=rot;o.scale=d
 else:
  tag=('base',k,c,round(be/min(d),4))
  if tag not in meshes:
   if k=='cone':
    b.ops.mesh.primitive_cone_add(vertices=40,radius1=.5,radius2=.267,depth=1)
    tmp=b.context.object;tmp.data.materials.append(mat(c))
    for face in tmp.data.polygons:face.use_smooth=len(face.vertices)<=4
    meshes[tag]=tmp.data;b.data.objects.remove(tmp,do_unlink=True)
   else:
    tmp=shape(n,p,(1,1,1),c,be=be/min(d),kind=k)
    meshes[tag]=tmp.data;b.data.objects.remove(tmp,do_unlink=True)
  o=put(n,meshes[tag],p,parent,rot);o.scale=d
 obs.append(o)
for x,y,z,w,c in scene['lights']:
 light=b.data.lights.new('Óleo','POINT');light.color=mat(c).diffuse_color[:3];light.energy=58*w;light.shadow_soft_size=.16 if w<2 else .75;put('Lamparina',light,(x,y,z))
setup('Oficina',[obs[i] for i in scene['watch']])
for o in cameras:o.data.lens=45
for f,line in enumerate(scene['frames'],1):
 for ix,T in line['k'].items():key(obs[int(ix)],f,T.get('p'),T.get('r'),T.get('d'))
 for o,c in zip(cameras,'VH'):
  p,to=line['cam'][c];key(o,f,p,(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler())
finish('Oficina')
