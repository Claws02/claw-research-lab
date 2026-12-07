// Usage:
//   node render.mjs stills <out_dir> <t1,t2,...>          global times (s) -> PNGs
//   node render.mjs video <out.mp4> [from_s] [to_s] [fps]  frame range -> H.264
//   node render.mjs info                                   prints section starts and total
//   node render.mjs meta                                   page title + edition window as JSON
//   node render.mjs design                                 design sections + cues as JSON (for vo.py)
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import { spawn } from 'node:child_process';
import { mkdirSync } from 'node:fs';
import path from 'node:path';

// Page to render: $PAGE, else ./index.html in the current directory.
const pagePath = path.resolve(process.env.PAGE || 'index.html');
const [mode, out, a3, a4, a5] = process.argv.slice(2);

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
const errors = [];
page.on('pageerror', e => errors.push(String(e)));
page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
await page.goto('file://' + pagePath);
await page.evaluate(() => document.fonts.ready);
const total = await page.evaluate(() => EP_TOTAL);

if (mode === 'info') {
  const starts = await page.evaluate(() => EP.sections.map(s => [s.id, +s.start.toFixed(2), s.dur]));
  console.log(JSON.stringify({ total, starts }));
} else if (mode === 'meta') {
  console.log(JSON.stringify(await page.evaluate(() => ({ title: document.title, window: (window.EDITION && window.EDITION.window) || '' }))));
} else if (mode === 'design') {
  // design-time sections + caption cues (ignores any voiceover), for vo.py
  const secs = await page.evaluate(() => EP.sections.map(s => ({ id: s.id, label: s.short || ({ cold: 'Cold open', outro: 'Outro', verdict: 'Verdict' })[s.id] || String(s.q || s.id).replace(/<[^>]+>/g, ''), dur: s.design.dur,
    cues: s.design.cues.map(([t, x]) => [t, String(x).replace(/<[^>]+>/g, '')]) })));
  console.log(JSON.stringify(secs));
} else if (mode === 'stills') {
  mkdirSync(out, { recursive: true });
  for (const t of a3.split(',').map(Number)) {
    await page.evaluate(t => render(t), t);
    await page.screenshot({ path: path.join(out, `t${t.toFixed(2).padStart(7, '0')}.png`) });
  }
} else if (mode === 'video') {
  const fps = +(a5 || 30), from = +(a3 || 0), to = Math.min(+(a4 || total), total);
  const f0 = Math.round(from * fps), f1 = Math.round(to * fps);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), out + '.part.mp4'], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = f0; f < f1; f++) {
    await page.evaluate(t => render(t), f / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if ((f - f0) % 300 === 0) console.error(`${path.basename(out)} ${f - f0}/${f1 - f0}`);
  }
  ff.stdin.end();
  const code = await new Promise(r => ff.on('close', r));
  if (code !== 0) { console.error('ffmpeg failed', code); process.exit(1); }
  const { renameSync } = await import('node:fs');
  renameSync(out + '.part.mp4', out);   // write temp, rename on success
}
if (errors.length) { console.error('PAGE ERRORS:\n' + errors.join('\n')); process.exitCode = 2; }
await browser.close();
