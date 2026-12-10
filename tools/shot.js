// Screenshot chosen slides of a deck at 1920x1080 after their entrance finishes.
// usage: node shot.js "/abs/deck.html" outdir 1,2,5 [waitMs=4500]
// Needs playwright-core. If the require path below is gone, run: npx -y playwright-core --version  (then fix the path)
const PW = process.env.PW || 'playwright-core';
const { chromium } = require(PW);
const [,, file, outdir, list, wait] = process.argv;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const errs = []; p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await p.goto('file://' + file); await p.waitForTimeout(1500);
  for (const n of list.split(',')) {
    await p.evaluate(n => window.__deck.go(n - 1, true), +n); await p.waitForTimeout(+(wait || 4500));
    await p.screenshot({ path: `${outdir}/s${String(n).padStart(2, '0')}.png` });
  }
  console.log(errs.join('\n') || 'no errors'); await b.close();
})();
