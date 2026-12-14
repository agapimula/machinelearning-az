import React from "react";
import {Composition} from "remotion";
import {Test} from "./Comp";
import {OntarioKit, ONTARIO_FRAMES} from "./Ontario";
import {SetupGuide, SETUP_FRAMES} from "./Setup";
import {HeartVideo, HEART_FRAMES} from "./Heart";
export const RemotionRoot: React.FC = () => (<>
  <Composition id="Test" component={Test} durationInFrames={90} fps={30} width={1080} height={1920}/>
  <Composition id="OntarioKit" component={OntarioKit} durationInFrames={ONTARIO_FRAMES} fps={30} width={1080} height={1920}/>
  <Composition id="HeartVO" component={HeartVideo} durationInFrames={HEART_FRAMES} fps={30} width={1080} height={1920}/>
  <Composition id="SetupGuide" component={SetupGuide} durationInFrames={SETUP_FRAMES} fps={30} width={1920} height={1080}/>
</>);
