gsap.registerPlugin(DrawSVGPlugin, SplitText);
(() => {
const stage = document.getElementById('stage'), slides = [...stage.querySelectorAll('.slide')], N = slides.length;
const wipe = document.getElementById('wipe'), foot = document.getElementById('foot'), prog = document.querySelector('#prog i');
const fsBtn = document.getElementById('fs'), notes = document.getElementById('notes'), timer = document.getElementById('timer');
let cur = -1, ctx = null, trans = null;

function fit() {
  const k = Math.min(innerWidth / 1920, innerHeight / 1080);
  stage.style.transform = `translate(${(innerWidth - 1920 * k) / 2}px,${(innerHeight - 1080 * k) / 2}px) scale(${k})`;
}
addEventListener('resize', fit); fit();

const q = (s, sel) => s.querySelector(sel), qa = (s, sel) => [...s.querySelectorAll(sel)];
const BIL = '#E5573F';

// ---------------------------------------------------------------- generic entrances: data-fx + data-at
const FX = {
  up: (tl, el, at) => tl.from(el, { y: 44, opacity: 0, duration: .75, ease: 'power3.out' }, at),
  fade: (tl, el, at) => tl.from(el, { opacity: 0, duration: .8, ease: 'none' }, at),
  pop: (tl, el, at) => tl.from(el, { scale: 0, opacity: 0, transformOrigin: '50% 50%', duration: .55, ease: 'back.out(2.2)' }, at),
  kids: (tl, el, at) => tl.from(el.children, { y: 40, opacity: 0, duration: .7, ease: 'power3.out', stagger: +(el.dataset.st || .12) }, at),
  kidsl: (tl, el, at) => tl.from(el.children, { x: 50, opacity: 0, duration: .7, ease: 'power3.out', stagger: +(el.dataset.st || .14) }, at),
};
function generic(s, tl) {
  const t = q(s, '.ttl,.final');
  if (t) { const big = t.classList.contains('big') || t.classList.contains('final');
    const st = SplitText.create(t, { type: big ? 'lines' : 'words', mask: big ? 'lines' : 'words' });
    tl.from(big ? st.lines : st.words, { yPercent: 115, duration: .95, stagger: .07, ease: 'expo.out' }, 0); }
  if (q(s, '.mast')) tl.from(q(s, '.mast'), { scaleX: 0, transformOrigin: '0 0', duration: .9, ease: 'power3.inOut' }, 0);
  if (q(s, '.sec')) tl.from(q(s, '.sec'), { opacity: 0, duration: .6 }, .3);
  let auto = .35;
  qa(s, '[data-fx]').forEach(el => {
    const at = el.dataset.at !== undefined ? +el.dataset.at : (auto += .14);
    el.dataset.fx.split(' ').forEach(f => FX[f] && FX[f](tl, el, at));
    // code panels type in line by line once their card lands
    qa(el, '.ln').forEach((ln, i) => tl.from(ln, { opacity: 0, x: -16, duration: .35, ease: 'power2.out' }, at + .35 + i * .09));
  });
  packets(s, tl);
}

// ---------------------------------------------------------------- packets: <g class="pk" data-lane> loop along <path id=lane>
function packets(s, tl) {
  qa(s, '.lane,.track,.road').forEach(l => tl.from(l, { drawSVG: '0%', duration: .9, ease: 'power2.inOut' }, +(l.dataset.at || .5)));
  qa(s, '.pk').forEach(p => {
    const path = s.querySelector('#' + p.dataset.lane); if (!path) return;
    const L = path.getTotalLength(), d = +p.dataset.d, n = +p.dataset.n, k = +p.dataset.k, at = +p.dataset.at;
    const bad = p.dataset.bad === '1', stopAt = bad ? [.2, .41, .62, .82][k % 4] : 1;
    const o = { t: 0 };
    const place = () => { const pt = path.getPointAtLength(o.t * L); p.setAttribute('transform', `translate(${pt.x} ${pt.y})`); };
    const loop = gsap.timeline({ repeat: -1, delay: at + k * d / n, paused: false });
    loop.set(o, { t: 0, onComplete: place }).set(p, { opacity: 0, x: 0, y: 0, rotation: 0 })
      .to(p, { opacity: 1, duration: d * .08 }, 0)
      .to(o, { t: stopAt, duration: d * stopAt, ease: 'none', onUpdate: place }, 0);
    if (bad) loop.to(p, { x: 70, y: 30, rotation: 70, opacity: 0, duration: .6, ease: 'power2.in' }, d * stopAt).to({}, { duration: d * (1 - stopAt) });
    else loop.to(p, { opacity: 0, duration: d * .08 }, d * .92);
    place();
  });
}

const count = (tl, el, at, dur = 1.3) => {
  const to = +el.dataset.to, dec = +(el.dataset.dec || 0), o = { v: +(el.dataset.from || 0) };
  const f = v => dec ? v.toFixed(dec) : Math.round(v).toLocaleString('en-US');
  el.textContent = f(o.v);
  tl.to(o, { v: to, duration: dur, ease: 'power2.out', onUpdate: () => el.textContent = f(o.v) }, at);
};

// ---------------------------------------------------------------- per-slide scenes
const SCENE = {
  // Examples. A scene = the slide's own story told with motion, added on top of generic() entrances.
  motif(s, tl) {
    tl.from(qa(s, '.motif .src'), { scale: 0, transformOrigin: '50% 50%', duration: .5, stagger: .1, ease: 'back.out(2.5)' }, .4);
    tl.from(q(s, '.motif .hub'), { scale: .5, opacity: 0, transformOrigin: '50% 50%', duration: .7, ease: 'back.out(2)' }, .8);
    gsap.to(q(s, '.motif .hub circle:last-child'), { attr: { r: 62 }, duration: 1.4, yoyo: true, repeat: -1, ease: 'sine.inOut', delay: 2 });
  },
  divider(s, tl) {
    tl.from(q(s, '.num'), { yPercent: 30, opacity: 0, duration: 1.1, ease: 'expo.out' }, 0);
    const st = SplitText.create(q(s, '.dname'), { type: 'words', mask: 'words' });
    tl.from(st.words, { yPercent: 115, duration: .9, stagger: .1, ease: 'expo.out' }, .2);
  },
  // more patterns from past decks (copy the idea, not the selectors):
  //  - count-up numbers:          count(tl, el, at)  with data-to / data-dec / data-from
  //  - bars grow:                 tl.from(bars, { scaleY: 0, transformOrigin: '50% 100%', stagger: .08 })
  //  - lines draw:                tl.from(paths, { drawSVG: '0%' })
  //  - strike + replace (before/after rows): CSS var --s on ::after, tl.to(el, { '--s': 1 })
  //  - rejected packet:           data-bad="1" on a .pk stops partway and falls off
  //  - idle loops: small and slow (yoyo sine, 1-3 s). Nothing should orbit or drift off its anchor.
};

// ---------------------------------------------------------------- navigation: a circle in the next slide's colour opens
function show(i) {
  const s = slides[i]; s.style.display = 'block';
  foot.classList.toggle('dark', s.classList.contains('divider'));
  ctx = gsap.context(() => {
    const tl = gsap.timeline();
    generic(s, tl);
    (s.dataset.scene || '').split(' ').filter(Boolean).forEach(k => SCENE[k] && SCENE[k](s, tl));
  }, s);
}
function hide(i) { if (ctx) { ctx.revert(); ctx = null; } if (i >= 0) slides[i].style.display = 'none'; }
function origin(s) { return { x: +(s.dataset.ox || 1800), y: +(s.dataset.oy || 980) }; }
function go(n, instant) {
  n = Math.max(0, Math.min(N - 1, n));
  if (trans) { trans.progress(1); trans = null; }
  if (n === cur) return;
  const prev = cur; cur = n;
  const s = slides[n];
  foot.querySelector('.spk').textContent = s.dataset.speaker;
  foot.querySelector('.num').textContent = `${String(n + 1).padStart(2, '0')} / ${N}`;
  prog.style.width = `${(n + 1) / N * 100}%`;
  history.replaceState(null, '', '#' + (n + 1));
  renderNotes();
  if (instant || prev < 0) { hide(prev); show(n); return; }
  const a = origin(slides[prev]), b = origin(s), acc = s.dataset.accent;
  const m = r => `radial-gradient(circle at ${b.x}px ${b.y}px, transparent ${r}px, #000 ${r + 1}px)`;
  const st = { r: 0 };
  trans = gsap.timeline({ onComplete: () => { trans = null; } });
  trans.set(wipe, { display: 'block', backgroundColor: acc, clipPath: `circle(0px at ${a.x}px ${a.y}px)`, maskImage: 'none', webkitMaskImage: 'none' })
    .to(wipe, { clipPath: `circle(2300px at ${a.x}px ${a.y}px)`, duration: .5, ease: 'power2.in' })
    .call(() => { hide(prev); show(n); })
    .set(wipe, { clipPath: 'none', maskImage: m(0), webkitMaskImage: m(0) })
    .to(st, { r: 2300, duration: .6, ease: 'power2.out', onUpdate: () => { wipe.style.maskImage = wipe.style.webkitMaskImage = m(st.r); } })
    .set(wipe, { display: 'none' });
}
const next = () => go(cur + 1), prev = () => go(cur - 1);
addEventListener('keydown', e => {
  if (['ArrowRight', 'PageDown', ' ', 'Enter'].includes(e.key)) { e.preventDefault(); next(); }
  else if (['ArrowLeft', 'PageUp', 'Backspace'].includes(e.key)) { e.preventDefault(); prev(); }
  else if (e.key === 'Home') go(0); else if (e.key === 'End') go(N - 1);
  else if (e.key === 'f' || e.key === 'F') toggleFs();
  else if (e.key === 'n' || e.key === 'N') { notes.style.display = notes.style.display === 'block' ? 'none' : 'block'; renderNotes(); }
  else if (e.key === 't' || e.key === 'T') toggleTimer();
  else if (e.key === 'r' || e.key === 'R') { const c = cur; hide(c); show(c); }
});
addEventListener('click', e => { if (e.target.closest('#fs,#notes,#timer')) return; next(); });
addEventListener('contextmenu', e => { e.preventDefault(); prev(); });

function toggleFs() { if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen().catch(() => {}); }
fsBtn.addEventListener('click', e => { e.stopPropagation(); toggleFs(); });
let fsT; const wake = () => { fsBtn.classList.remove('hide'); clearTimeout(fsT); fsT = setTimeout(() => fsBtn.classList.add('hide'), 3000); };
addEventListener('mousemove', wake); wake();
document.addEventListener('fullscreenchange', () => setTimeout(fit, 50));
setTimeout(() => { const h = document.getElementById('help'); if (h) h.style.opacity = 0; }, 5000);

function renderNotes() {
  if (notes.style.display !== 'block') return;
  const s = slides[cur], t = s.dataset.time ? ` · ${s.dataset.time}` : '';
  notes.querySelector('.body').innerHTML = `<p><b>Slide ${cur + 1} · ${s.dataset.speaker}${t}</b></p>` + (NOTES[cur + 1] || '');
}
let t0 = null, tInt = null;
function toggleTimer() {
  if (timer.style.display === 'block') { timer.style.display = 'none'; clearInterval(tInt); return; }
  timer.style.display = 'block'; t0 = t0 || Date.now();
  const tick = () => { const s = Math.floor((Date.now() - t0) / 1000); timer.textContent = `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`; timer.style.background = s > 900 ? BIL : '#0F1729'; };
  tick(); tInt = setInterval(tick, 500);
}

Promise.all(['76px "Fraunces"', 'italic 76px "Fraunces"', '20px "Figtree"', '700 20px "Figtree"', '20px "DM Mono"'].map(f => document.fonts.load(f)))
  .then(() => document.fonts.ready).then(() => go((parseInt(location.hash.slice(1)) || 1) - 1, true));
window.__deck = { go, get cur() { return cur; } };
})();
