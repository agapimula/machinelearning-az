import React from "react";
import {AbsoluteFill, Audio, Img, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {loadFont} from "@remotion/google-fonts/Gelasio";

const {fontFamily: SERIF} = loadFont("normal", {weights: ["400"], subsets: ["latin"]});
const SANS = "Inter, sans-serif";
const C = {ink: "#111a22", ink2: "#1c2a35", gold: "#d9b86f", goldL: "#efd397", paper: "#f7f6f2", muted: "#a9b1b8"};
import T from "./vo_timings.json";
const FPS = 30;
const clamp = {extrapolateLeft: "clamp", extrapolateRight: "clamp"} as const;
const up = (f: number, d: number) => ({
  opacity: interpolate(f, [d, d + 12], [0, 1], clamp),
  transform: `translateY(${interpolate(f, [d, d + 18], [36, 0], {...clamp, easing: Easing.out(Easing.cubic)})}px)`,
});

const Bg: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill style={{background: `radial-gradient(1100px 800px at 80% 10%, #263644, ${C.ink} 70%)`}}>
      <AbsoluteFill style={{backgroundImage: "linear-gradient(rgba(239,211,151,.06) 2px, transparent 2px), linear-gradient(90deg, rgba(239,211,151,.06) 2px, transparent 2px)", backgroundSize: "90px 90px", backgroundPosition: `0 ${f * 0.5}px`}}/>
    </AbsoluteFill>
  );
};

