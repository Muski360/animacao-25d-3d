import React from "react";
import { Composition } from "remotion";
import { z } from "zod";
import { Shot } from "./Shot";
import { DEFAULT_PROPS } from "./direction";

// Drag these in Remotion Studio (right panel, Props). The defaults render the shot exactly as designed.
export const hookSchema = z.object({
  bodyTurn: z.number().min(0).max(1).step(0.01),
  lampX: z.number().min(-3).max(3).step(0.05),
  cameraAngle: z.number().min(-30).max(30).step(1),
});

import {Palco} from "./Palco";
import timeline from "./clockscene.json";
export const Root: React.FC = () => (
  <>
  {["V","H"].map(o=><Composition key={o} id={"Oficina"+o} component={Palco} schema={z.object({audio:z.string()})} defaultProps={{audio:"Oficina.wav"}} durationInFrames={timeline.frames.length} fps={timeline.fps} width={o==="V"?1080:1920} height={o==="V"?1920:1080}/>)}
  <Composition id="Hook" component={Shot} schema={hookSchema} defaultProps={DEFAULT_PROPS} durationInFrames={120} fps={30} width={1080} height={1920} />
  </>
);

