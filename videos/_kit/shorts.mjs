// Vertical shorts with an intro card.
// Usage: node shorts.mjs <spec.json>
// spec = { video, outDir, series, cta?, introSec? (default 4), parts: [
//          { n, of, title, hook, from, to } ] }        (from/to = seconds in `video`)
// Each short: animated intro card (Part N, series, hook, title) → crossfade →
// the segment in a vertical frame (blurred fill, cropped 16:9 band, top/bottom bands).
import { createRequire } from 'node:module';
import { spawn, spawnSync } from 'node:child_process';
import { mkdirSync, readFileSync, renameSync, rmSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const { chromium } = createRequire(import.meta.url)('playwright');

const kit = path.dirname(fileURLToPath(import.meta.url));
const specPath = path.resolve(process.argv[2]);
const spec = JSON.parse(readFileSync(specPath, 'utf8'));
const base = path.dirname(specPath);
const video = path.resolve(base, spec.video), outDir = path.resolve(base, spec.outDir);
const introSec = spec.introSec || 4, fps = 30, XF = 0.35;
mkdirSync(outDir, { recursive: true });
// Keep the source's audio (voiceover) when it has a stream; silent otherwise.
const hasAudio = spawnSync('ffprobe', ['-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', video],
  { encoding: 'utf8' }).stdout.trim() !== '';

const run = (args) => new Promise((res, rej) => {
  const p = spawn('ffmpeg', ['-y', '-loglevel', 'error', ...args], { stdio: ['pipe', 'inherit', 'inherit'] });
  p.on('close', c => c === 0 ? res() : rej(new Error('ffmpeg ' + c)));
});

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
const errors = []; page.on('pageerror', e => errors.push(String(e)));

for (const p of spec.parts) {
  const tag = `part${String(p.n).padStart(2, '0')}`;
  const tmp = path.join(outDir, `.${tag}`); mkdirSync(tmp, { recursive: true });
  const params = { ...p, series: spec.series, cta: spec.cta };

  // 1) intro card frames -> intro.mp4
  await page.goto('file://' + path.join(kit, 'short-card.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(q => setCard(q), params);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(fps), path.join(tmp, 'intro.mp4')], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < Math.round((introSec + XF) * fps); f++) {
    await page.evaluate(t => render(t), f / fps);
    const buf = await page.screenshot({ type: 'jpeg', quality: 93 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));

  // 2) transparent overlay bands
  await page.goto('file://' + path.join(kit, 'short-card.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.evaluate(q => setCard({ ...q, mode: 'overlay' }), params);
  await page.screenshot({ path: path.join(tmp, 'overlay.png'), omitBackground: true });

  // 3) segment in vertical frame, 4) intro + segment with crossfade; audio = source's, after the intro
  const dur = p.to - p.from;
  const ms = Math.round(introSec * 1000);
  const aud = hasAudio
    ? `;[0:a]aresample=48000,afade=t=in:d=0.15,afade=t=out:st=${(dur - 0.4).toFixed(2)}:d=0.4,adelay=${ms}|${ms},apad[aout]`
    : '';
  const out = path.join(outDir, `${tag}.mp4`);
  await run(['-ss', String(p.from), '-t', String(dur), '-i', video, '-i', path.join(tmp, 'overlay.png'), '-i', path.join(tmp, 'intro.mp4'),
    '-f', 'lavfi', '-t', String(introSec + dur), '-i', 'anullsrc=r=48000:cl=stereo',
    '-filter_complex',
    `[0:v]fps=${fps},split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=30:2,eq=brightness=-0.2[bg];` +
    `[b]crop=1700:1080:110:0,scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2[v0];[v0][1:v]overlay=0:0,setsar=1[seg];` +
    `[2:v]fps=${fps},setsar=1[intro];[intro][seg]xfade=transition=fade:duration=${XF}:offset=${introSec},format=yuv420p[v]` + aud,
    '-map', '[v]', '-map', hasAudio ? '[aout]' : '3:a', '-t', String(introSec + dur), '-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-c:a', 'aac', '-b:a', hasAudio ? '128k' : '64k',
    '-shortest', '-movflags', '+faststart', out + '.tmp.mp4']);
  renameSync(out + '.tmp.mp4', out);
  rmSync(tmp, { recursive: true, force: true });
  console.log(`${tag}: ${(introSec + dur).toFixed(1)} s -> ${path.relative(process.cwd(), out)}`);
}
await browser.close();
if (errors.length) { console.error('PAGE ERRORS:\n' + errors.join('\n')); process.exit(2); }
