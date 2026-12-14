import React from "react";
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig, Easing} from "remotion";
import {TransitionSeries, springTiming} from "@remotion/transitions";
import {slide} from "@remotion/transitions/slide";
import {fade} from "@remotion/transitions/fade";
import {wipe} from "@remotion/transitions/wipe";
import {loadFont} from "@remotion/google-fonts/Gelasio";

const {fontFamily: SERIF} = loadFont("normal", {weights: ["400"], subsets: ["latin"]});
const SANS = "Inter, sans-serif";
const C = {ink: "#111a22", ink2: "#1c2a35", gold: "#d9b86f", goldL: "#efd397", paper: "#f7f6f2", muted: "#a9b1b8", red: "#d94b4b"};

const clamp = {extrapolateLeft: "clamp", extrapolateRight: "clamp"} as const;
const useSpr = (delay = 0, damping = 14) => {
  const f = useCurrentFrame(); const {fps} = useVideoConfig();
  return spring({frame: f - delay, fps, config: {damping}});
};
const fadeUp = (f: number, d: number) => ({
  opacity: interpolate(f, [d, d + 12], [0, 1], clamp),
  transform: `translateY(${interpolate(f, [d, d + 18], [40, 0], {...clamp, easing: Easing.out(Easing.cubic)})}px)`,
});

// moving gold grid background
const Bg: React.FC<{light?: boolean}> = ({light}) => {
  const f = useCurrentFrame();
  const line = light ? "rgba(17,26,34,.05)" : "rgba(239,211,151,.07)";
  return (
    <AbsoluteFill style={{background: light ? C.paper : `radial-gradient(900px 700px at 75% 15%, #263644, ${C.ink} 70%)`}}>
      <AbsoluteFill style={{
        backgroundImage: `linear-gradient(${line} 2px, transparent 2px), linear-gradient(90deg, ${line} 2px, transparent 2px)`,
        backgroundSize: "90px 90px", backgroundPosition: `0 ${f * 0.8}px`,
      }}/>
    </AbsoluteFill>
  );
};

const Label: React.FC<{children: React.ReactNode; d?: number; light?: boolean}> = ({children, d = 0, light}) => {
  const f = useCurrentFrame();
  return <div style={{...fadeUp(f, d), fontFamily: SANS, fontWeight: 600, fontSize: 38, letterSpacing: 6, textTransform: "uppercase", color: light ? "#b8964d" : C.gold}}>{children}</div>;
};
const Title: React.FC<{children: React.ReactNode; d?: number; light?: boolean; size?: number}> = ({children, d = 6, light, size = 104}) => {
  const f = useCurrentFrame();
  return <div style={{...fadeUp(f, d), fontFamily: SERIF, fontSize: size, lineHeight: 1.08, color: light ? C.ink : "#fff", marginTop: 22}}>{children}</div>;
};

/* 1. Hook */
const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const words = ["Running", "a", "business", "in", "Ontario?"];
  const u = interpolate(f, [38, 60], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const pin = useSpr(55, 9);
  return (
    <AbsoluteFill>
      <Bg/>
      <AbsoluteFill style={{padding: 90, justifyContent: "center"}}>
        <div style={{fontFamily: SERIF, fontSize: 132, lineHeight: 1.05, color: "#fff"}}>
          {words.map((w, i) => {
            const s = spring({frame: f - i * 5, fps: 30, config: {damping: 13}});
            const isOn = w === "Ontario?";
            return <span key={i} style={{display: "inline-block", marginRight: 30, transform: `translateY(${(1 - s) * 80}px)`, opacity: s, color: isOn ? C.goldL : "#fff", position: "relative"}}>
              {w}
              {isOn && <span style={{position: "absolute", left: 0, bottom: -6, height: 10, borderRadius: 5, background: C.gold, width: `${u * 100}%`}}/>}
            </span>;
          })}
        </div>
        <div style={{...fadeUp(f, 50), fontFamily: SANS, fontSize: 48, color: C.muted, marginTop: 50, lineHeight: 1.4}}>
          Your books can be this simple.
        </div>
      </AbsoluteFill>
      {/* map pin */}
      <div style={{position: "absolute", right: 120, top: 300, transform: `scale(${pin})`, transformOrigin: "bottom center"}}>
        <svg width="150" height="200" viewBox="0 0 60 80"><path d="M30 2C15 2 4 13 4 28c0 20 26 48 26 48s26-28 26-48C56 13 45 2 30 2z" fill={C.gold}/><circle cx="30" cy="28" r="10" fill={C.ink}/></svg>
      </div>
    </AbsoluteFill>
  );
};

