// Deterministic frame engine: everything is a pure function of time t (seconds).
// Sections overlap by XF seconds and crossfade. Elements animate via data-attributes:
//   data-in="s" [data-a="up|left|right|pop|fade"]  data-out="s"
//   data-grow="s" data-w="<percent>"        bar grows to width
//   data-type="s" [data-cps="70"]          typewriter (text taken from element)
//   data-count="s" data-to="1184" [data-suf=" B"]  number counter
// The script is the clock: every time is section-local, keyed off the cue sheet.
(function () {
  const XF = 0.35;
  const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
  const ease = x => { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  const back = x => { x = clamp(x); const c = 1.7; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
  const fmt = n => Math.round(n).toLocaleString('en-US');

  const EP = window.EP;
  // Voiceover mode: window.VO (written by vo.py into <edition>/vo/vo.js) maps a
  // section id to {dur, cues, warp}. The section then runs on the take's clock:
  // dur = take length, captions at the spoken times, and every animation time is
  // pulled through `warp` ([[real_s, design_s], ...], piecewise linear) so each
  // visual lands when its line is said. Sections without a take keep design time.
  const VO = window.VO || {};
  EP.sections.forEach(s => {
    s.design = { dur: s.dur, cues: s.cues || [] };
    const v = VO[s.id];
    if (v) { s.dur = v.dur; s.cues = v.cues; s.warp = v.warp; }
  });
  const warpT = (s, lt) => {
    const w = s.warp; if (!w || !w.length) return lt;
    if (lt <= w[0][0]) return w[0][1] + (lt - w[0][0]);
    for (let i = 1; i < w.length; i++) if (lt <= w[i][0]) {
      const [r0, d0] = w[i - 1], [r1, d1] = w[i];
      return d0 + (d1 - d0) * (lt - r0) / Math.max(1e-6, r1 - r0);
    }
    const [rl, dl] = w[w.length - 1]; return dl + (lt - rl);
  };
  let t0 = 0;
  EP.sections.forEach((s, i) => { s.start = t0; t0 += s.dur - (i < EP.sections.length - 1 ? XF : 0); });
  EP.total = t0;

  const root = document.getElementById('root');
  EP.sections.forEach(s => {
    const d = document.createElement('div');
    d.className = 'sec';
    d.innerHTML = (s.q ? `<div class="q">${s.q}</div>` : '') + `<div class="stage">${s.html}</div>`;
    root.appendChild(d);
    s.el = d;
    s.ins = [...d.querySelectorAll('[data-in]')];
    s.grows = [...d.querySelectorAll('[data-grow]')];
    s.types = [...d.querySelectorAll('[data-type]')];
    s.types.forEach(e => { e.dataset.full = e.innerHTML; });
    s.counts = [...d.querySelectorAll('[data-count]')];
  });
  const cap = document.getElementById('cap');

  function typeSlice(html, n) {
    // reveal n visible characters of html, keeping tags intact
    let out = '', vis = 0, i = 0;
    while (i < html.length && vis < n) {
      if (html[i] === '<') { const j = html.indexOf('>', i); out += html.slice(i, j + 1); i = j + 1; continue; }
      if (html[i] === '&') { const j = html.indexOf(';', i); out += html.slice(i, j + 1); i = j + 1; vis++; continue; }
      out += html[i++]; vis++;
    }
    // close any open spans
    const opens = (out.match(/<span/g) || []).length - (out.match(/<\/span>/g) || []).length;
    for (let k = 0; k < opens; k++) out += '</span>';
    return { out, done: i >= html.length };
  }
  const visLen = h => h.replace(/<[^>]+>/g, '').replace(/&[^;]+;/g, 'x').length;

  function drawSection(s, lt) {
    s.ins.forEach(e => {
      const a = +e.dataset.in, kind = e.dataset.a || 'up';
      const k = ease((lt - a) / 0.5);
      let op = k;
      if (e.dataset.out) op *= 1 - ease((lt - +e.dataset.out) / 0.4);
      e.style.opacity = op;
      e.style.visibility = op <= 0.001 ? 'hidden' : 'visible';
      if (kind === 'up') e.style.translate = `0 ${(1 - k) * 40}px`;
      else if (kind === 'left') e.style.translate = `${-(1 - k) * 70}px 0`;
      else if (kind === 'right') e.style.translate = `${(1 - k) * 70}px 0`;
      else if (kind === 'pop') e.style.scale = String(0.4 + 0.6 * back((lt - a) / 0.55));
    });
    s.grows.forEach(e => {
      const k = ease((lt - +e.dataset.grow) / 1.1);
      e.style.width = (+e.dataset.w * k) + '%';
      const v = e.parentElement.querySelector('.val');
      if (v) { v.style.left = `calc(${+e.dataset.w * k}% + 16px)`; v.style.opacity = clamp((lt - +e.dataset.grow - 0.6) / 0.4); }
    });
    s.types.forEach(e => {
      const a = +e.dataset.type, cps = +(e.dataset.cps || 70);
      const n = Math.max(0, Math.floor((lt - a) * cps));
      const full = e.dataset.full;
      if (n >= visLen(full)) { e.innerHTML = full; return; }
      const r = typeSlice(full, n);
      e.innerHTML = r.out + (lt >= a ? '<span class="cursor"></span>' : '');
    });
    s.counts.forEach(e => {
      const k = ease((lt - +e.dataset.count) / 1.2);
      e.textContent = fmt(+e.dataset.to * k) + (e.dataset.suf || '');
    });
    if (s.update) s.update(lt, s.el, { ease, clamp, back });
  }

  function caption(t) {
    // the caption of the most recently started section that has an active cue
    let best = null;
    for (const s of EP.sections) {
      const lt = t - s.start;
      if (lt < 0 || lt > s.dur) continue;
      const cues = s.cues || [];
      for (let i = 0; i < cues.length; i++) {
        const [ct, txt] = cues[i];
        const end = i + 1 < cues.length ? cues[i + 1][0] : s.dur - 0.3;
        if (lt >= ct && lt < end) best = { txt, op: Math.min(clamp((lt - ct) / 0.25), clamp((end - lt) / 0.25)) };
      }
    }
    if (!best || !best.txt) { cap.innerHTML = ''; return; }
    cap.innerHTML = `<span class="box">${best.txt.replace(/\*([^*]+)\*/g, '<em>$1</em>')}</span>`;
    cap.style.opacity = best.op;
  }

  window.render = function (t) {
    EP.sections.forEach((s, i) => {
      const lt = t - s.start;
      if (lt < 0 || lt > s.dur) { s.el.style.display = 'none'; return; }
      s.el.style.display = 'block';
      const fin = i === 0 ? 1 : ease(lt / XF);
      const fout = i === EP.sections.length - 1 ? clamp((s.dur - lt) / 0.8) : ease((s.dur - lt) / XF);
      s.el.style.opacity = Math.min(fin, fout);
      drawSection(s, warpT(s, lt));
    });
    caption(t);
  };
  window.sectionStart = i => EP.sections[i].start;
  window.EP_TOTAL = EP.total;
})();
