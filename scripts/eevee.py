"""blender -b FILE.blend --python-exit-code 1 -P eevee.py -- job.json"""
import bpy as b,os,sys,time,json,subprocess,hashlib
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
jpath=Path(sys.argv[sys.argv.index('--')+1]).resolve()
m=json.loads(jpath.read_text(encoding='utf-8-sig'));root=jpath.parent
out=root/m['out'];out.mkdir(exist_ok=True,parents=True)
sc=b.context.scene;r=sc.render
r.engine='BLENDER_EEVEE';r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB'
r.image_settings.compression=12;r.resolution_percentage=100
r.use_border=False;r.use_sequencer=False
profiles={'360':[360,4],'720':[720,4],'32':[1080,32],'64':[1080,64],**m.get('profiles',{})}
def filehash(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
signature=filehash(b.data.filepath)
fps=r.fps/r.fps_base
frames=m.get('frames',list(range(sc.frame_start,sc.frame_end+1)))
assert frames and all(sc.frame_start<=f<=sc.frame_end for f in frames)
for orient,profile in m['jobs']:
 h,n=profiles[str(profile)];w=round(h*16/9)
 if orient=='V':w,h=h,w
 elif orient!='H':raise ValueError(orient)
 r.resolution_x=w;r.resolution_y=h;sc.eevee.taa_render_samples=n
 cam=b.data.objects[m['cameras'][orient]];sc.camera=cam
 tag=f"{m['name']}-{orient}-{profile}"
 folder=out/tag;folder.mkdir(exist_ok=True)
 cfg=dict(project=signature,blender=b.app.version_string,width=w,height=h,samples=n,camera=cam.name,fps=fps,revision=m.get('revision',1))
 state=folder/'config.json'
 if state.exists() and cfg!=json.loads(state.read_text()):raise RuntimeError('Different input. Choose new output directory: '+tag)
 state.write_text(json.dumps(cfg))
 log=folder/'frames.jsonl'
 old={}
 if log.exists():
  lines=log.read_text().splitlines()
  for index,line in enumerate(lines):
   try: record=json.loads(line)
   except json.JSONDecodeError:
    if index!=len(lines)-1:raise
    log.with_suffix('.interrupted').write_text(line)
    log.write_text(''.join(x+'\n' for x in lines[:-1]))
    break
   old[record['frame']]=record
  if lines and not log.read_bytes().endswith(b'\n'):
   with log.open('a') as file:file.write('\n')
 t0=time.perf_counter();count=0
 for f in frames:
  png=folder/f'{f:05d}.png'
  if f in old and png.exists() and filehash(png)==old[f]['sha']:continue
  t=time.perf_counter();sc.frame_set(f)
  if sc.camera!=cam:raise RuntimeError('Timeline camera marker overrode selected camera')
  r.filepath=str(png);b.ops.render.render(write_still=True)
  sec=time.perf_counter()-t
  marks={}
  for obj in m.get('watch',[]):
   o=b.data.objects[obj];p=o.matrix_world.translation
   marks[obj]=[round(x,5) for x in (*world_to_camera_view(sc,cam,p),*p)]
  with log.open('a') as file:file.write(json.dumps(dict(frame=f,sec=round(sec,6),bytes=png.stat().st_size,sha=filehash(png),points=marks))+'\n')
  count+=1
  print(tag,f,round(sec,3),flush=True)
 render=time.perf_counter()-t0
 if 'frames' in m:continue
 args=['ffmpeg','-v','error','-y','-framerate',str(fps),'-start_number',str(sc.frame_start),'-i',str(folder/'%05d.png')]
 if m.get('audio'):args+=['-ss',str(m.get('audio_offset',0)),'-i',str(root/m['audio']),'-c:a','aac','-b:a','192k','-af','apad']
 args+=['-t',str(len(frames)/fps),'-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','16','-movflags','+faststart',str(out/(tag+'.mp4'))]
 subprocess.run(args,check=True)
 total=time.perf_counter()-t0
 with (out/'runs.jsonl').open('a') as file:file.write(json.dumps(dict(tag=tag,render=render,total=total,computed=count,**cfg))+'\n')