/* 2. Spreadsheet rows */
const ROWS = [
  {d: "Client invoice #104", c: "Sales", l: "", a: "+$2,400.00", pos: true},
  {d: "Google Ads", c: "Advertising", l: "8521", a: "-$180.00"},
  {d: "Printer paper & ink", c: "Office expenses", l: "8810", a: "-$64.50"},
  {d: "Gas, client visit", c: "Motor vehicle", l: "9281", a: "-$72.30"},
  {d: "Client invoice #105", c: "Sales", l: "", a: "+$1,850.00", pos: true},
  {d: "Internet (home office)", c: "Home office", l: "9945", a: "-$95.00"},
];
const Sheet: React.FC = () => {
  const f = useCurrentFrame();
  const card = useSpr(4, 16);
  return (
    <AbsoluteFill>
      <Bg light/>
      <AbsoluteFill style={{padding: "0 60px", justifyContent: "center"}}>
        <Label light>Income &amp; expenses</Label>
        <Title light>Sorted into CRA categories, with T2125 lines.</Title>
        <div style={{marginTop: 70, background: "#fff", borderRadius: 34, boxShadow: "0 40px 90px -40px rgba(17,26,34,.45)", overflow: "hidden", transform: `translateY(${(1 - card) * 300}px)`, opacity: card}}>
          <div style={{display: "flex", background: C.ink, color: C.goldL, fontFamily: SANS, fontWeight: 600, fontSize: 30, padding: "30px 34px"}}>
            <div style={{flex: 1.5}}>Description</div><div style={{flex: 1.3}}>Category</div><div style={{width: 230, textAlign: "right"}}>Amount</div>
          </div>
          {ROWS.map((r, i) => {
            const d = 18 + i * 9;
            const s = spring({frame: f - d, fps: 30, config: {damping: 15}});
            const tag = spring({frame: f - d - 8, fps: 30, config: {damping: 10}});
            return (
              <div key={i} style={{display: "flex", alignItems: "center", padding: "34px 34px", borderBottom: "2px solid #eee9de", fontFamily: SANS, fontSize: 34, color: C.ink, opacity: s, transform: `translateX(${(1 - s) * 120}px)`}}>
                <div style={{flex: 1.5}}>{r.d}</div>
                <div style={{flex: 1.3}}>
                  <span style={{display: "inline-block", transform: `scale(${tag})`, background: r.pos ? "#e5f3ea" : "#f6edd8", color: r.pos ? "#1f7a45" : "#8a6a24", borderRadius: 40, padding: "8px 18px", fontSize: 26, fontWeight: 600}}>
                    {r.l ? `${r.l} · ${r.c}` : r.c}
                  </span>
                </div>
                <div style={{width: 230, textAlign: "right", fontWeight: 600, color: r.pos ? "#1f7a45" : C.ink, fontVariantNumeric: "tabular-nums"}}>{r.a}</div>
              </div>
            );
          })}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* 3. HST */
const Hst: React.FC = () => {
  const f = useCurrentFrame();
  const big = useSpr(0, 10);
  const val = interpolate(f, [20, 75], [0, 2340], {...clamp, easing: Easing.out(Easing.cubic)});
  const fill = interpolate(f, [20, 75], [0, 0.78], {...clamp, easing: Easing.out(Easing.cubic)});
  const coins = [0, 1, 2, 3, 4, 5, 6];
  return (
    <AbsoluteFill>
      <Bg/>
      <AbsoluteFill style={{padding: "0 70px", justifyContent: "center"}}>
        <Label>HST tracker</Label>
        <Title>Know what to set aside, before it's due.</Title>
        <div style={{display: "flex", alignItems: "center", gap: 50, marginTop: 90}}>
          <div style={{width: 380, height: 380, borderRadius: "50%", background: `linear-gradient(135deg, ${C.goldL}, ${C.gold})`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", transform: `scale(${big}) rotate(${(1 - big) * -90}deg)`, boxShadow: "0 30px 80px -20px rgba(217,184,111,.6)"}}>
            <div style={{fontFamily: SERIF, fontSize: 150, color: C.ink, lineHeight: 1}}>13%</div>
            <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 40, color: C.ink, letterSpacing: 4}}>HST</div>
          </div>
          {/* savings jar */}
          <div style={{position: "relative", width: 330, height: 420}}>
            <div style={{position: "absolute", inset: 0, border: `8px solid ${C.goldL}`, borderTop: "none", borderRadius: "0 0 60px 60px", overflow: "hidden"}}>
              <div style={{position: "absolute", left: 0, right: 0, bottom: 0, height: `${fill * 100}%`, background: `linear-gradient(180deg, ${C.gold}, #b8964d)`}}/>
            </div>
            <div style={{position: "absolute", left: -20, right: -20, top: -14, height: 22, borderRadius: 11, background: C.goldL}}/>
            {coins.map((c) => {
              const t = f - 18 - c * 7;
              const y = interpolate(t, [0, 16], [-60, 250 - c * 26], clamp);
              const o = interpolate(t, [0, 2, 14, 18], [0, 1, 1, 0], clamp);
              return <div key={c} style={{position: "absolute", left: 120 + (c % 3) * 20, top: y, width: 70, height: 70, borderRadius: "50%", background: C.goldL, border: `6px solid ${C.gold}`, opacity: o, fontFamily: SERIF, fontSize: 38, color: C.ink, display: "flex", alignItems: "center", justifyContent: "center"}}>$</div>;
            })}
          </div>
        </div>
        <div style={{...fadeUp(f, 30), marginTop: 90, background: C.ink2, borderRadius: 30, padding: "36px 44px", border: "2px solid rgba(239,211,151,.2)"}}>
          <div style={{fontFamily: SANS, fontSize: 38, color: C.muted}}>HST to set aside this quarter</div>
          <div style={{fontFamily: SERIF, fontSize: 110, color: C.goldL, fontVariantNumeric: "tabular-nums"}}>${Math.round(val).toLocaleString("en-CA")}</div>
          <div style={{fontFamily: SANS, fontSize: 32, color: C.muted, lineHeight: 1.35}}>Monthly, quarterly or annual filers · input tax credits included</div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* 4. Dashboard */
const BARS = [3.1, 3.6, 2.8, 4.2, 4.6, 3.9, 5.1, 4.4, 5.3, 4.8, 5.6, 6.2];
const Dash: React.FC = () => {
  const f = useCurrentFrame();
  const W = 880, H = 700, max = 7;
  const pts = BARS.map((v, i) => [40 + i * ((W - 80) / 11), H - (v / max) * H * 0.85]);
  const path = pts.map((p, i) => (i ? "L" : "M") + p[0] + " " + p[1]).join(" ");
  const draw = interpolate(f, [30, 75], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const profit = interpolate(f, [20, 70], [0, 4820], {...clamp, easing: Easing.out(Easing.cubic)});
  return (
    <AbsoluteFill>
      <Bg/>
      <AbsoluteFill style={{padding: "0 70px", justifyContent: "center"}}>
        <Label>Monthly dashboard</Label>
        <Title>See your profit, every single month.</Title>
        <div style={{marginTop: 70, background: C.ink2, borderRadius: 34, padding: 50, border: "2px solid rgba(239,211,151,.18)"}}>
          <div style={{display: "flex", justifyContent: "space-between", fontFamily: SANS, color: C.muted, fontSize: 34}}>
            <span>Profit · December</span><span style={{color: "#7fd19b", fontWeight: 600, opacity: interpolate(f, [60, 70], [0, 1], clamp)}}>▲ 11% vs November</span>
          </div>
          <div style={{fontFamily: SERIF, fontSize: 120, color: "#fff", fontVariantNumeric: "tabular-nums"}}>${Math.round(profit).toLocaleString("en-CA")}</div>
          <svg width={W} height={H} style={{marginTop: 20}}>
            {BARS.map((v, i) => {
              const s = spring({frame: f - 8 - i * 3, fps: 30, config: {damping: 14}});
              const h = (v / max) * H * 0.85 * s;
              return <rect key={i} x={pts[i][0] - 26} y={H - h} width={52} height={h} rx={10} fill={i === 11 ? C.goldL : "rgba(217,184,111,.45)"}/>;
            })}
            <path d={path} fill="none" stroke="#fff" strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw}/>
            {draw > 0.98 && <circle cx={pts[11][0]} cy={pts[11][1]} r={16} fill={C.goldL} stroke="#fff" strokeWidth={6}/>}
          </svg>
          <div style={{display: "flex", justifyContent: "space-between", fontFamily: SANS, color: C.muted, fontSize: 24, padding: "10px 20px 0"}}>
            {"JFMAMJJASOND".split("").map((m, i) => <span key={i}>{m}</span>)}
          </div>
        </div>
        <div style={{...fadeUp(f, 50), fontFamily: SANS, fontSize: 38, color: C.muted, marginTop: 50, lineHeight: 1.35}}>Plus a tax set-aside estimate, so April has no surprises.</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* 5. Deadlines */
const DL = [
  {m: "JAN", d: "31", t: "HST return, quarterly filers"},
  {m: "FEB", d: "28", t: "T4 slips to employees and CRA"},
  {m: "APR", d: "30", t: "Pay any tax owing"},
  {m: "JUN", d: "15", t: "Self-employed tax return due"},
];
const Deadlines: React.FC = () => {
  const f = useCurrentFrame();
  return (
    <AbsoluteFill>
      <Bg light/>
      <AbsoluteFill style={{padding: "0 70px", justifyContent: "center"}}>
        <Label light>Deadline calendar</Label>
        <Title light>Never miss a CRA date again.</Title>
        <div style={{marginTop: 70, display: "flex", flexDirection: "column", gap: 32}}>
          {DL.map((x, i) => {
            const d = 14 + i * 10;
            const s = spring({frame: f - d, fps: 30, config: {damping: 12}});
            const chk = spring({frame: f - d - 14, fps: 30, config: {damping: 9}});
            return (
              <div key={i} style={{display: "flex", alignItems: "center", gap: 34, background: "#fff", borderRadius: 28, padding: "34px 36px", boxShadow: "0 20px 50px -30px rgba(17,26,34,.4)", transform: `scale(${0.7 + 0.3 * s})`, opacity: s}}>
                <div style={{width: 130, borderRadius: 20, overflow: "hidden", textAlign: "center", border: "3px solid #eee9de", flex: "none"}}>
                  <div style={{background: C.red, color: "#fff", fontFamily: SANS, fontWeight: 700, fontSize: 26, padding: 6}}>{x.m}</div>
                  <div style={{fontFamily: SERIF, fontSize: 64, color: C.ink, lineHeight: 1.3}}>{x.d}</div>
                </div>
                <div style={{flex: 1, fontFamily: SANS, fontSize: 42, fontWeight: 500, color: C.ink, lineHeight: 1.25}}>{x.t}</div>
                <svg width="70" height="70" viewBox="0 0 70 70" style={{transform: `scale(${chk})`, flex: "none"}}><circle cx="35" cy="35" r="33" fill={C.gold}/><path d="M20 36l10 10 20-22" stroke={C.ink} strokeWidth="7" fill="none" strokeLinecap="round" strokeLinejoin="round"/></svg>
              </div>
            );
          })}
        </div>
        <div style={{...fadeUp(f, 60), fontFamily: SANS, fontSize: 38, color: "#5b6670", marginTop: 60, lineHeight: 1.35}}>Plus a vehicle logbook, home office calculator and a year-end pack for your accountant.</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

/* 6. End card */
const End: React.FC = () => {
  const f = useCurrentFrame();
  const logo = useSpr(0, 11);
  const shine = interpolate(f, [30, 70], [-120, 220], clamp);
  return (
    <AbsoluteFill>
      <Bg/>
      <AbsoluteFill style={{alignItems: "center", justifyContent: "center", textAlign: "center", padding: 80}}>
        <Img src={staticFile("logo.png")} style={{width: 400, transform: `scale(${logo}) rotate(${(1 - logo) * 40}deg)`, borderRadius: "50%"}}/>
        <div style={{...fadeUp(f, 12), fontFamily: SERIF, fontSize: 90, color: "#fff", lineHeight: 1.1, marginTop: 60}}>Ontario Small Business<br/>Bookkeeping System</div>
        <div style={{...fadeUp(f, 22), position: "relative", overflow: "hidden", marginTop: 50, padding: "20px 60px", borderRadius: 100, background: `linear-gradient(135deg, ${C.goldL}, ${C.gold})`}}>
          <span style={{fontFamily: SERIF, fontSize: 130, color: C.ink}}>$89</span>
          <span style={{fontFamily: SANS, fontWeight: 600, fontSize: 44, color: C.ink, marginLeft: 16}}>+ HST</span>
          <div style={{position: "absolute", top: 0, bottom: 0, width: 80, left: `${shine}%`, background: "linear-gradient(90deg, transparent, rgba(255,255,255,.7), transparent)", transform: "skewX(-20deg)"}}/>
        </div>
        <div style={{...fadeUp(f, 32), fontFamily: SANS, fontSize: 46, color: C.goldL, marginTop: 50}}>Bonus: 12-month Cash Flow Planner</div>
        <div style={{...fadeUp(f, 40), fontFamily: SANS, fontWeight: 600, fontSize: 50, color: "#fff", marginTop: 60, border: `3px solid ${C.gold}`, borderRadius: 100, padding: "18px 50px"}}>metarithmika.ca/kits</div>
        <div style={{...fadeUp(f, 48), fontFamily: SANS, fontSize: 36, color: C.muted, marginTop: 40}}>English · Español · Ελληνικά · 15+ years as a team</div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

const T = 18;
const timing = springTiming({config: {damping: 200}, durationInFrames: T});
export const SCENES = [90, 120, 120, 120, 120, 120];
export const ONTARIO_FRAMES = SCENES.reduce((a, b) => a + b, 0) - T * (SCENES.length - 1);

export const OntarioKit: React.FC = () => (
  <TransitionSeries>
    <TransitionSeries.Sequence durationInFrames={SCENES[0]}><Hook/></TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={wipe({direction: "from-bottom"})} timing={timing}/>
    <TransitionSeries.Sequence durationInFrames={SCENES[1]}><Sheet/></TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={slide({direction: "from-right"})} timing={timing}/>
    <TransitionSeries.Sequence durationInFrames={SCENES[2]}><Hst/></TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={slide({direction: "from-bottom"})} timing={timing}/>
    <TransitionSeries.Sequence durationInFrames={SCENES[3]}><Dash/></TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={wipe({direction: "from-left"})} timing={timing}/>
    <TransitionSeries.Sequence durationInFrames={SCENES[4]}><Deadlines/></TransitionSeries.Sequence>
    <TransitionSeries.Transition presentation={fade()} timing={timing}/>
    <TransitionSeries.Sequence durationInFrames={SCENES[5]}><End/></TransitionSeries.Sequence>
  </TransitionSeries>
);
