"""Prepare a deterministic mono dialogue stem, approximate mouth controls and SRT.
python voice.py cues.json prefix. No cloud calls."""
import json,subprocess,wave,sys
from pathlib import Path
import numpy as np
R=48000
def stamp(s):
 n=round(s*1000)
 return f'{n//3600000:02}:{n//60000%60:02}:{n//1000%60:02},{n%1000:03}'
def main(src,out):
 m=json.loads(Path(src).read_text(encoding='utf-8-sig'));fps=m['fps'];frames=m['frames']
 buf=np.zeros(round(R*frames/fps));mouth={};subs=[];notes=[]
 if fps<=0 or frames<=0:raise ValueError('fps/frames')
 for c in sorted(m['clips'],key=lambda x:x['at']):
  p=Path(src).parent/c['file'];x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',str(p),'-ar',str(R),'-ac','1','-f','f32le','-']),dtype='<f4')
  start=c.get('in',0);stop=min(len(x)/R,c.get('out',len(x)/R));t=c['at']
  if start<0 or t<0 or stop<=start:raise ValueError(c)
  y=x[round(start*R):round(stop*R)].copy()
  for z in (y,y[::-1]): z[:min(400,len(y))]*=np.linspace(0,1,min(400,len(y)))
  y*=c.get('peak',.72)/max(.0001,float(np.max(abs(y))))
  a=round(t*R)
  if a+len(y)>len(buf):raise ValueError('Clip exceeds duration')
  buf[a:a+len(y)]+=y
  words=[]
  for w in c.get('words',[]):
   l=max(w['start'],start);r=min(w['end'],stop)
   if r<=l:continue
   if w['end']>stop:notes.append([p.name,'trim_end_s',round(w['end']-stop,5)])
   words.append([l-start,r-start,w['text']])
  if words:subs.append(f'{len(subs)+1}\n{stamp(t+words[0][0])} --> {stamp(t+words[-1][1])}\n'+' '.join(w[2] for w in words)+'\n')
  if not c.get('actor'):continue
  arr=mouth.setdefault(c['actor'],np.zeros((frames,2)))
  for f in range(frames):
   u=f/fps-t;i=round(u*R)
   if not 0<=i<len(y):continue
   vol=np.sqrt(np.mean(y[max(0,i-500):i+1800]**2))
   v=min(1,max(0,float(vol)-.009)*8)
   ch=''
   for l,r,w in words:
    if l<=u<r:
     w=w.lower().strip('.,!?')
     if w:ch=w[min(len(w)-1,int((u-l)*len(w)/(r-l)))]
   if ch and ch in 'bmp':v*=.16
   arr[f]=[v,v if ch and ch in 'ouôóú' else 0]
 # Explicit curves supplied by the voice adapter take precedence over inferred movement.
 # 1-based timeline frames, not offsets into a clip.
 for actor,overrides in m.get('controls',{}).items():
  arr=mouth.setdefault(actor,np.zeros((frames,2)))
  for item in overrides:
   a,b=item['first'],item['last']
   pair=[item['open'],item.get('round',0)]
   if not (1<=a<=b<=frames and all(0<=v<=1 for v in pair)):raise ValueError('invalid viseme range')
   arr[a-1:b]=pair
 if abs(buf).max()>.97:buf*=.97/abs(buf).max()
 with wave.open(out+'.wav','wb') as f:
  f.setparams((1,2,R,0,'NONE',''));f.writeframes((buf*32767).astype('<i2').tobytes())
 Path(out+'.json').write_text(json.dumps(dict(fps=fps,frames=frames,corrections=notes,mouth={k:v.round(4).tolist() for k,v in mouth.items()})),encoding='utf8')
 Path(out+'.srt').write_text('\n'.join(subs),encoding='utf8')
if __name__=='__main__':main(*sys.argv[1:])
