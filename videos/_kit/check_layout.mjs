// Layout gate for an edition page. Renders every section every `step` seconds and
// fails on: page/console errors, blocks off-screen, visible blocks overlapping,
// text overflowing its card, captions over 2 lines or colliding with a block.
//
//   PAGE=videos/<edition>/index.html node videos/_kit/check_layout.mjs [step=1]
// Prints one JSON object {ok, checked, problems:[...]}; exit 1 when problems exist.
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import path from 'node:path';

const pagePath = path.resolve(process.env.PAGE || 'index.html');
const step = Number(process.argv[2] || 1);

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
const errors = [];
page.on('pageerror', e => errors.push(String(e)));
page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
await page.goto('file://' + pagePath);
await page.evaluate(() => document.fonts.ready);

const result = await page.evaluate((step) => {
  const problems = [];
  const seen = new Set();
  const add = (key, msg) => { if (!seen.has(key)) { seen.add(key); problems.push(msg); } };
  const XF = 0.35;
  const effOp = (el, stop) => { let o = 1; for (let e = el; e && e !== stop; e = e.parentElement) o *= +getComputedStyle(e).opacity; return o; };
  const rect = el => { const r = el.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height }; };
  const union = rs => { const x = Math.min(...rs.map(r => r.x)), y = Math.min(...rs.map(r => r.y));
    return { x, y, w: Math.max(...rs.map(r => r.x + r.w)) - x, h: Math.max(...rs.map(r => r.y + r.h)) - y }; };
  const overlap = (a, b, pad = 4) => a.x + pad < b.x + b.w && b.x + pad < a.x + a.w && a.y + pad < b.y + b.h && b.y + pad < a.y + a.h;
  const name = el => (el.innerText || '').replace(/\s+/g, ' ').trim().slice(0, 40);
  let checked = 0;

  EP.sections.forEach(s => {
    // story-local sample times: every `step` s, plus just after every element's entry
    const ts = new Set();
    for (let t = XF + 0.05; t < s.dur - XF; t += step) ts.add(+t.toFixed(2));
    s.ins.forEach(e => { const t = +e.dataset.in + 1.2; if (t < s.dur - XF) ts.add(t); });
    [...ts].sort((a, b) => a - b).forEach(lt => {
      render(s.start + lt); checked++;
      const stage = s.el.querySelector('.stage');
      const blocks = [];
      [...stage.children].forEach(b => {
        const own = effOp(b, s.el) / Math.max(+getComputedStyle(s.el).opacity, 1e-6);
        const kids = [...b.querySelectorAll('[data-in]')];
        if (kids.length && !b.hasAttribute('data-in')) {
          const vis = kids.filter(k => effOp(k, s.el) / Math.max(+getComputedStyle(s.el).opacity, 1e-6) > 0.3);
          if (vis.length && own > 0.3) blocks.push({ el: b, r: union(vis.map(rect)), parts: vis });
        } else if (own > 0.3) blocks.push({ el: b, r: rect(b), parts: [b] });
      });
      blocks.forEach(b => {
        const r = b.r;
        if (r.x < -2 || r.y < -2 || r.x + r.w > 1922 || r.y + r.h > 1082)
          add(`off|${s.id}|${name(b.el)}`, `${s.id} @${lt}s: block off-screen: "${name(b.el)}"`);
        b.parts.forEach(p => [p, ...p.querySelectorAll('.card')].filter(c => c.classList.contains('card')).forEach(c => {
          if (c.scrollHeight > c.clientHeight + 2 || c.scrollWidth > c.clientWidth + 2)
            add(`ovf|${s.id}|${name(c)}`, `${s.id} @${lt}s: text overflows its box (${c.scrollWidth}x${c.scrollHeight} in ${c.clientWidth}x${c.clientHeight}): "${name(c)}"`);
        }));
      });
      for (let i = 0; i < blocks.length; i++) for (let j = i + 1; j < blocks.length; j++)
        if (overlap(blocks[i].r, blocks[j].r, -10))   // blocks need a 10 px gap
          add(`ov|${s.id}|${name(blocks[i].el)}|${name(blocks[j].el)}`,
            `${s.id} @${lt}s: overlap or <10 px gap: "${name(blocks[i].el)}" and "${name(blocks[j].el)}"`);
      const box = document.querySelector('#cap .box');
      if (box && +getComputedStyle(document.getElementById('cap')).opacity > 0.5) {
        const cr = rect(box), fs = parseFloat(getComputedStyle(box).fontSize), lh = parseFloat(getComputedStyle(box).lineHeight) || fs * 1.25;
        if (cr.h > lh * 2.5 + 30) add(`cap3|${box.innerText}`, `${s.id} @${lt}s: caption runs past 2 lines: "${box.innerText.slice(0, 60)}"`);
        blocks.forEach(b => { if (overlap(cr, b.r)) add(`capov|${s.id}|${name(b.el)}`, `${s.id} @${lt}s: caption covers "${name(b.el)}"`); });
      }
    });
  });
  return { checked, problems };
}, step);

await browser.close();
const problems = [...errors.map(e => 'page error: ' + e), ...result.problems];
console.log(JSON.stringify({ ok: problems.length === 0, checked: result.checked, problems }, null, 1));
process.exit(problems.length ? 1 : 0);
