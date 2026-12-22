// The DIRECTION of the shot as a pure function of the frame: camera + every character.
// The render (Shot.tsx) and the collision check (checks/collisions.ts) both call this,
// so what the check tests is exactly what you see.
import * as THREE from "three";
import { staticFile } from "remotion";
import { buildDeck } from "./world";
import { Puppet, type Face } from "./puppet";
import { hit, idle, lerp, span, wobble } from "./anim";

export const DURATION = 120;

/** The props you can drag in Remotion Studio (schema in Root.tsx). The defaults give the shot exactly as designed. */
export type ShotProps = {
  bodyTurn: number;    // 0..1: turns the captain's body (the head keeps facing you, the clothes slide around the torso)
  lampX: number;       // X of the left lantern in metres: the face shadows follow it
  cameraAngle: number; // degrees: orbits the camera around what it looks at
};
export const DEFAULT_PROPS: ShotProps = { bodyTurn: 0, lampX: -1.5, cameraAngle: 0 };
const DROP = 27;           // first frame of the sword's anticipation
const IMPACT = DROP + 7;   // the blade stops at the neck
const FOV = 43; // camera distance scale and lens for the ship deck

/** The swordsman's katana: a long slim blade with a bright edge, a dark round guard and a white wrapped grip. */
function makeSword() {
  const g = new THREE.Group();
  const steel = new THREE.MeshStandardMaterial({ color: "#dfe6ee", metalness: 0.85, roughness: 0.22 });
  const blade = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.95, 0.014), steel); blade.position.y = -0.62;
  const edge = new THREE.Mesh(new THREE.BoxGeometry(0.014, 0.95, 0.016), new THREE.MeshStandardMaterial({ color: "#ffffff", emissive: "#ffffff", emissiveIntensity: 0.4 }));
  edge.position.set(0.03, -0.62, 0);
  const guard = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.025, 16), new THREE.MeshStandardMaterial({ color: "#2a2630", metalness: 0.6, roughness: 0.35 }));
  guard.rotation.x = Math.PI / 2; guard.position.y = -0.13;
  const grip = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.24, 10), new THREE.MeshStandardMaterial({ color: "#f3eee6" }));
  g.add(blade, edge, guard, grip);
  g.traverse((o) => { const m = o as THREE.Mesh; if (m.isMesh) m.castShadow = true; });
  blade.userData.moving = "sword";
  return g;
}

/** Build the set and the cast ONCE. */
export function makeWorld() {
  const set = buildDeck();
  // Tripulação original, desenhada no Canvas de puppet.ts
  const captain = new Puppet({ robe: "#166a79", trim: "#f7c531", hair:"cap", hairColor:"#162541", height: 1.58, seed: 2 });
  const swordsman = new Puppet({ robe: "#a03244", trim: "#f7be53", hair:"topknot", hairColor:"#6c3024", height: 1.68, seed: 5, wide: 1.05 });
  captain.group.position.set(0, 0, 0.6);
  swordsman.group.position.set(0.85, 0, 1.0);
  captain.group.userData.actor = "captain"; swordsman.group.userData.actor = "swordsman";
  const sword = makeSword(); swordsman.hand[1].add(sword);
  for (const p of [captain, swordsman]) set.scene.add(p.group);
  return { set, captain, swordsman, sword, actors: [captain, swordsman] };
}
export type World = ReturnType<typeof makeWorld>;

/** Aproximar do capitão, recuar ao ouvir o riso. Preservar o eixo óptico da dupla. */
export function cameraAt(f: number, cam: THREE.PerspectiveCamera, p: ShotProps = DEFAULT_PROPS) {
  const a = span(f, -13, 59), b = span(f, 60, 126);
  const look = new THREE.Vector3(.43, .98, .67);
  const pos = new THREE.Vector3(.62, 1.52, 5.38);
  pos.sub(look).applyAxisAngle(new THREE.Vector3(0, 1, 0), p.cameraAngle*Math.PI/180).add(look);
  cam.position.copy(pos);cam.lookAt(look);
  const zoom = Math.exp(.38 * a - .39 * b + .00082*f);
  cam.fov = 360/Math.PI*Math.atan(Math.tan(FOV*Math.PI/360)/zoom);
  cam.updateProjectionMatrix();
}

export function direct(f: number, W: World, cam: THREE.Camera, p: ShotProps = DEFAULT_PROPS) {
  W.set.setLampX(p.lampX);
  // SWORDSMAN: katana held high, anticipation, 2-frame drop, stops at the captain's neck, the tip wobbles
  const h = hit(f, DROP, { antic: 5, act: 2, settle: 9, dip: 0.18, over: 0.06 });
  const up = 3.0 + 0.14 * Math.sin(f * 0.35);              // held overhead, swaying to threaten
  const down = 5.4;                                      // points left: the blade stops level in front of the captain's chest, under his chin
  W.swordsman.setFace(f < DROP ? "smug" : f < DROP + 21 ? "angry" : "grin");
  // O guarda segura o riso, inclina-se para ver e solta duas gargalhadas.
  const wave = (a:number,b:number,c:number) => span(f,a,b)-span(f,b,c);
  const laugh=wave(43,52,59)+wave(59,66,74)+.63*wave(74,81,90);
  const recoil=span(f,36,50)-span(f,59,75);
  const brag=span(f,61,78)-span(f,89,113);
  W.swordsman.update(cam, { armR: [up + (down - up) * h + 0.05 * wobble(f, IMPACT), 0.05 - 0.45 * h], armL: [0.3 - .91 * laugh, 0.9+.99*laugh], lean: -.04*h+.18*laugh, headTilt:-.25*recoil + .22*laugh, headDrop:.52*laugh, sy: 1 - 0.044 * laugh, yaw: -.5+.4*laugh });
  W.sword.rotation.z = 0.05 * wobble(f, IMPACT, 0.8, 9);

  // CAPTAIN (protagonist): chewing from f0 (mid-action), freezes, pulls his head in like a turtle, then looks smug into the lens
  const chew = f < IMPACT && Math.floor(f / 8) % 2 === 0;
  const face: Face = f < IMPACT ? (chew ? "chew" : "calm") : f < IMPACT + 40 ? "shock" : "smug";
  W.captain.setFace(face);
  const turtle = f < IMPACT ? 0 : hit(f, IMPACT - 2, { antic: 2, act: 2, settle: 8, dip: 0, over: 0.3 });
  W.captain.update(cam, {
    lean: -0.11 * span(f, 47, 58) + 0.17 * span(f, 61, 74), headDrop: 0.47 * turtle - (f > IMPACT + 19 ? 0.42 * span(f, IMPACT + 19, IMPACT + 30) : 0), sy: f < IMPACT ? 1 + 0.062 * Math.sin(f * 0.8) : 1 - 0.053*turtle - .065*recoil + .045*brag,
    armL: [-.15-.35*turtle-1.18*recoil,1.3+.6*turtle-2.8*recoil], armR: [.15+.35*turtle+.81*brag,-1.3-.6*turtle+2.7*brag], headTilt: f < IMPACT ? 0.155 * Math.sin(f * 0.38) : 0.34 * span(f, 44, 58) - 0.52 * span(f, 59, 75) + 0.045 * idle(f, 2), // chewing makes the head rock
    yaw: 1.4 * p.bodyTurn, // the bodyTurn prop: 0 = facing you (the designed shot)
  });

  W.set.updateLife(f);
}
