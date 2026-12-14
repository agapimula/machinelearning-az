import React from "react";
import {AbsoluteFill, Audio, Img, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {loadFont} from "@remotion/google-fonts/Gelasio";
import CAPS from "./captions.json";

const {fontFamily: SERIF} = loadFont("normal", {weights: ["400"], subsets: ["latin"]});
const SANS = "Inter, sans-serif";
const C = {ink: "#111a22", ink2: "#1c2a35", gold: "#d9b86f", goldL: "#efd397", muted: "#a9b1b8"};
const FPS = 30;
const clamp = {extrapolateLeft: "clamp", extrapolateRight: "clamp"} as const;
export const HEART_FRAMES = Math.round(42.4 * FPS);

// shots: start/end in seconds of the final video, clip id, offset into the clip, horizontal focus %
type Shot = {s: number; e: number; id?: string; from?: number; x?: number};
const SHOTS: Shot[] = [
  {s: 0, e: 0.68, id: "42466", from: 3, x: 70},
  {s: 0.68, e: 1.6, id: "23529", from: 2, x: 52},
  {s: 1.6, e: 2.55, id: "49556", from: 2, x: 52},
  {s: 2.55, e: 3.75, id: "22961", from: 6, x: 84},
  {s: 3.75, e: 5.6, id: "22827", from: 1, x: 40},
  {s: 5.6, e: 7.0, id: "4526", from: 5.9, x: 34},
  {s: 7.0, e: 9.2, id: "25595", from: 2, x: 56},
  {s: 9.2, e: 12.45, id: "46505", from: 3, x: 44},
  {s: 12.45, e: 16.25}, // brand reveal
  {s: 16.25, e: 20.7, id: "1808", from: 2, x: 42},
  {s: 20.7, e: 24.05, id: "4533", from: 3, x: 58},
  {s: 24.05, e: 25.2, id: "4521", from: 3, x: 60},
  {s: 25.2, e: 26.7, id: "4957", from: 2, x: 76},
  {s: 26.7, e: 28.75, id: "17412", from: 1, x: 40},
  {s: 28.75, e: 31.6, id: "30005", from: 1, x: 44},
  {s: 31.6, e: 33.5, id: "30013", from: 1, x: 55},
  {s: 33.5, e: 38.1, id: "43259", from: 2, x: 52},
  {s: 38.1, e: 42.4}, // end card
];

const f2s = (s: number) => Math.round(s * FPS);

const Clip: React.FC<{shot: Shot}> = ({shot}) => {
  const f = useCurrentFrame();
  const dur = f2s(shot.e - shot.s);
  const z = interpolate(f, [0, dur], [1.04, 1.12]);
  return (
    <AbsoluteFill style={{overflow: "hidden", background: "#000"}}>
      <OffthreadVideo muted src={staticFile(`clips/${shot.id}.mp4`)} startFrom={f2s(shot.from ?? 0)}
        style={{width: "100%", height: "100%", objectFit: "cover", objectPosition: `${shot.x ?? 50}% 50%`, transform: `scale(${z})`}}/>
      <AbsoluteFill style={{background: "linear-gradient(180deg, rgba(17,26,34,.35) 0%, rgba(17,26,34,0) 25%, rgba(17,26,34,0) 55%, rgba(17,26,34,.75) 100%)"}}/>
    </AbsoluteFill>
  );
};

// small branded label that pops in at the top
const Tag: React.FC<{at: number; children: React.ReactNode; sub?: string}> = ({at, children, sub}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - f2s(at), fps, config: {damping: 13}});
  return (
    <div style={{position: "absolute", top: 230, left: 70, right: 70, display: "flex", justifyContent: "center", opacity: s, transform: `translateY(${(1 - s) * -60}px) scale(${0.9 + 0.1 * s})`}}>
      <div style={{background: "rgba(17,26,34,.88)", border: `3px solid ${C.gold}`, borderRadius: 30, padding: "26px 44px", textAlign: "center", boxShadow: "0 30px 60px -25px rgba(0,0,0,.7)"}}>
        <div style={{fontFamily: SERIF, fontSize: 64, color: C.goldL, lineHeight: 1.1}}>{children}</div>
        {sub && <div style={{fontFamily: SANS, fontSize: 34, color: "#fff", marginTop: 8}}>{sub}</div>}
      </div>
    </div>
  );
};

