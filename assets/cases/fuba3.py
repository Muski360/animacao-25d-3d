from pathlib import Path
P=Path(__file__).parent
src=(P/'base.py').read_text(encoding='utf-8-sig')
exec(src[:src.index('for i in range(25)')])
mouth=group('Voz',(0,-.502,.247),head)
for j in range(28):
 a=j*pi/14
 egg('LED',(.092*cos(a),0,.059*sin(a)+.035*cos(a)**2),(.035,.024,.03),glow,mouth)
exec(src[src.index('antenna=group'):src.index('for f in range(1,301)')])
exec((P/'common.py').read_text())
setup('Fuba',[head,mouth,ball,*feet])
for f in range(1,241):
 t=(f-1)/30
 vol,roundness=voice[f-1]
 key(mouth,f,scale=(1-.45*roundness,1,.14+vol))
 walk=smooth(t/3)
 phi=min(3,t)*2*pi
 swing=sin(phi)
 kick=bump((t-5.17)/.285)
 duck=bump((t-4.81)/.32)
 nod=bump((t-3.54)/.48)+.52*bump((t-7.25)/.72)
 wave=smooth((t-6.46)/.58)
 turn=.08*(1-smooth((t-2.42)/.58))-.13*wave
 py=1.47-1.47*walk
 key(root,f,(0,py,0),(0,0,turn))
 bz=.867+.04*abs(swing)+.009*sin(4*t)-.081*duck
 key(body,f,(0,0,bz),(.11*duck-.169*kick,.042*swing-.12*wave,.058*swing))
 key(head,f,rot=(.25*nod+.16*smooth((t-3.4)/.4)-.16*smooth((t-5)/.49)-.13*bump((t-5.74)/.45),.13*nod-.24*wave,.41*smooth((t-2.82)/.6)-.43*smooth((t-3.6)/.87)-.48*smooth((t-5.14)/.95)+.51*smooth((t-6.68)/.84)))
 key(antenna,f,rot=(.16*sin(2*phi)+.32*kick,.14*sin(5*t)+.31*wave*sin(10*t),0))
 for eye in eyes:key(eye,f,scale=(1,1,1-.932*max(bump((t-q)/.099) for q in [1,3.1,4.72,6.68])))
 for i,j in enumerate([-1,1]):
  key(arms[i],f,rot=(j*.54*swing+.19*kick,-j*(.22+.53*kick+.39*duck+(wave*(1.08+.17*sin(t*8)) if j==1 else 0)),0))
  z=max(0,swing*j)*.102
  u=min(3,t);base=math.floor(u-(.5 if i==0 else 0))+(.5 if i==0 else 0)
  y=1.47*(1-((1-smooth((u-base)*2))*smooth((base-.25)/3)+smooth((u-base)*2)*smooth((base+.75)/3)))-py
  if j==1:z+=kick*.216+duck*.086;y+=.18*duck-.398*kick
  # Inverter a rotação do quadril para preservar ponto e orientação do pé no piso.
  xlocal=j*.195*cos(turn)+y*sin(turn)
  ylocal=y*cos(turn)-j*.195*sin(turn)
  key(feet[i],f,(xlocal,ylocal,z),rot=(0,0,-turn))
  pt=Vector((xlocal,ylocal,z+.218));v=Vector((j*.195,0,bz-.197))-pt
  key(legs[i],f,pt+v/2,v.to_track_quat('Z','Y').to_euler(),(1,1,v.length))
 v=smooth((t-3.01)/1.69)
 x=2.8-2.56*v-1.56*max(0,t-5.16);y=-.973-1.1*max(0,t-5.16)
 z=.306+arc(t,3.01,3.85,.78)+arc(t,3.85,4.49,.28)+arc(t,4.49,4.71,.048)+arc(t,5.16,6.08,1.275)+arc(t,6.08,6.69,.46)
 key(ball,f,(x,y,z),(0,x/.3,.39))
 if t<3:camera(f,(1.38-1.59*walk,py-5.66+.94*walk,1.34+.18*walk),(0,py,1.18),1.13)
 elif t<5.3:camera(f,(-1.18+.33*(t-3),-5.8,1.06),(.449-.23*v,0,1.119),1.06)
 elif t<6.45:camera(f,(1.4-.73*(t-5.3),-6.69,1.95),(-.43,0,1.17))
 else:camera(f,(.29-.22*(t-6.45),-5.28+.36*smooth((t-6.45)/1.55),1.65),(-.02,0,1.21),1.13)
finish('Fuba')

