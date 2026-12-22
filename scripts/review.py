"""Local QA. Use the same master mix that is supplied to the encoder.
python review.py movie.mp4 --reference mix.wav --frames 240 --fps 30 --size 1080x1920
Checks transport sync, not articulation. Human inspection is still needed.
"""
import argparse,json,subprocess,math
from pathlib import Path
from fractions import Fraction
import numpy as np
import cv2
def audio(p,at,seconds):
 a=subprocess.check_output(['ffmpeg','-v','error','-ss',str(at),'-t',str(seconds),'-i',str(p),'-map','0:a:0','-ac','1','-ar','12000','-f','f32le','-'])
 return np.frombuffer(a,dtype='<f4').astype(float)
def delay(a,b):
 n=min(len(a),len(b))
 if n<256 or min(a.std(),b.std())<1e-5:return None
 a=a[:n]-a[:n].mean();b=b[:n]-b[:n].mean()
 size=1<<int(math.ceil(math.log2(2*n)))
 z=np.fft.irfft(np.fft.rfft(b,size)*np.fft.rfft(a,size).conj(),size)
 k=int(z.argmax());offset=k-size if k>size//2 else k
 return {'lag_ms':round(1000*offset/12000,2),'correlation':round(float(z[k]/(np.linalg.norm(a)*np.linalg.norm(b))),4)}
def review(p,frames=None,fps=None,size=None,reference=None,mask=0,save_sheet=True):
 data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))
 streams=data['streams'];video=next(x for x in streams if x['codec_type']=='video')
 a=next((x for x in streams if x['codec_type']=='audio'),None)
 w,h=video['width'],video['height'];rate=float(Fraction(video['avg_frame_rate']));duration=float(video['duration'])
 errors=[];warnings=[]
 if size and size!=f'{w}x{h}':errors.append('resolution')
 if fps and abs(fps-rate)>.01:errors.append('fps')
 if frames and abs(duration*rate-frames)>.51:errors.append('duration')
 if a and abs(float(a.get('duration',duration))-duration)>1/rate+.001:errors.append('A/V duration')
 sync=[]
 if reference:
  if not a:errors.append('missing audio')
  else:
   for t in sorted(set([0,max(0,duration/2-2),max(0,duration-4)])):
    drift=delay(audio(reference,t,4),audio(p,t,4))
    if not drift or drift['correlation']<.4:warnings.append('unconfirmed alignment at %.2f'%t)
    elif abs(drift['lag_ms'])*rate>1001:errors.append('audio drift at %.2f'%t)
    sync.append(drift)
 cap=cv2.VideoCapture(str(p))
 ratio=240/max(h,w);small=tuple(round(v*ratio) for v in (w,h))
 prev=None;diffs=[];black=[];n=0;longest=0;still=0;cuts=[]
 goal=min(16,round(duration*rate));pick=set(np.linspace(0,round(duration*rate)-1,goal,dtype=int))
 sheet=[]
 while True:
  ok,fr=cap.read()
  if not ok:break
  view=cv2.resize(fr,small,interpolation=cv2.INTER_AREA)
  gray=cv2.cvtColor(view,cv2.COLOR_BGR2GRAY)
  if mask:gray=gray[:round(gray.shape[0]*(1-mask))]
  if float(gray.max())<6:black.append(n+1)
  if prev is not None:
   delta=float(cv2.absdiff(prev,gray).mean());diffs.append(delta)
   if delta>30:cuts.append(n+1)
   still=still+1 if delta<.09 else 0;longest=max(still,longest)
  if n in pick and save_sheet:
   cv2.putText(view,str(n+1),(4,15),0,.38,(0,0,0),3)
   cv2.putText(view,str(n+1),(4,15),0,.38,(255,255,255),1);sheet.append(view)
  prev=gray;n+=1
 cap.release()
 if frames is not None and n!=frames:errors.append('decoded count')
 if n!=int(video.get('nb_frames',n)):errors.append('short read')
 if not n:errors.append('empty')
 if longest>rate*.5:warnings.append('possible hold')
 if black:warnings.append('check dark frames')
 if sheet:
  while len(sheet)%4:sheet.append(np.zeros_like(sheet[0]))
  cv2.imwrite(str(Path(p).with_suffix('.jpg')),np.vstack([np.hstack(sheet[k:k+4]) for k in range(0,len(sheet),4)]))
 return dict(file=Path(p).name,width=w,height=h,fps=rate,frames=n,duration=duration,audio=a.get('codec_name') if a else None,sync=sync,black=black,still_run=longest,possible_cuts=cuts,median_motion=round(float(np.median(diffs)),3) if diffs else None,errors=errors,warnings=warnings)
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('movie');parser.add_argument('--reference');parser.add_argument('--mask',type=float,default=0,help='ignore bottom fraction for motion only')
 parser.add_argument('--frames',type=int);parser.add_argument('--fps',type=float);parser.add_argument('--size')
 opts=vars(parser.parse_args());p=opts.pop('movie')
 if not 0<=opts['mask']<.8:parser.error('invalid mask')
 result=review(p,**opts)
 Path(p).with_suffix('.qa.json').write_text(json.dumps(result,indent=2),encoding='utf8')
 print(json.dumps(result));raise SystemExit(int(bool(result['errors'])))