const Reveal: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const logo = spring({frame: f, fps, config: {damping: 12}});
  const words = ["Ontario", "Small Business", "Bookkeeping System"];
  return (
    <AbsoluteFill style={{background: `radial-gradient(900px 800px at 50% 35%, #2a3b49, ${C.ink} 70%)`, alignItems: "center", justifyContent: "center", textAlign: "center", padding: 70}}>
      <AbsoluteFill style={{backgroundImage: "linear-gradient(rgba(239,211,151,.07) 2px, transparent 2px), linear-gradient(90deg, rgba(239,211,151,.07) 2px, transparent 2px)", backgroundSize: "90px 90px", backgroundPosition: `0 ${f}px`}}/>
      <Img src={staticFile("logo.png")} style={{width: 360, borderRadius: "50%", transform: `scale(${logo}) rotate(${(1 - logo) * 30}deg)`}}/>
      <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 38, letterSpacing: 8, color: C.gold, marginTop: 60, opacity: interpolate(f, [8, 20], [0, 1], clamp)}}>THAT'S WHY WE BUILT THE</div>
      {words.map((w, i) => {
        const s = spring({frame: f - 22 - i * 8, fps, config: {damping: 14}});
        return <div key={i} style={{fontFamily: SERIF, fontSize: 104, lineHeight: 1.08, color: i === 0 ? C.goldL : "#fff", opacity: s, transform: `translateY(${(1 - s) * 60}px)`, marginTop: i === 0 ? 24 : 0}}>{w}</div>;
      })}
    </AbsoluteFill>
  );
};

const EndCard: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const logo = spring({frame: f, fps, config: {damping: 11}});
  const up = (d: number) => ({opacity: interpolate(f, [d, d + 10], [0, 1], clamp), transform: `translateY(${interpolate(f, [d, d + 14], [40, 0], {...clamp, easing: Easing.out(Easing.cubic)})}px)`});
  const shine = interpolate(f, [30, 70], [-120, 220], clamp);
  return (
    <AbsoluteFill style={{background: `radial-gradient(900px 800px at 50% 30%, #2a3b49, ${C.ink} 70%)`, alignItems: "center", justifyContent: "center", textAlign: "center", padding: 70}}>
      <Img src={staticFile("logo.png")} style={{width: 380, borderRadius: "50%", transform: `scale(${logo})`}}/>
      <div style={{...up(8), fontFamily: SERIF, fontSize: 84, color: "#fff", lineHeight: 1.1, marginTop: 56}}>Ontario Small Business<br/>Bookkeeping System</div>
      <div style={{...up(16), position: "relative", overflow: "hidden", marginTop: 48, padding: "18px 60px", borderRadius: 100, background: `linear-gradient(135deg, ${C.goldL}, ${C.gold})`}}>
        <span style={{fontFamily: SERIF, fontSize: 124, color: C.ink}}>$89</span>
        <span style={{fontFamily: SANS, fontWeight: 600, fontSize: 44, color: C.ink, marginLeft: 16}}>+ HST</span>
        <div style={{position: "absolute", top: 0, bottom: 0, width: 80, left: `${shine}%`, background: "linear-gradient(90deg, transparent, rgba(255,255,255,.7), transparent)", transform: "skewX(-20deg)"}}/>
      </div>
      <div style={{...up(24), fontFamily: SANS, fontWeight: 600, fontSize: 56, color: "#fff", marginTop: 56, border: `3px solid ${C.gold}`, borderRadius: 100, padding: "20px 56px"}}>metarithmika.ca/kits</div>
      <div style={{...up(32), fontFamily: SANS, fontSize: 36, color: C.muted, marginTop: 40}}>Excel or Google Sheets · Instant download</div>
    </AbsoluteFill>
  );
};

