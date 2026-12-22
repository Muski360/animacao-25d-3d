import json
def setup(name,tracked):
 global cameras,voice
 s.frame_end=240;s.eevee.taa_render_samples=32
 cam.name='Vertical';cam.data.sensor_fit='VERTICAL';cam.data.sensor_height=36
 wide=put('Horizontal',cam.data.copy(),(0,0,0));wide.data.lens=66
 cameras=[cam,wide]
 voice=json.loads((D/(name+'.json')).read_text())['mouth'][name]
 s.sequence_editor_create().strips.new_sound(name,str(D/(name+'.wav')),1,1)
 job=dict(name=name,cameras={'V':cam.name,'H':wide.name},audio=name+'.wav',watch=[o.name for o in tracked],out='../results',jobs=[[o,n] for n in ([32,64] if name=='Oficina' else [360,720,32,64]) for o in 'VH'])
 (D/(name+'-job.json')).write_text(json.dumps(job))
 job.update(out='../proof',jobs=[[o,360] for o in 'VH'],frames=[1,35,68,92,120,145,156,164,187,213,240])
 (D/(name+'-preview.json')).write_text(json.dumps(job))
def camera(f,loc,aim,dist=.82):
 for i,o in enumerate(cameras):
  u=Vector(aim);p=u+(Vector(loc)-u)*(dist if i else 1)
  key(o,f,p,(u-p).to_track_quat('-Z','Y').to_euler())
def finish(name):
 s.frame_set(1);s.render.filepath='//frames/'+name+'_';b.ops.file.pack_all()
 b.ops.wm.save_as_mainfile(filepath=str(D/(name+'.blend')))
