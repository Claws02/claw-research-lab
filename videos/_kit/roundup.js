// Daily roundup template: turns window.EDITION (from the edition's stories.js)
// into window.EP for engine.js. One story = one section, about 60 s by default;
// give a story a bigger `dur` if it needs more time. Every time in a story is
// story-local seconds and keyed to its cue sheet.
//
// EDITION = {
//   series: "What's new in tech", window: "THE WEEKEND · FRI DEC 4 – MON DEC 7",
//   windowSay: "...caption naming the window...", outroNote: "...",
//   stories: [{ short, cat, color: amber|sky|coral|mint, date, label, source,
//     headline, dur, stats:[{big, small, t, color?}], why:{t,text}, watch:{t,text},
//     quote:{t,text,who}, cues:[[t,'caption with *highlight*'],...], hook }]
// }
(function () {
  const E = window.EDITION;
  const L = { amber: 'A', sky: 'S', coral: 'C', mint: 'M' };
  const n = E.stories.length;

  const cold = {
    id: 'cold', dur: 5 + 1.3 * n + 3.5, q: '',
    html: `
    <div class="abs" style="left:0;top:-90px;width:1680px;text-align:center" data-in="0.2" data-a="pop">
      <div style="font-size:104px;font-weight:700;letter-spacing:-2px">${E.series.toUpperCase()}</div>
      <div class="chip bA mono" style="margin-top:14px;font-size:30px;color:var(--amber)">${E.window}</div>
    </div>
    <div class="abs" style="left:250px;top:190px;width:1180px">
      ${E.stories.map((s, i) => `
        <div style="display:flex;align-items:center;gap:22px;margin:0 0 14px" data-in="${3 + i * 1.3}" data-a="left">
          <span class="mono xs" style="width:44px;color:var(--${s.color})">${String(i + 1).padStart(2, '0')}</span>
          <span class="chip b${L[s.color]} xs" style="width:230px;text-align:center;color:var(--${s.color})">${s.cat}</span>
          <span class="mid">${s.short}</span></div>`).join('')}
    </div>`,
    cues: [[0.4, E.windowSay], [3.2, `${n} stories. Here's what happened.`]],
  };

  const stories = E.stories.map((s, i) => {
    const c = s.color, CL = L[c];
    const statsOut = s.quote ? `data-in="0" data-a="fade" data-out="${s.quote.t - 0.3}"` : "";
    return {
      id: 's' + (i + 1), dur: s.dur || 60, q: '', hook: s.hook, short: s.short,
      html: `
      <div class="abs" style="left:0;top:-115px;width:1680px;display:flex;align-items:center;gap:18px" data-in="0.1" data-a="fade">
        <span class="chip b${CL}" style="font-size:24px;color:var(--${c});letter-spacing:2px">STORY ${i + 1} OF ${n} · ${s.cat}</span>
        <span class="xs dim mono">${s.date}</span></div>
      <div class="abs" style="left:0;top:-48px;width:1680px;font-size:60px;font-weight:700;line-height:1.08;letter-spacing:-.5px" data-in="0.4">${s.headline}</div>
      <div class="abs" style="left:0;top:150px;width:1680px;display:flex;gap:28px" ${statsOut}>
        ${(s.stats || []).map(st => `
          <div class="card b${L[st.color || c]}" style="flex:1;padding:22px 28px" data-in="${st.t}" data-a="pop">
            <div style="font-size:70px;font-weight:700;line-height:1;color:var(--${st.color || c})">${st.big}</div>
            <div class="sm mute" style="margin-top:10px">${st.small}</div></div>`).join('')}
      </div>
      ${s.quote ? `<div class="abs card" style="left:120px;top:150px;width:1440px;border-color:var(--line)" data-in="${s.quote.t}">
        <div class="xs dim" style="letter-spacing:3px">PEOPLE ARE SAYING · COMMUNITY, NOT VERIFIED</div>
        <div class="mid" style="margin-top:10px">"${s.quote.text}"</div>
        <div class="sm sky" style="margin-top:10px">— ${s.quote.who}</div></div>` : ''}
      ${s.why ? `<div class="abs card bM" style="left:0;top:405px;width:826px" data-in="${s.why.t}" data-a="left">
        <div class="xs mint" style="letter-spacing:3px">WHY IT MATTERS</div><div class="sm" style="margin-top:6px">${s.why.text}</div></div>` : ''}
      ${s.watch ? `<div class="abs card bA" style="left:854px;top:405px;width:826px" data-in="${s.watch.t}" data-a="right">
        <div class="xs amber" style="letter-spacing:3px">${s.watch.label || 'WHAT TO WATCH'}</div><div class="sm" style="margin-top:6px">${s.watch.text}</div></div>` : ''}
      <div class="abs xs dim" style="left:0;top:600px;width:1680px" data-in="1">${s.label} · ${s.source}</div>`,
      cues: s.cues,
    };
  });

  const outro = {
    id: 'outro', dur: 13, q: '',
    html: `
    <div class="abs" style="left:0;top:-60px;width:1680px;text-align:center" data-in="0.2" data-a="pop">
      <div class="sm amber" style="letter-spacing:4px">${E.window}</div>
      <div style="font-size:80px;font-weight:700;margin-top:8px">That's ${E.outroWhat || 'the day'} in tech.</div></div>
    <div class="abs" style="left:330px;top:150px;width:1100px">
      ${E.stories.map((s, i) => `<div class="mid" style="margin:8px 0" data-in="${1 + i * 0.35}"><span style="color:var(--${s.color})">●</span> ${s.short}</div>`).join('')}
      <div class="sm dim" style="margin-top:22px" data-in="${1.5 + n * 0.35}">${E.outroNote || 'Sources in the description.'}</div></div>`,
    cues: E.outroCues || [[0.4, `That's ${E.outroWhat || 'the day'} in tech. Sources are in the description.`]],
  };

  window.EP = { sections: [cold, ...stories, outro] };
})();