type Shot = {src: string; w: number; h: number; zoom: number; from: [number, number]; to: [number, number]; hl?: [number, number, number, number]};
const CW = 1180, CH = 800;
const Screen: React.FC<{shot: Shot; dur: number; tab: string}> = ({shot, dur, tab}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const s = spring({frame: f - 6, fps, config: {damping: 16}});
  const k = interpolate(f, [20, dur - 15], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const iw = CW * shot.zoom, ih = iw * shot.h / shot.w;
  const fx = shot.from[0] + (shot.to[0] - shot.from[0]) * k, fy = shot.from[1] + (shot.to[1] - shot.from[1]) * k;
  const left = -fx * Math.max(0, iw - CW), top = ih > CH ? -fy * (ih - CH) : (CH - ih) / 2;
  return (
    <div style={{position: "absolute", right: 60, top: 110, width: CW + 28, opacity: s, transform: `translateX(${(1 - s) * 120}px)`}}>
      <div style={{background: "#fff", borderRadius: 22, padding: 14, boxShadow: "0 50px 100px -40px rgba(0,0,0,.8)"}}>
        <div style={{width: CW, height: CH, overflow: "hidden", position: "relative", borderRadius: 10, background: "#fff"}}>
          <Img src={staticFile(shot.src)} style={{position: "absolute", width: iw, height: ih, left, top, maxWidth: "none"}}/>
          {shot.hl && <div style={{position: "absolute", left: left + shot.hl[0] * iw / shot.w, top: top + shot.hl[1] * iw / shot.w, width: shot.hl[2] * iw / shot.w, height: shot.hl[3] * iw / shot.w, border: "6px solid #d94b4b", borderRadius: 12, boxShadow: "0 0 0 9999px rgba(255,255,255,.55)", opacity: interpolate(f, [25, 40], [0, 1], clamp)}}/>}
        </div>
      </div>
      <div style={{display: "flex", gap: 10, marginTop: 16, fontFamily: SANS, fontSize: 24}}>
        <span style={{background: C.gold, color: C.ink, fontWeight: 700, padding: "8px 20px", borderRadius: 10}}>{tab}</span>
        <span style={{color: C.muted, padding: "8px 4px"}}>tab in the Excel file · real screenshot of the example file</span>
      </div>
    </div>
  );
};

const Side: React.FC<{n?: string; title: string; lines: string[]; dur: number; cues: number[]}> = ({n, title, lines, dur, cues}) => {
  const f = useCurrentFrame();
  return (
    <div style={{position: "absolute", left: 70, top: 110, width: 540}}>
      {n && <div style={{...up(f, 0), fontFamily: SANS, fontWeight: 700, fontSize: 30, letterSpacing: 5, color: C.ink, background: C.gold, display: "inline-block", padding: "8px 22px", borderRadius: 40}}>STEP {n} OF 6</div>}
      <div style={{...up(f, 6), fontFamily: SERIF, fontSize: 72, lineHeight: 1.06, color: "#fff", marginTop: 26}}>{title}</div>
      <div style={{marginTop: 34, display: "flex", flexDirection: "column", gap: 22}}>
        {lines.map((l, i) => (
          <div key={i} style={{...up(f, cues[i] ?? Math.round(dur * 0.1 + i * dur * 0.74 / lines.length)), display: "flex", gap: 16, fontFamily: SANS, fontSize: 36, lineHeight: 1.3, color: "#e9e6de"}}>
            <span style={{color: C.gold, flex: "none"}}>→</span><span>{l}</span>
          </div>
        ))}
      </div>
    </div>
  );
};

const Intro: React.FC<{cue: number}> = ({cue}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const logo = spring({frame: f, fps, config: {damping: 12}});
  return (
    <AbsoluteFill style={{alignItems: "center", justifyContent: "center", textAlign: "center"}}>
      <Img src={staticFile("logo.png")} style={{width: 240, borderRadius: "50%", transform: `scale(${logo})`}}/>
      <div style={{...up(f, 10), fontFamily: SANS, fontWeight: 600, fontSize: 34, letterSpacing: 8, color: C.gold, marginTop: 40}}>CANADA BOOKKEEPING KIT</div>
      <div style={{...up(f, 18), fontFamily: SERIF, fontSize: 120, color: "#fff", lineHeight: 1.05, marginTop: 14}}>How to set up your kit</div>
      <div style={{...up(f, 30), fontFamily: SANS, fontSize: 46, color: C.goldL, marginTop: 30}}>You type. The file does the math.</div>
      <div style={{...up(f, cue), fontFamily: SANS, fontWeight: 700, fontSize: 40, color: C.ink, background: C.gold, padding: "12px 40px", borderRadius: 60, marginTop: 36}}>6 easy steps · no math needed</div>
    </AbsoluteFill>
  );
};

const Files: React.FC<{dur: number; cues: number[]}> = ({cues}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const card = (k: number) => { const s = spring({frame: f - cues[k], fps, config: {damping: 13}}); return {opacity: s, transform: `scale(${0.8 + 0.2 * s})`}; };
  const box: React.CSSProperties = {flex: 1, background: C.ink2, border: "2px solid rgba(239,211,151,.25)", borderRadius: 28, padding: "30px 44px"};
  const pill: React.CSSProperties = {flex: 1, borderRadius: 22, padding: "26px 40px", fontFamily: SANS, fontSize: 40};
  return (
    <AbsoluteFill style={{padding: "60px 110px", justifyContent: "center"}}>
      <div style={{...up(f, 0), fontFamily: SERIF, fontSize: 84, color: "#fff"}}>Before you start</div>
      <div style={{display: "flex", gap: 40, marginTop: 30}}>
        <div style={{...box, ...card(0)}}>
          <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 30, color: C.gold, letterSpacing: 4}}>FILE 1 · BLANK</div>
          <div style={{fontFamily: SERIF, fontSize: 56, color: "#fff", marginTop: 8}}>Yours to use</div>
          <div style={{fontFamily: SANS, fontSize: 34, color: C.muted, marginTop: 8, lineHeight: 1.35}}>Empty and ready for you.</div>
        </div>
        <div style={{...box, ...card(1)}}>
          <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 30, color: C.gold, letterSpacing: 4}}>FILE 2 · EXAMPLE</div>
          <div style={{fontFamily: SERIF, fontSize: 56, color: "#fff", marginTop: 8}}>Already filled in</div>
          <div style={{fontFamily: SANS, fontSize: 34, color: C.muted, marginTop: 8, lineHeight: 1.35}}>So you can see how it looks.</div>
        </div>
      </div>
      <div style={{...up(f, cues[2]), fontFamily: SANS, fontWeight: 700, fontSize: 30, color: C.goldL, letterSpacing: 4, marginTop: 34}}>THE TABS AT THE BOTTOM</div>
      <div style={{display: "flex", gap: 40, marginTop: 14}}>
        <div style={{...card(3), ...pill, background: C.gold, color: C.ink}}><b>Gold tabs:</b> you fill these in.</div>
        <div style={{...card(4), ...pill, background: "#0a1016", color: "#fff", border: "2px solid #6b7780"}}><b>Dark tabs:</b> done for you. Just read.</div>
      </div>
      <div style={{...up(f, cues[5]), fontFamily: SANS, fontWeight: 700, fontSize: 30, color: C.goldL, letterSpacing: 4, marginTop: 34}}>INSIDE A GOLD TAB</div>
      <div style={{display: "flex", gap: 40, marginTop: 14}}>
        <div style={{...card(6), ...pill, background: "#fff2cc", color: C.ink}}><b>Yellow boxes:</b> type here.</div>
        <div style={{...card(7), ...pill, background: "#eeeeee", color: C.ink}}><b>Grey boxes:</b> they fill in by themselves.</div>
      </div>
    </AbsoluteFill>
  );
};

