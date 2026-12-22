"""Render one Remotion composition from a prepared project using its locked CLI."""
import argparse,json,os,subprocess,time
from pathlib import Path
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('project',type=Path);p.add_argument('composition');p.add_argument('output',type=Path)
p.add_argument('--short-side',type=int,default=720);p.add_argument('--native',type=int,default=1080)
p.add_argument('--range',dest='interval');p.add_argument('--concurrency',type=int,default=2)
p.add_argument('--gl',default='angle',choices=['angle','egl','swangle','swiftshader','angle-egl'])
p.add_argument('--props',type=Path)
a=p.parse_args();root=a.project.resolve();out=a.output.resolve()
if out.exists():raise FileExistsError('Choose a new output path: '+str(out))
if min(a.short_side,a.native,a.concurrency)<1:raise ValueError('positive numbers required')
out.parent.mkdir(exist_ok=True,parents=True)
cli=root/'node_modules/@remotion/cli/remotion-cli.js'
if not cli.exists():raise FileNotFoundError('Run npm ci in project and check the pinned Remotion CLI.')
arg=['node',str(cli),'render','src/index.ts',a.composition,str(out),'--concurrency='+str(a.concurrency),'--scale='+str(a.short_side/a.native),'--crf=16','--audio-bitrate=192k','--gl='+a.gl,'--image-format=jpeg','--jpeg-quality=98']
if a.interval:arg.append('--frames='+a.interval)
if a.props:arg.append('--props='+str(a.props.resolve()))
t=time.perf_counter()
subprocess.run(arg,cwd=root,check=True)
out.with_suffix('.run.json').write_text(json.dumps(dict(comp=a.composition,seconds=time.perf_counter()-t,range=a.interval,short_side=a.short_side,gl=a.gl),indent=2))
