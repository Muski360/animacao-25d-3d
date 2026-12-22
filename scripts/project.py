"""Manage a local shot manifest. Python 3.10+. All output paths relative to the project."""
import argparse,importlib.util,sys,shutil,subprocess,json,math,os
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
def load(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def write(p,x):Path(p).write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
def validate(cfg):
 fps=cfg['fps']
 if not isinstance(fps,(float,int)) or not math.isfinite(fps) or fps<=0:raise ValueError('fps')
 if not cfg.get('formats') or set(cfg['formats'])-{'V','H'}:raise ValueError('formats')
 if not cfg.get('shots'):raise ValueError('no shots')
 prior={};names=set();jobs=[];total=0
 for shot in cfg['shots']:
  name=shot['id'];start=shot['first'];end=shot['last']
  if not name or name in names:raise ValueError('duplicate shot')
  if type(start)!=int or type(end)!=int or start!=total+1 or end<start:raise ValueError('gap/overlap '+name)
  if set(cfg['formats'])-set(shot['cameras']):raise ValueError('missing camera in '+name)
  if any(not str(shot['cameras'][o]).strip() for o in cfg['formats']):raise ValueError('empty camera')
  for k,v in shot['in'].items():
   if k in prior and prior[k]!=v and not shot.get('changes',{}).get(k):raise ValueError('continuity '+name+' '+k)
  if not set(shot['out']).issubset(shot['in']):raise ValueError('missing initial state '+name)
  for ref in shot['assets']:
   if not cfg['assets'].get(ref):raise ValueError('unknown asset '+ref)
  for key in ('purpose','lighting','transition','audio'):
   if not shot.get(key):raise ValueError('missing '+key)
  if set(shot['in'])-set(shot['out']):raise ValueError('missing final state '+name)
  for beat in shot.get('beats',[]):
   sec=beat.get('at')
   if 'word' in beat:
    marker=cfg['words'][beat['word']]
    sec=marker['start']+beat.get('offset',0)
   f=round(sec*fps)+1
   if not start<=f<=end:raise ValueError('beat outside shot '+name)
   beat['frame']=f
  prior.update(shot['out']);names.add(name);total=end
  for o in cfg['formats']:jobs.append(dict(shot=name,first=start,last=end,orientation=o,camera=shot['cameras'][o],beats=shot.get('beats',[])))
 if total!=cfg['frames']:raise ValueError('frame count')
 return dict(frames=total,seconds=total/fps,jobs=jobs)
def doctor(blender):
 paths={n:shutil.which(n) for n in ['node','npm','ffmpeg','ffprobe']}
 paths['blender']=shutil.which(blender or os.getenv('BLENDER_BIN','blender'))
 if paths['node']:paths['node_version']=subprocess.check_output([paths['node'],'--version'],text=True).strip()
 return dict(python=sys.version.split()[0],paths=paths,modules={k:bool(importlib.util.find_spec(k)) for k in ['numpy','cv2','PIL']},available_GB=round(shutil.disk_usage('.').free/1e9,1))
def init(target,mode):
 if target.exists():raise FileExistsError(str(target))
 target.mkdir(parents=True)
 if mode in ['web','all']:
  shutil.copytree(BASE/'references/winklore/starter',target/'Web')
  shutil.copy2(BASE/'LICENSE-WinkLore.txt',target/'Web/LICENSE')
  for p in (BASE/'assets/web').iterdir():shutil.copy2(p,target/'Web/src'/p.name)
  shutil.copy2(BASE/'assets/cases/Oficina.wav',target/'Web/assets/Oficina.wav')
 if mode in ['blender','all']:shutil.copytree(BASE/'assets/cases',target/'cases')
 else:
  (target/'cases').mkdir()
  for f in ['clock.py','Oficina.json','Oficina-cues.json','Oficina-fx.wav','Oficina.wav','Oficina.srt','d1.mp3','d5.mp3']:
   shutil.copy2(BASE/'assets/cases'/f,target/'cases'/f)
 shutil.copy2(BASE/'assets/project.json',target/'project.json')
 (target/'results').mkdir()
def main():
 p=argparse.ArgumentParser(description=__doc__)
 c=p.add_subparsers(dest='cmd',required=True)
 c.add_parser('doctor').add_argument('--blender')
 i=c.add_parser('init');i.add_argument('folder',type=Path);i.add_argument('--mode',choices=['web','blender','all'],default='all')
 v=c.add_parser('check');v.add_argument('file',type=Path);v.add_argument('--out',type=Path)
 a=p.parse_args()
 if a.cmd=='doctor':print(json.dumps(doctor(a.blender),indent=2))
 elif a.cmd=='init':init(a.folder,a.mode);print('Created',a.folder)
 else:
  r=validate(load(a.file))
  if a.out:write(a.out,r)
  print(r['frames'],'frames,',r['seconds'],'s,',len(r['jobs']),'jobs')
if __name__=='__main__':main()