const Step4: React.FC<{dur: number; cues: number[]}> = ({dur, cues}) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const card = (k: number) => { const s = spring({frame: f - cues[k], fps, config: {damping: 13}}); return {opacity: s, transform: `translateY(${(1 - s) * 60}px)`}; };
  const box: React.CSSProperties = {flex: 1, background: C.ink2, border: "2px solid rgba(239,211,151,.25)", borderRadius: 28, padding: "44px"};
  return (
    <AbsoluteFill style={{padding: "60px 110px", justifyContent: "center"}}>
      <div style={{...up(f, 0), fontFamily: SANS, fontWeight: 700, fontSize: 30, letterSpacing: 5, color: C.ink, background: C.gold, alignSelf: "flex-start", padding: "8px 22px", borderRadius: 40}}>STEP 4 OF 6</div>
      <div style={{...up(f, 6), fontFamily: SERIF, fontSize: 76, color: "#fff", marginTop: 22}}>Two extra tabs, only if you need them</div>
      <div style={{display: "flex", gap: 40, marginTop: 36}}>
        <div style={{...box, ...card(0)}}>
          <svg width="90" height="90" viewBox="0 0 20 20" fill="none" stroke={C.gold} strokeWidth="1.4"><path d="M3 13h14M5 13l1.5-5h7L15 13"/><circle cx="6.5" cy="15" r="1.5"/><circle cx="13.5" cy="15" r="1.5"/></svg>
          <div style={{fontFamily: SERIF, fontSize: 60, color: "#fff", marginTop: 10}}>Vehicle Log</div>
          <div style={{fontFamily: SANS, fontSize: 36, color: C.muted, marginTop: 12, lineHeight: 1.35}}>Do you drive for work? Write your trips here.</div>
        </div>
        <div style={{...box, ...card(1)}}>
          <svg width="90" height="90" viewBox="0 0 20 20" fill="none" stroke={C.gold} strokeWidth="1.4"><path d="M3 9l7-6 7 6v8H3z"/><path d="M8 17v-5h4v5"/></svg>
          <div style={{fontFamily: SERIF, fontSize: 60, color: "#fff", marginTop: 10}}>Home Office</div>
          <div style={{fontFamily: SANS, fontSize: 36, color: C.muted, marginTop: 12, lineHeight: 1.35}}>Do you work from home? Fill it in once a year.</div>
        </div>
      </div>
      <div style={{...card(2), marginTop: 36, background: "#fff", borderLeft: "16px solid #d94b4b", borderRadius: 22, padding: "28px 40px", display: "flex", gap: 30, alignItems: "center"}}>
        <svg width="84" height="84" viewBox="0 0 24 24" style={{flex: "none"}}><path d="M12 2 1 21h22z" fill="#d94b4b"/><path d="M12 9v6" stroke="#fff" strokeWidth="2.4" strokeLinecap="round"/><circle cx="12" cy="18" r="1.3" fill="#fff"/></svg>
        <div>
          <div style={{fontFamily: SANS, fontWeight: 800, fontSize: 44, color: C.ink}}>Write each bill in ONE place only.</div>
          <div style={{fontFamily: SANS, fontSize: 34, color: "#3b4650", marginTop: 6, lineHeight: 1.3}}>Bills for your home (rent, electricity, water, internet) go in <b>Home Office</b>. Do not put them in Expenses too, or they are counted twice.</div>
        </div>
      </div>
      <div style={{...up(f, dur - 110), fontFamily: SANS, fontSize: 34, color: C.goldL, marginTop: 26}}>You don't need them? Leave them empty.</div>
    </AbsoluteFill>
  );
};

const Outro: React.FC = () => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  const logo = spring({frame: f, fps, config: {damping: 12}});
  return (
    <AbsoluteFill style={{alignItems: "center", justifyContent: "center", textAlign: "center"}}>
      <Img src={staticFile("logo.png")} style={{width: 220, borderRadius: "50%", transform: `scale(${logo})`}}/>
      <div style={{...up(f, 8), fontFamily: SERIF, fontSize: 110, color: "#fff", marginTop: 30}}>Stuck? We are happy to help.</div>
      <div style={{...up(f, 22), fontFamily: SANS, fontWeight: 600, fontSize: 64, color: C.goldL, marginTop: 30}}>(613) 706-9580</div>
      <div style={{...up(f, 32), fontFamily: SANS, fontSize: 44, color: "#fff", marginTop: 24, border: `3px solid ${C.gold}`, borderRadius: 100, padding: "16px 50px"}}>Book a free call · metarithmika.ca/clarity-call</div>
      <div style={{...up(f, 44), fontFamily: SANS, fontSize: 32, color: C.muted, marginTop: 34}}>English · Español · Ελληνικά &nbsp;|&nbsp; The kit gives estimates and is not tax advice.</div>
    </AbsoluteFill>
  );
};

