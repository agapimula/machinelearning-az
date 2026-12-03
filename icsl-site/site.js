(() => {
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;

  // entrance: letterbox opens, title lines rise, the rest fades up (once)
  requestAnimationFrame(() => requestAnimationFrame(() => root.classList.add('is-ready')));

  // hero reel: crossfade with a slow push-in, every 6 s, pausable
  const reel = document.querySelector('[data-reel]');
  const frames = reel ? [...reel.querySelectorAll('.frame')] : [];
  const index = [...document.querySelectorAll('.reel__index li')];
  const pauseBtn = document.querySelector('[data-pause]');
  let cur = 0, timer = null, paused = reduce;
  const show = (n) => {
    frames[cur].classList.remove('is-on'); index[cur] && index[cur].classList.remove('is-on');
    cur = n; frames[cur].classList.add('is-on');
    if (index[cur]) { index[cur].classList.remove('is-on'); void index[cur].offsetWidth; index[cur].classList.add('is-on'); }
  };
  const start = () => { stop(); if (!paused && frames.length > 1) timer = setInterval(() => show((cur + 1) % frames.length), 6000); };
  const stop = () => { clearInterval(timer); timer = null; };
  const setPaused = (p) => {
    paused = p; root.classList.toggle('is-paused', p);
    if (pauseBtn) { pauseBtn.setAttribute('aria-pressed', p); pauseBtn.textContent = p ? 'Play motion' : 'Pause motion'; }
    p ? stop() : start();
  };
  if (pauseBtn) pauseBtn.addEventListener('click', () => setPaused(!paused));
  document.addEventListener('visibilitychange', () => (document.hidden ? stop() : start()));
  setPaused(reduce);

  // timecode at 24 fps, from page load
  const tc = document.querySelector('[data-tc]');
  if (tc) {
    const t0 = performance.now(); const pad = (n) => String(n).padStart(2, '0');
    const tick = (now) => {
      if (!paused) {
        const f = Math.floor((now - t0) / (1000 / 24));
        tc.textContent = `${pad(Math.floor(f / 86400) % 24)}:${pad(Math.floor(f / 1440) % 60)}:${pad(Math.floor(f / 24) % 60)}:${pad(f % 24)}`;
      }
      requestAnimationFrame(tick);
    };
    if (!reduce) requestAnimationFrame(tick);
  }

  // scroll reveals, once
  const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px' });
  document.querySelectorAll('.reveal, .reveal-clip').forEach((el, i) => {
    if (el.closest('.svc')) el.style.setProperty('--d', `${(i % 6) * 60}ms`);
    io.observe(el);
  });

  // services: the hovered row's frame follows the cursor, eased
  const float = document.querySelector('[data-float]');
  if (float && finePointer && !reduce) {
    const img = float.querySelector('img'); let x = 0, y = 0, tx = 0, ty = 0, raf = null;
    const loop = () => { x += (tx - x) * 0.16; y += (ty - y) * 0.16; float.style.transform = `translate3d(${x}px, ${y}px, 0) translate(-50%, -50%) rotate(${(tx - x) * 0.02}deg)`; raf = Math.abs(tx - x) + Math.abs(ty - y) > 0.3 ? requestAnimationFrame(loop) : null; };
    document.querySelectorAll('[data-svc] a').forEach((a) => {
      a.addEventListener('pointerenter', (e) => { img.src = a.dataset.img; if (!float.classList.contains('is-on')) { x = tx = e.clientX; y = ty = e.clientY; } float.classList.add('is-on'); });
      a.addEventListener('pointermove', (e) => { tx = e.clientX; ty = e.clientY; if (!raf) raf = requestAnimationFrame(loop); });
      a.addEventListener('pointerleave', () => float.classList.remove('is-on'));
    });
  }

  // studio: the sticky picture follows the room in view
  const roomFrames = [...document.querySelectorAll('.studio__frame')];
  const roomNo = document.querySelector('[data-room-no]');
  const steps = [...document.querySelectorAll('[data-room-step]')];
  const so = new IntersectionObserver((es) => es.forEach((e) => {
    if (!e.isIntersecting) return;
    const n = +e.target.dataset.roomStep;
    steps.forEach((s) => s.classList.toggle('is-on', s === e.target));
    roomFrames.forEach((f, i) => f.classList.toggle('is-on', i === n));
    if (roomNo) roomNo.textContent = String(n + 1).padStart(2, '0');
  }), { rootMargin: '-45% 0px -45% 0px' });
  steps.forEach((s) => so.observe(s));

  // Iqaluit: a gentle parallax on the aerial photograph
  const par = document.querySelector('[data-parallax]');
  if (par && !reduce) {
    let ticking = false;
    const update = () => { const r = par.parentElement.getBoundingClientRect(); const p = (r.top + r.height / 2 - innerHeight / 2) / innerHeight; par.style.transform = `translate3d(0, ${p * -8}%, 0)`; ticking = false; };
    addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  // nav: solid after the hero starts to scroll, tucks away going down, returns going up
  const nav = document.querySelector('[data-nav]'); let lastY = scrollY;
  addEventListener('scroll', () => {
    const y = scrollY; nav.classList.toggle('is-solid', y > 40);
    nav.classList.toggle('is-hidden', y > lastY && y > 400 && !sheet.classList.contains('is-open'));
    lastY = y;
  }, { passive: true });

  // phone menu
  const toggle = document.querySelector('.nav__toggle'), sheet = document.getElementById('sheet');
  const setMenu = (o) => { sheet.classList.toggle('is-open', o); toggle.setAttribute('aria-expanded', o); document.body.style.overflow = o ? 'hidden' : ''; };
  toggle.addEventListener('click', () => setMenu(!sheet.classList.contains('is-open')));
  sheet.addEventListener('click', (e) => { if (e.target.closest('a')) setMenu(false); });
  addEventListener('keydown', (e) => { if (e.key === 'Escape') setMenu(false); });

  // FAQ: animate open and close (grid rows), one open at a time
  document.querySelectorAll('.qa').forEach((d) => {
    const body = d.querySelector('.qa__body'), summary = d.querySelector('summary');
    summary.addEventListener('click', (e) => {
      if (reduce) return;
      e.preventDefault();
      if (d.open) {
        body.animate([{ gridTemplateRows: '1fr', opacity: 1 }, { gridTemplateRows: '0fr', opacity: 0 }], { duration: 260, easing: 'cubic-bezier(0.23, 1, 0.32, 1)' }).onfinish = () => { d.open = false; };
      } else {
        d.open = true;
        body.animate([{ gridTemplateRows: '0fr', opacity: 0 }, { gridTemplateRows: '1fr', opacity: 1 }], { duration: 320, easing: 'cubic-bezier(0.23, 1, 0.32, 1)' });
      }
    });
  });

  // booking form: checks, then posts once an endpoint is set
  document.querySelectorAll('form[data-endpoint]').forEach((form) => {
    const help = form.querySelector('[aria-live]');
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      form.querySelectorAll('[aria-invalid]').forEach((f) => f.removeAttribute('aria-invalid'));
      const bad = [...form.querySelectorAll('[required]')].find((f) => !f.checkValidity());
      if (bad) { bad.setAttribute('aria-invalid', 'true'); bad.setAttribute('aria-describedby', help.id); help.textContent = bad.type === 'email' ? 'That email looks incomplete. Write it as name@example.com.' : 'Please add your name.'; bad.focus(); return; }
      if (!form.dataset.endpoint) { help.textContent = 'Nothing was sent: this form is not connected yet.'; return; }
      fetch(form.dataset.endpoint, { method: 'POST', body: new FormData(form) })
        .then((r) => { help.textContent = r.ok ? 'Thanks. Your booking request is in.' : 'That did not go through. Try again in a minute.'; })
        .catch(() => { help.textContent = 'That did not go through. Try again in a minute.'; });
    });
  });
})();
