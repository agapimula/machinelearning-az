import React from "react";
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from "remotion";
export const Test: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f, fps, config:{damping:12}});
  return (
    <AbsoluteFill style={{background:"#111a22",justifyContent:"center",alignItems:"center",fontFamily:"Georgia,serif"}}>
      <Img src={staticFile("logo.png")} style={{width:360,transform:`scale(${s})`}}/>
      <div style={{color:"#fff",fontSize:84,marginTop:60,opacity:interpolate(f,[15,35],[0,1],{extrapolateRight:"clamp"})}}>Canada Bookkeeping Kit</div>
      <div style={{color:"#efd397",fontSize:110,marginTop:20,opacity:interpolate(f,[30,50],[0,1],{extrapolateRight:"clamp"})}}>$109.90 <span style={{fontSize:48,color:"#a9b1b8"}}>+ taxes</span></div>
    </AbsoluteFill>);
};