type Word = {t: string; s: number; e: number};
type Cap = {s: number; e: number; w: Word[]};
const Captions: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / FPS;
  if ((t > 12.4 && t < 16.25) || t > 38.1) return null;
  const caps = CAPS as Cap[];
  const i = caps.findIndex((c, k) => t >= c.s - 0.05 && t < (caps[k + 1]?.s ?? c.e + 0.6) - 0.05);
  if (i < 0) return null;
  const c = caps[i];
  if (t > c.e + 0.6) return null;
  const pop = interpolate(t - c.s, [0, 0.12], [0.85, 1], clamp);
  return (
    <div style={{position: "absolute", left: 60, right: 60, bottom: 300, textAlign: "center", transform: `scale(${pop})`}}>
      <span style={{fontFamily: SANS, fontWeight: 800, fontSize: 74, lineHeight: 1.2, color: "#fff", textShadow: "0 4px 18px rgba(0,0,0,.65), 0 0 2px rgba(0,0,0,.9)"}}>
        {c.w.map((w, k) => {
          const on = t >= w.s - 0.03;
          return <span key={k} style={{color: on ? (t < w.e + 0.15 ? C.goldL : "#fff") : "rgba(255,255,255,.55)"}}>{w.t}{" "}</span>;
        })}
      </span>
    </div>
  );
};

export const HeartVideo: React.FC = () => {
  const f = useCurrentFrame();
  const musicVol = (fr: number) => interpolate(fr, [0, 15, f2s(0.6), f2s(40.6), f2s(41.2), HEART_FRAMES - 10, HEART_FRAMES], [0, 0.22, 0.07, 0.07, 0.25, 0.25, 0], clamp);
  return (
    <AbsoluteFill style={{background: C.ink}}>
      {SHOTS.map((sh, i) => (
        <Sequence key={i} from={f2s(sh.s)} durationInFrames={f2s(sh.e) - f2s(sh.s)}>
          {sh.id ? <Clip shot={sh}/> : i === SHOTS.length - 1 ? <EndCard/> : <Reveal/>}
        </Sequence>
      ))}
      {/* feature tags */}
      <Sequence from={f2s(16.25)} durationInFrames={f2s(20.7) - f2s(16.25)}><Tag at={0.15} sub="Sorted for you">CRA categories</Tag></Sequence>
      <Sequence from={f2s(20.7)} durationInFrames={f2s(24.05) - f2s(20.7)}><Tag at={0.15} sub="Know what to set aside">13% HST tracker</Tag></Sequence>
      <Sequence from={f2s(24.05)} durationInFrames={f2s(25.2) - f2s(24.05)}><Tag at={0.05}>Vehicle logbook</Tag></Sequence>
      <Sequence from={f2s(25.2)} durationInFrames={f2s(26.7) - f2s(25.2)}><Tag at={0.05}>Home office calculator</Tag></Sequence>
      <Sequence from={f2s(26.7)} durationInFrames={f2s(28.75) - f2s(26.7)}><Tag at={0.05} sub="CRA and Ontario dates">Every deadline</Tag></Sequence>
      <Sequence from={f2s(28.75)} durationInFrames={f2s(33.5) - f2s(28.75)}><Tag at={0.2} sub="for your accountant">Year-end pack</Tag></Sequence>
      <Sequence from={f2s(33.5)} durationInFrames={f2s(38.1) - f2s(33.5)}><Tag at={0.15} sub="With a filled-in example">Excel or Google Sheets</Tag></Sequence>
      <Captions/>
      <Audio src={staticFile("vo_n.wav")}/>
      <Audio src={staticFile("music.mp3")} volume={musicVol}/>
    </AbsoluteFill>
  );
};
