/* Metarithmika reel template: builds the scenes from window.REEL and a paused GSAP timeline.
   The renderer calls window.seek(t) for every frame. */
(() => {
  const R = window.REEL;
  const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
  const lines = (arr, emFrom) => arr.map((l, i) => `<span class="line"><span>${i >= emFrom ? `<em>${esc(l)}</em>` : esc(l)}</span></span>`).join('');
  const stage = document.getElementById('stage');
  let html = `<div class="orb a" id="orbA"></div><div class="orb b" id="orbB"></div><div id="grid"></div><div id="vignette"></div>
    <div id="brand"><img src="../../shared/logo.png" alt=""><span><b>METARITHMIKA</b><small>YOUR ACCOUNTING DEPARTMENT</small></span></div>
    <section class="scene" id="s0"><p class="kicker">${esc(R.hook.kicker)}</p><h1 class="h1">${lines(R.hook.lines, R.hook.emFrom ?? 99)}</h1>${R.hook.sub ? `<p class="sub">${esc(R.hook.sub)}</p>` : ''}</section>`;
  R.cards.forEach((c, i) => {
    const val = c.count != null ? `${esc(c.prefix || '')}<b data-count="${c.count}">${c.count}</b>${esc(c.suffix || '')}` : esc(c.value);
    html += `<section class="scene" id="c${i}"><div class="card"><p class="kicker"><i>${i + 1}</i>${esc(c.kicker)}</p>
      <div class="tile"><span class="m">${esc(c.top)}</span><span class="d ${c.size || ''}">${val}</span></div>
      <p class="what">${esc(c.what)}</p>${c.detail ? `<p class="detail">${esc(c.detail)}</p>` : ''}<div class="bar"><span></span></div></div></section>`;
  });
  html += `<section class="scene" id="out"><h2 class="h1">${lines(R.outro.lines, R.outro.emFrom ?? 99)}</h2><span class="cta">${esc(R.outro.cta || 'Book a free clarity call')}</span>
    <p class="url">metarithmika.ca</p>${R.outro.save ? `<p class="save"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M6 3h12v18l-6-4.5L6 21z"/></svg>${esc(R.outro.save)}</p>` : ''}</section>
    <div id="flash"></div>`;
  stage.innerHTML = html;
  document.querySelectorAll('[data-count]').forEach((b) => { b.style.fontWeight = 'inherit'; });

  const CARD = 3.05, HOOK = 3.0, OUTRO = 3.0;
  const duration = +(HOOK + CARD * R.cards.length + OUTRO).toFixed(2);
  window.TIMING = { fps: 30, duration };
  const tl = gsap.timeline({ paused: true, defaults: { ease: 'power3.out' } });
  gsap.set('.scene', { autoAlpha: 0 });
  gsap.set('#brand', { autoAlpha: 0, y: -20 });
  tl.to('#orbA', { x: 180, y: 140, duration, ease: 'sine.inOut' }, 0)
    .to('#orbB', { x: -160, y: -120, duration, ease: 'sine.inOut' }, 0)
    .to('#brand', { autoAlpha: 1, y: 0, duration: 0.8 }, 0.1);
  const flash = (t, o = 0.18) => tl.to('#flash', { opacity: o, duration: 0.07 }, t).to('#flash', { opacity: 0, duration: 0.3 }, t + 0.07);

  tl.set('#s0', { autoAlpha: 1 }, 0)
    .from('#s0 .kicker', { autoAlpha: 0, y: 20, duration: 0.6 }, 0.2)
    .from('#s0 .line > span', { yPercent: 110, duration: 0.8, stagger: 0.12, ease: 'expo.out' }, 0.35);
  if (R.hook.sub) tl.from('#s0 .sub', { autoAlpha: 0, y: 24, duration: 0.6 }, 1.2);
  tl.to('#s0', { autoAlpha: 0, scale: 0.95, duration: 0.25, ease: 'power2.in' }, HOOK - 0.25);

  const moves = ['up', 'zoom', 'flip'];
  R.cards.forEach((c, i) => {
    const s = `#c${i}`, t0 = HOOK + CARD * i, mv = moves[i % 3];
    tl.set(s, { autoAlpha: 1 }, t0); flash(t0);
    if (mv === 'up') tl.from(`${s} .card`, { y: 260, autoAlpha: 0, duration: 0.6 }, t0);
    if (mv === 'zoom') tl.from(`${s} .card`, { scale: 1.25, autoAlpha: 0, duration: 0.7, ease: 'expo.out' }, t0);
    if (mv === 'flip') tl.from(`${s} .card`, { rotationY: -70, transformPerspective: 2200, autoAlpha: 0, duration: 0.7 }, t0);
    tl.from(`${s} .tile`, { scale: 0.6, rotation: -6, autoAlpha: 0, duration: 0.6, ease: 'back.out(1.7)' }, t0 + 0.2);
    const d = document.querySelector(`${s} [data-count]`);
    if (d) { const o = { v: 0 }, to = +d.dataset.count; tl.to(o, { v: to, duration: 0.8, ease: 'power2.out', onUpdate: () => { d.textContent = Math.round(o.v); } }, t0 + 0.3); }
    tl.from(`${s} .what`, { autoAlpha: 0, y: 30, duration: 0.5 }, t0 + 0.55)
      .from(`${s} .bar > span`, { scaleX: 0, duration: 1.6, ease: 'power1.inOut' }, t0 + 0.9)
      .to(s, { autoAlpha: 0, scale: 0.95, duration: 0.22, ease: 'power2.in' }, t0 + CARD - 0.25);
    if (c.detail) tl.from(`${s} .detail`, { autoAlpha: 0, y: 24, duration: 0.5 }, t0 + 0.8);
  });

  const t5 = HOOK + CARD * R.cards.length;
  tl.set('#out', { autoAlpha: 1 }, t5); flash(t5, 0.22);
  tl.from('#out .line > span', { yPercent: 110, duration: 0.7, stagger: 0.1, ease: 'expo.out' }, t5 + 0.05)
    .from('#out .cta', { autoAlpha: 0, y: 30, scale: 0.9, duration: 0.6, ease: 'back.out(1.6)' }, t5 + 0.85)
    .from('#out .url', { autoAlpha: 0, duration: 0.5 }, t5 + 1.15)
    .to('#out .cta', { scale: 1.04, duration: 0.35, yoyo: true, repeat: 1, ease: 'sine.inOut' }, t5 + 1.9);
  if (R.outro.save) tl.from('#out .save', { autoAlpha: 0, x: -30, duration: 0.6 }, t5 + 1.35);
  tl.set({}, {}, duration);
  window.seek = (t) => { tl.seek(Math.min(t, duration), false); };
  window.seek(0);
})();
