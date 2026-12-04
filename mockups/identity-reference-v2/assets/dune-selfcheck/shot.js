// usage: node shot.js <html> <outdir> <tag>  — measures + screenshots every dune site (incl. wrap pattern host) at 1440, DPR 2 and 1
const { chromium } = require('/Users/nadilperera/tools/meta-ads-scraper/node_modules/playwright-core');
const fs = require('fs');
(async () => {
  const [html, out, tag] = process.argv.slice(2);
  const b = await chromium.launch({ channel: 'chrome' });
  const res = {};
  for (const dpr of [2, 1]) {
    const p = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: dpr });
    await p.goto('file://' + html); await p.waitForTimeout(2000);
    const sites = await p.$$eval('use', us => us.filter(u => /^#dune(-art-\d+)?$/.test(u.getAttribute('href')) && !u.closest('pattern')).map(u => {
      const svg = u.ownerSVGElement, r = u.getBoundingClientRect(), s = svg.getBoundingClientRect();
      return { href: u.getAttribute('href'), use: [r.x, r.y + scrollY, r.width, r.height].map(v => +v.toFixed(2)), host: [s.x, s.y + scrollY, s.width, s.height].map(v => +v.toFixed(2)), fill: getComputedStyle(u).fill };
    }));
    // wrap-pattern hosts: any element painted with url(#wrap)
    const wraps = await p.$$eval('[fill="url(#wrap)"], [style*="#wrap"]', es => es.map(e => { const r = (e.ownerSVGElement || e).getBoundingClientRect(); return [r.x, r.y + scrollY, r.width, r.height].map(v => +v.toFixed(2)); }));
    const H = await p.evaluate(() => document.documentElement.scrollHeight);
    const text = await p.evaluate(() => document.body.innerText);
    res[dpr] = { H, sites, wraps };
    fs.writeFileSync(`${out}/${tag}-text.txt`, text);
    const shots = sites.map(s => s.host).concat(wraps);
    for (let i = 0; i < shots.length; i++) {
      let [x, y, w, h] = shots[i]; const pad = 10;
      if (w * h < 1) continue;
      x = Math.max(0, x - pad); w = Math.min(w + 2 * pad, 1440 - x);
      await p.screenshot({ path: `${out}/${tag}-${String(i).padStart(2, '0')}-${dpr}x.png`, fullPage: true, clip: { x, y: Math.max(0, y - pad), width: w, height: h + 2 * pad } });
    }
    if (dpr === 2) await p.screenshot({ path: `${out}/${tag}-full-1x-page.png`, fullPage: true, scale: 'css' });
    await p.close();
  }
  fs.writeFileSync(`${out}/${tag}-measure.json`, JSON.stringify(res, null, 1));
  await b.close();
})();
