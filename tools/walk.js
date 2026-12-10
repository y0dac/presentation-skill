// Walk the whole deck with the keyboard (real transitions), forward then back, and report JS errors.
// usage: node walk.js "/abs/deck.html" [midShotDir]   -> also saves a mid-transition shot of every slide if a dir is given
const PW = process.env.PW || 'playwright-core';
const { chromium } = require(PW);
const [,, file, dir] = process.argv;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('file://' + file); await p.waitForTimeout(1500);
  const N = await p.evaluate(() => document.querySelectorAll('.slide').length);
  for (let i = 1; i < N; i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(800);
    if (dir) await p.screenshot({ path: `${dir}/mid${String(i + 1).padStart(2, '0')}.png` }); }
  for (let i = 1; i < N; i++) { await p.keyboard.press('ArrowLeft'); await p.waitForTimeout(250); }
  const cur = await p.evaluate(() => window.__deck.cur);
  console.log(errs.join('\n') || `walk ok: ${N} slides, back at ${cur + 1}`); await b.close();
})();
