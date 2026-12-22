// Palco • adaptação da arquitetura de direção por quadro do WinkLore (MIT).
import React,{useMemo} from 'react';
import {AbsoluteFill,Audio,staticFile,useCurrentFrame,useVideoConfig} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useThree} from '@react-three/fiber';
import * as T from 'three';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import score from './clockscene.json';
type Vec=[number,number,number];
type Tr={p?:Vec;r?:Vec;d?:Vec};
type Node=Tr & {n:string;k:string;c:string;a:number|null;b:number};
type Frame={k:Record<string,Tr>;cam:Record<string,[Vec,Vec]>};
const doc=score as unknown as {objects:Node[];frames:Frame[];lights:[number,number,number,number,string][]};
const move=(o:T.Object3D,m:Tr)=>{
 if(m.p)o.position.set(...m.p);
 if(m.r)o.rotation.set(...m.r,'ZYX');
 if(m.d)o.scale.set(...m.d);
};
function build(){
 const root=new T.Group(), actors:T.Object3D[]=[], display=new T.Group();
 root.rotation.x=-Math.PI/2;
 const buckets=new Map<string,number[]>();
 for(const [i,s] of doc.objects.entries()){
  const n=new T.Object3D();n.name=s.n;move(n,s);actors.push(n);
  (s.a===null?root:actors[s.a]).add(n);
  if(s.k==='group') continue;
  const key=s.k+'|'+s.c+'|'+(s.b/Math.min(...s.d!)).toFixed(2);
  if(!buckets.has(key))buckets.set(key,[]);
  buckets.get(key)!.push(i);
 }
 const batches:Array<[T.InstancedMesh,number[]]>=[];
 for(const [key,ids] of buckets){
  const [k,c,r]=key.split('|');
  const g=k==='box'?(+r?new RoundedBoxGeometry(1,1,1,2,+r):new T.BoxGeometry()):
    k==='egg'?new T.SphereGeometry(.5,24,16):new T.CylinderGeometry(k==='cone'?.267:.5,.5,1,40).rotateX(Math.PI/2);
  const col=new T.Color('#'+c.slice(0,6));
  const mat=new T.MeshStandardMaterial({color:col,roughness:.64,emissive:c.endsWith('*')?col:new T.Color(0),emissiveIntensity:2.3});
  const b=new T.InstancedMesh(g,mat,ids.length);b.castShadow=true;b.receiveShadow=true;b.frustumCulled=false;
  batches.push([b,ids]);display.add(b);
 }
 for(const [x,y,z,w,hex] of doc.lights){
  const l=new T.PointLight('#'+hex,w*4.6,16,2);
  l.position.set(x,z,-y);l.castShadow=w>4;l.shadow.mapSize.set(1024,1024);l.shadow.bias=-.0006;l.shadow.normalBias=.009;l.shadow.camera.near=.1;l.shadow.camera.far=14;
  display.add(l);
 }
 display.add(new T.HemisphereLight(0xfff0d9,0x9978a3,1.08));
 return {display,actors,batches,root};
}
function Stage(){
 const f=useCurrentFrame(),{width,height}=useVideoConfig();
 const w=useMemo(build,[]);const {camera,gl,scene}=useThree();
 gl.toneMapping=T.ACESFilmicToneMapping;gl.toneMappingExposure=1.04;
 gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFSoftShadowMap;scene.background=new T.Color(0x281833);
 const frame=doc.frames[f];const [pos,target]=frame.cam[width>height?'H':'V'];
 camera.position.set(pos[0],pos[2],-pos[1]);camera.lookAt(target[0],target[2],-target[1]);
 for(const [id,tr] of Object.entries(frame.k))move(w.actors[+id],tr);
 w.root.updateMatrixWorld(true);
 for(const [batch,ids] of w.batches){
  ids.forEach((i,j)=>batch.setMatrixAt(j,w.actors[i].matrixWorld));batch.instanceMatrix.needsUpdate=true;
 }
 return <primitive object={w.display}/>;
}
export const Palco: React.FC<{audio:string}>=({audio})=>{
 const {width,height}=useVideoConfig();
 return <AbsoluteFill style={{backgroundColor:'#291a24'}}>
 <ThreeCanvas width={width} height={height} shadows camera={{fov:2*Math.atan(.4)*180/Math.PI,near:.03,far:70}} gl={{antialias:true,preserveDrawingBuffer:true}}>
  <Stage/>
 </ThreeCanvas>
 {audio&&<Audio src={staticFile(audio)}/>}
 </AbsoluteFill>
};