type Sc = {d: number; el: (d: number) => React.ReactNode};
const sec = (s: number) => Math.round(s * FPS);
const D = (T.d as number[]).map(sec);
const Q = (T.cues as number[][]).map((c) => c.map(sec));
const SC: Sc[] = [
  {d: D[0], el: () => <Intro cue={Q[0][0]}/>},
  {d: D[1], el: (d) => <Files dur={d} cues={Q[1]}/>},
  {d: D[2], el: (d) => <><Side dur={d} cues={Q[2]} n="1" title="Tell the file about you" lines={["Open the Setup tab.", "Choose your province.", "You work for yourself, with no company? Choose Sole proprietor.", "Choose the year. First day: most people use January 1."]}/><Screen tab="Setup" dur={d} shot={{src: "kit/setup.png", w: 2086, h: 563, zoom: 1.7, from: [0, 0], to: [0, 0], hl: [8, 171, 1225, 157]}}/></>},
  {d: D[3], el: (d) => <><Side dur={d} cues={Q[3]} n="2" title="Sales tax" lines={["The tax you add to your invoices. Its name depends on your province.", "For each tax: you have a tax number and you charge it? Choose Yes.", "You don't? Choose No.", "Pick how often you report it."]}/><Screen tab="Setup" dur={d} shot={{src: "kit/setup.png", w: 2086, h: 563, zoom: 1.7, from: [0, 0], to: [0, 0], hl: [8, 319, 1225, 120]}}/></>},
  {d: D[4], el: (d) => <><Side dur={d} cues={Q[4]} n="3" title="Every time you get paid" lines={["Go to the Income tab. Add one line.", "Write the date, who paid you, and the amount.", "Choose the tax type. The file adds the tax for you."]}/><Screen tab="Income" dur={d} shot={{src: "kit/income.png", w: 2876, h: 861, zoom: 2.1, from: [0, 0], to: [1, 0]}}/></>},
  {d: D[5], el: (d) => <><Side dur={d} cues={Q[5]} n="3" title="Every time you buy something" lines={["Go to the Expenses tab. Add one line.", "Copy the total and the tax from your receipt.", "Choose a category from the list.", "Keep the receipt."]}/><Screen tab="Expenses" dur={d} shot={{src: "kit/expenses.png", w: 2357, h: 824, zoom: 2.1, from: [0, 0], to: [1, 0]}}/></>},
  {d: D[6], el: (d) => <Step4 dur={d} cues={Q[6]}/>},
  {d: D[7], el: (d) => <><Side dur={d} cues={Q[7]} n="5" title="Once a month, take a look" lines={["Open the Dashboard.", "You don't type anything here.", "See how much money you made.", "See how much to keep aside for taxes. No surprises."]}/><Screen tab="Dashboard" dur={d} shot={{src: "kit/dashboard.png", w: 1552, h: 820, zoom: 1.75, from: [0, 0], to: [1, 0]}}/></>},
  {d: D[8], el: (d) => <><Side dur={d} cues={Q[8]} n="6" title="At the end of the year" lines={["Open the Year-End Pack.", "Everything is already added up for you.", "Send this page to your accountant. That's it!"]}/><Screen tab="Year-End Pack" dur={d} shot={{src: "kit/yearend.png", w: 1569, h: 1466, zoom: 1, from: [0, 0], to: [0, 1]}}/></>},
  {d: D[9], el: () => <Outro/>},
];
export const SETUP_FRAMES = SC.reduce((a, s) => a + s.d, 0);

const Fade: React.FC<{d: number; children: React.ReactNode}> = ({d, children}) => {
  const f = useCurrentFrame();
  return <AbsoluteFill style={{opacity: interpolate(f, [0, 8, d - 8, d], [0, 1, 1, 0], clamp)}}>{children}</AbsoluteFill>;
};

export const SetupGuide: React.FC = () => {
  const f = useCurrentFrame();
  let at = 0;
  const prog = f / SETUP_FRAMES;
  return (
    <AbsoluteFill style={{background: C.ink}}>
      <Bg/>
      {SC.map((s, i) => { const from = at; at += s.d; return <Sequence key={i} from={from} durationInFrames={s.d}><Fade d={s.d}>{s.el(s.d)}</Fade></Sequence>; })}
      <div style={{position: "absolute", left: 0, bottom: 0, height: 10, width: `${prog * 100}%`, background: C.gold}}/>
      {T.hasVoice ? <Audio src={staticFile("setup_vo.wav")}/> : <Audio src={staticFile("music.mp3")} volume={(fr) => interpolate(fr, [0, 20, SETUP_FRAMES - 45, SETUP_FRAMES], [0, 0.35, 0.35, 0], clamp)}/>}
    </AbsoluteFill>
  );
};
