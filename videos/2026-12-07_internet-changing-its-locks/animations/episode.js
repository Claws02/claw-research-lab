// Episode: "The internet is changing its locks" (2026-12-07)
// Every number on screen comes from demos/out/*.json (measured) or the brief's
// sourced facts. Cue times are section-local seconds. *text* = highlighted phrase.

const bar = (name, w, color, val, t, nameColor = '') =>
  `<div class="barrow"><div class="name ${nameColor}">${name}</div><div class="track">
     <div class="bar" style="background:${color}" data-grow="${t}" data-w="${w}"></div>
     <div class="val" style="color:${color}">${val}</div></div></div>`;

const lock = (color, size = 200, cracked = false) => `
  <svg width="${size}" height="${size * 1.15}" viewBox="0 0 100 115">
    <path d="M28 50 V34 a22 22 0 0 1 44 0 V50" fill="none" stroke="${color}" stroke-width="9" stroke-linecap="round"/>
    <rect x="14" y="48" width="72" height="60" rx="10" fill="${color}"/>
    <circle cx="50" cy="74" r="8" fill="#12112b"/><rect x="46" y="76" width="8" height="18" rx="3" fill="#12112b"/>
    ${cracked ? '<path d="M60 48 L52 64 L62 72 L50 90 L56 108" fill="none" stroke="#12112b" stroke-width="4"/>' : ''}
  </svg>`;

window.EP = { sections: [

// 0 ─ Cold open ───────────────────────────────────────────────
{ id: 'cold', dur: 26, q: '',
  html: `
  <div class="abs mono amber" style="left:0;top:-60px;font-size:44px;font-weight:600" data-in="0" data-a="fade" data-out="15.5"><span data-type="0.3" data-cps="22">DECEMBER 2–5, 2026</span></div>
  <div class="abs" style="left:0;top:40px;display:flex;gap:22px;flex-wrap:wrap;width:1680px" data-in="0" data-a="fade" data-out="15.5">
    <span class="chip bC" data-in="1.2" data-a="pop">NSA</span>
    <span class="chip bC" data-in="1.8" data-a="pop">CISA</span>
    <span class="chip bA" data-in="2.4" data-a="pop">9 tech companies</span>
    <span class="chip bS" data-in="3.0" data-a="pop">Chrome</span>
    <span class="chip bS" data-in="3.6" data-a="pop">Firefox</span>
    <span class="chip bA" data-in="4.2" data-a="pop">2 AI labs</span>
  </div>
  <div class="abs" style="left:250px;top:170px" data-in="6" data-a="pop" data-out="15.5">${lock('#5cc8ff', 230)}</div>
  <div class="abs" style="left:250px;top:170px" data-in="11.5" data-a="fade" data-out="15.5">${lock('#ff6b6b', 230, true)}</div>
  <div class="abs big" style="left:600px;top:250px;font-size:64px" data-in="6.4" data-out="15.5">Change the locks.</div>
  <div class="abs mid mute" style="left:600px;top:345px;width:1000px" data-in="7.4" data-out="15.5">Move to post-quantum cryptography — <span class="amber">now</span>.</div>
  <div class="abs mid coral" style="left:600px;top:420px;width:1000px" data-in="12" data-out="15.5">"Weaknesses" found by unreleased AI models.</div>
  <div class="abs" style="left:0;top:150px;width:1680px;text-align:center" data-in="16.2" data-a="pop">
    <div style="font-size:112px;font-weight:700;letter-spacing:-2px;line-height:1.02">THE INTERNET IS<br><span class="amber">CHANGING ITS LOCKS</span></div>
    <div class="mid mute" style="margin-top:34px" data-in="18">…and nobody will say which lock is broken.</div>
  </div>`,
  cues: [
    [0.4, 'In one week, the *NSA*, nine tech giants, Chrome and Firefox all said the same thing.'],
    [6.0, '*Change the locks.* Move to post-quantum cryptography, now.'],
    [11.5, 'Two AI labs say their models found *weaknesses* in some of today\'s internet crypto.'],
    [17.5, 'Nobody will say *which lock* is broken. Here\'s what we do know.'],
  ] },

// 1 ─ Why public-key crypto exists ───────────────────────────
{ id: 'why', dur: 38, q: 'Why does public-key crypto exist?',
  html: `
  <div class="abs card bS" style="left:40px;top:0;width:330px;text-align:center" data-in="0.4"><div class="big">Browser</div></div>
  <div class="abs card bS" style="left:1310px;top:0;width:330px;text-align:center" data-in="0.4"><div class="big">Server</div></div>
  <div class="abs" style="left:370px;top:46px;width:940px;height:6px;background:var(--line)" data-in="0.8" data-a="fade"></div>
  <div class="abs coral mid" style="left:690px;top:-46px;width:300px;text-align:center" data-in="2">👂 eavesdropper</div>

  <div class="dot" style="left:780px;top:110px;width:120px;height:120px;background:#ffd166" data-in="3.5" data-a="pop"></div>
  <div class="lbl" style="left:690px;top:240px;width:300px">public color<br><span class="dim xs">everyone sees it</span></div>

  <div class="dot" style="left:145px;top:150px;width:110px;height:110px;background:#ff6b6b;border:4px dashed #fff" data-in="7" data-a="pop"></div>
  <div class="lbl" style="left:80px;top:268px;width:240px" data-in="7">secret<br><span class="dim xs">never sent</span></div>
  <div class="dot" style="left:1420px;top:150px;width:110px;height:110px;background:#5cc8ff;border:4px dashed #fff" data-in="7" data-a="pop"></div>
  <div class="lbl" style="left:1355px;top:268px;width:240px" data-in="7">secret<br><span class="dim xs">never sent</span></div>

  <div class="dot" style="left:145px;top:360px;width:110px;height:110px;background:#ff9a5c" data-in="10.5" data-a="pop"></div>
  <div class="lbl" style="left:80px;top:478px;width:240px" data-in="10.5">mix</div>
  <div class="dot" style="left:1420px;top:360px;width:110px;height:110px;background:#9fd8a8" data-in="10.5" data-a="pop"></div>
  <div class="lbl" style="left:1355px;top:478px;width:240px" data-in="10.5">mix</div>

  <div class="arrow" style="left:290px;top:395px;width:440px;color:#ff9a5c;background:#ff9a5c" data-in="13" data-a="left"></div>
  <div class="arrow l" style="left:950px;top:440px;width:440px;color:#9fd8a8;background:#9fd8a8" data-in="13.6" data-a="right"></div>
  <div class="dot" style="left:760px;top:480px;width:70px;height:70px;background:#ff9a5c" data-in="15" data-a="pop"></div>
  <div class="dot" style="left:850px;top:480px;width:70px;height:70px;background:#9fd8a8" data-in="15" data-a="pop"></div>
  <div class="lbl coral" style="left:640px;top:556px;width:400px" data-in="15">sees: public + both mixes</div>

  <div class="dot" style="left:135px;top:520px;width:130px;height:130px;background:#b0805e;box-shadow:0 0 0 6px var(--mint)" data-in="19" data-a="pop"></div>
  <div class="dot" style="left:1410px;top:520px;width:130px;height:130px;background:#b0805e;box-shadow:0 0 0 6px var(--mint)" data-in="19" data-a="pop"></div>
  <div class="abs mint mid" style="left:290px;top:600px;width:1100px;text-align:center" data-in="20" data-a="pop"><span style="background:#12112b;padding:4px 18px;border-radius:10px">same secret on both ends ✓</span></div>
  <div class="stamp coral" style="left:960px;top:150px;border-color:var(--coral)" data-in="22" data-a="pop">CAN'T UN-MIX</div>
  `,
  cues: [
    [0.4, 'Your browser and a website have *never met*, and anyone on the wire can listen.'],
    [7.0, 'Yet they need a *shared secret key* to encrypt everything after hello.'],
    [12.5, 'Each mixes a private secret into a public value and swaps *only the mixture*.'],
    [19.0, 'Both end with the *same secret*. The eavesdropper can\'t un-mix the paint.'],
    [26.0, 'Real crypto swaps paint for math that\'s *easy forward, hard backward*.'],
    [32.0, 'Its security is a *bet* that the backward direction stays hard.'],
  ] },

// 2 ─ What happened ──────────────────────────────────────────
{ id: 'what', dur: 42, q: 'What actually happened?',
  html: `
  <div class="abs" style="left:0;top:285px;width:1680px;height:4px;background:var(--line)" data-in="0.3" data-a="fade"></div>
  ${['NOV 30','DEC 2','DEC 3','DEC 5','DEC 6'].map((d,i)=>`<div class="abs mono dim sm" style="left:${[90,470,830,1180,1480][i]}px;top:298px" data-in="0.5">${d}</div>`).join('')}
  <div class="abs sm sky" style="left:0;top:0;font-weight:700;letter-spacing:2px" data-in="1">POST-QUANTUM MATH (future locks)</div>
  <div class="abs card bS" style="left:20px;top:50px;width:430px" data-in="6">
    <div class="mid">Anthropic lattice papers</div>
    <div class="sm mute" style="margin-top:6px">Quantum attack on lattice math.<br>Cost: <span class="amber">"galactic"</span>. Theory only.</div></div>
  <div class="abs sm coral" style="left:0;top:360px;font-weight:700;letter-spacing:2px" data-in="1">CRYPTO IN USE TODAY (current locks)</div>
  <div class="abs card bC" style="left:400px;top:410px;width:400px" data-in="13">
    <div class="mid">US agencies</div>
    <div class="sm mute" style="margin-top:6px">AI labs "disclosed discoveries" hitting <span class="coral">some crypto in use</span>.</div></div>
  <div class="abs card bA" style="left:470px;top:50px;width:380px" data-in="20">
    <div class="mid">9 companies</div>
    <div class="sm mute" style="margin-top:6px">Back moving to NIST post-quantum standards ASAP.</div></div>
  <div class="abs card bC" style="left:840px;top:410px;width:400px" data-in="26">
    <div class="mid">Chrome · Firefox · labs</div>
    <div class="sm mute" style="margin-top:6px">Moving off P-256. Labs confirm, <span class="coral">name no algorithm</span>.</div></div>
  <div class="abs card bC" style="left:1280px;top:410px;width:400px" data-in="30">
    <div class="mid">Reuters</div>
    <div class="sm mute" style="margin-top:6px">NSA weighing curbs on AI crypto research.</div></div>
  <div class="stamp" style="left:1000px;top:120px;color:var(--mint);border-color:var(--mint);font-size:34px" data-in="9" data-a="pop">UNRELATED (per the labs)</div>
  `,
  cues: [
    [0.4, 'Two stories got *blended* in the headlines. Keep them apart.'],
    [6.0, 'Nov 30: papers on *post-quantum* math. A theoretical attack experts call impractical.'],
    [13.0, 'Dec 2: US agencies say AI labs disclosed discoveries hitting *some crypto in use today*.'],
    [20.0, 'Same day: nine companies back moving to *NIST\'s post-quantum standards* ASAP.'],
    [26.0, 'Dec 3–5: Chrome and Firefox move off P-256. The labs confirm, but *name no algorithm*.'],
    [33.5, 'Official line: *not an immediate and widespread threat*. Upgrade anyway.'],
  ] },

// 3 ─ Vocabulary ─────────────────────────────────────────────
{ id: 'vocab', dur: 38, q: 'What\'s the vocabulary?',
  html: `
  <div class="abs" style="left:0;top:0;width:1680px;display:grid;grid-template-columns:repeat(3,1fr);gap:28px">
    <div class="card bS" data-in="5"><div class="xs sky" style="letter-spacing:2px">CLASSICAL</div><div class="big">RSA</div><div class="sm mute">Bet: factoring huge numbers is hard.</div></div>
    <div class="card bS" data-in="7"><div class="xs sky" style="letter-spacing:2px">CLASSICAL</div><div class="big">ECC · P-256 · X25519</div><div class="sm mute">Elliptic curves. Small keys, same idea.</div></div>
    <div class="card bC" data-in="27"><div class="xs coral" style="letter-spacing:2px">THREAT MODEL</div><div class="big">Harvest now, decrypt later</div><div class="sm mute">Record today. Decrypt when the math falls.</div></div>
    <div class="card bA" data-in="12"><div class="xs amber" style="letter-spacing:2px">POST-QUANTUM · FIPS 203</div><div class="big">ML-KEM</div><div class="sm mute">Agree on a key. Lattice math.</div></div>
    <div class="card bA" data-in="14"><div class="xs amber" style="letter-spacing:2px">POST-QUANTUM · FIPS 204</div><div class="big">ML-DSA</div><div class="sm mute">Sign things. Lattice math.</div></div>
    <div class="card bM" data-in="20"><div class="xs mint" style="letter-spacing:2px">DEPLOYED NOW</div><div class="big">Hybrid</div><div class="sm mute">Classical + PQ together. Break both or nothing.</div></div>
  </div>
  <div class="abs" style="left:0;top:470px;width:1680px;display:flex;gap:40px;justify-content:center" data-in="33">
    <span class="chip bA">🔑 key exchange</span><span class="mid mute" style="align-self:center">≠</span><span class="chip bS">✍️ signatures</span>
  </div>`,
  cues: [
    [0.4, 'Six words and you can read every article about this.'],
    [5.0, '*RSA* and *elliptic curves* (P-256, X25519): the classical locks on today\'s web.'],
    [12.0, '*ML-KEM* and *ML-DSA*: NIST\'s post-quantum standards for key exchange and signatures.'],
    [20.0, '*Hybrid*: run old and new together. An attacker has to break both.'],
    [27.0, '*Harvest now, decrypt later*: why waiting is a bet with your old traffic.'],
    [33.0, 'Key exchange and signatures are *separate problems*. That matters in a minute.'],
  ] },

// 4 ─ What a break is (demo 1) ───────────────────────────────
{ id: 'break', dur: 44, q: 'What does it mean to "break" crypto?',
  html: `
  <div class="abs term" style="left:0;top:0;width:700px;height:560px" data-in="5.5" data-a="left"><span class="hd">DEMO 1 · demo1_hardness_curve.py · real run</span><span data-type="6.5" data-cps="95"><span class="p">$</span> python3 demo1_hardness_curve.py
n bits | trial division | Pollard rho
------------------------------------
    24 |       0.0001 s |    0.0000 s
    32 |       0.0016 s |    0.0001 s
    40 |       0.0292 s |    0.0003 s
    48 |       0.4195 s |    0.0006 s
    56 |       <span class="coral">7.2712 s</span> |    <span class="mint">0.0076 s</span>
    64 |  &gt; 20 s (gave up) |  0.0360 s

Same numbers, same laptop.
Only the algorithm changed.</span></div>
  <div class="abs" style="left:760px;top:0;width:920px" data-in="12">
    <div class="sm mute" style="margin-bottom:6px">time to factor (log scale) · <span class="coral">■ trial division</span> · <span class="mint">■ Pollard's rho</span></div>
    ${[[24,15.6,2.8,'0.0001 s','0.00002 s'],[32,31.4,11.1,'0.0016 s','0.00006 s'],[40,49.5,21.7,'0.029 s','0.0003 s'],[48,66.0,25.0,'0.42 s','0.0006 s'],[56,83.7,41.2,'7.3 s','0.0076 s'],[64,90.0,50.8,'> 20 s','0.036 s']].map((r,i)=>`
      <div style="display:flex;align-items:center;gap:14px;margin:9px 0">
        <div class="mono sm" style="width:110px;text-align:right">${r[0]}-bit</div>
        <div style="flex:1">
          <div class="track" style="height:26px;position:relative"><div class="bar" style="height:100%;border-radius:6px;background:var(--coral)" data-grow="${13+i*0.9}" data-w="${r[1]*0.82}"></div><div class="val xs coral mono" style="position:absolute;top:0">${r[3]}</div></div>
          <div class="track" style="height:26px;position:relative;margin-top:4px"><div class="bar" style="height:100%;border-radius:6px;background:var(--mint)" data-grow="${20+i*0.5}" data-w="${r[2]*0.82}"></div><div class="val xs mint mono" style="position:absolute;top:0">${r[4]}</div></div>
        </div></div>`).join('')}
  </div>
  <div class="abs mid" style="left:760px;top:540px;width:920px" data-in="35">Better algorithm → <span class="amber">every key</span> on that math gets cheaper to attack.</div>
  `,
  cues: [
    [0.4, 'A "break" usually isn\'t a bug in code. It\'s a *better algorithm*.'],
    [6.0, 'Here I factor toy RSA numbers two ways, on the *same computer*.'],
    [13.0, 'Trial division: every 8 bits added costs roughly *16× more time*.'],
    [20.0, 'Pollard\'s rho, a smarter method: the 56-bit number falls in *8 ms* instead of 7 s.'],
    [28.0, 'Real keys are 2048+ bits, far beyond both. But the *shape* is the story.'],
    [35.0, 'A math advance moves the cost curve down for *every key* using that math, at once.'],
  ] },

// 5 ─ Trace one handshake (demo 2) ───────────────────────────
{ id: 'trace', dur: 46, q: 'Trace one HTTPS handshake',
  html: `
  <div data-in="0.3" data-a="fade" data-out="29.5">
    <div class="abs card bS" style="left:0;top:0;width:300px;height:440px;text-align:center"><div class="big">Browser</div></div>
    <div class="abs card bS" style="left:1380px;top:0;width:300px;height:440px;text-align:center"><div class="big">Server</div></div>
    <div class="abs" style="left:320px;top:60px;width:1040px" data-in="6">
      <div class="sm mute" style="text-align:center">① ClientHello · two key shares</div>
      <div class="arrow" style="position:relative;width:1020px;color:var(--amber);background:var(--amber);margin:12px 0 10px"></div>
      <div style="display:flex;gap:16px;justify-content:center"><span class="chip bS sm">X25519 · <span class="mono" data-count="7" data-to="32" data-suf=" B"></span></span><span class="chip bA sm">ML-KEM-768 key · <span class="mono" data-count="8" data-to="1184" data-suf=" B"></span></span></div>
    </div>
    <div class="abs" style="left:320px;top:230px;width:1040px" data-in="13">
      <div class="sm mute" style="text-align:center">② ServerHello</div>
      <div class="arrow l" style="position:relative;width:1020px;color:var(--sky);background:var(--sky);margin:12px 0 10px"></div>
      <div style="display:flex;gap:16px;justify-content:center"><span class="chip bS sm">X25519 · <span class="mono" data-count="14" data-to="32" data-suf=" B"></span></span><span class="chip bA sm">ML-KEM ciphertext · <span class="mono" data-count="15" data-to="1088" data-suf=" B"></span></span></div>
    </div>
    ${[0,1380].map(x=>`
    <div class="abs" style="left:${x+20}px;top:110px;width:260px" data-in="19">
      <div class="chip bS xs" style="display:block;text-align:center;margin-bottom:10px">X25519 secret</div>
      <div class="chip bA xs" style="display:block;text-align:center">ML-KEM secret</div>
      <div class="mid" style="text-align:center;margin:6px 0">↓ KDF ↓</div>
      <div class="chip bM sm" style="display:block;text-align:center;color:var(--mint)">session key 🔑</div>
    </div>`).join('')}
    <div class="abs card bC" style="left:430px;top:450px;width:820px;text-align:center" data-in="25" data-a="pop">
      <div class="mid">🕵️ To read it: break X25519 <span class="amber">AND</span> ML-KEM</div></div>
  </div>
  <div class="abs term" style="left:80px;top:0;width:1520px;height:470px" data-in="30" data-a="up"><span class="hd">DEMO 2 · demo2_hybrid_key_exchange.py · real run, cryptography 50.0.1</span><span data-type="30.6" data-cps="140"><span class="p">$</span> python3 demo2_hybrid_key_exchange.py
scheme                   browser->server  server->browser  time/exchange
X25519                              32 B             32 B         137 us
ML-KEM-768                        1184 B           1088 B         205 us
<span class="amber">Hybrid X25519MLKEM768             1216 B           1120 B         342 us</span>

X25519 secret   : 4a616a33580c8bb6f310e9370d280b8f...
ML-KEM secret   : 86150ccfe970a001d8859ec917d6c417...
<span class="mint">hybrid session  : 97900bb0b5cadb57bf4079f7966943c5...  (needs BOTH)</span></span></div>
  <div class="abs mid" style="left:80px;top:500px;width:1520px;text-align:center" data-in="39">TLS name: <span class="amber mono">X25519MLKEM768</span> · Firefox: <span class="mint">52%</span> of its TLS handshakes already PQ</div>
  `,
  cues: [
    [0.4, 'Your browser *already* does this on many big sites. Follow one connection.'],
    [6.0, 'Hello: the browser sends *two* key shares, a classical X25519 and a post-quantum ML-KEM key.'],
    [13.0, 'The server answers with its X25519 share and an *ML-KEM ciphertext*.'],
    [19.0, 'Each side now holds two secrets and *hashes them together* into one session key.'],
    [25.0, 'To read the traffic, an attacker must break *both*. That\'s the hybrid bet.'],
    [31.0, 'I ran it with the real library: same key on both sides, in *microseconds*.'],
    [39.0, 'The group is *X25519MLKEM768*. Firefox says over half its handshakes already use PQ.'],
  ] },

// 6 ─ Numbers that matter ────────────────────────────────────
{ id: 'numbers', dur: 36, q: 'Which numbers actually matter?',
  html: `
  <div class="abs sm mute" style="left:0;top:0" data-in="5">bytes on the wire for key exchange (both directions) · measured, demo 2</div>
  <div class="abs" style="left:0;top:60px;width:1500px">
    ${bar('X25519', 64/2336*80, 'var(--sky)', '64 B', 6)}
    ${bar('ML-KEM-768', 2272/2336*80, 'var(--amber)', '2,272 B', 8)}
    ${bar('Hybrid', 80, 'var(--mint)', '2,336 B', 10)}
  </div>
  <div class="abs" style="left:350px;top:330px;display:flex;gap:24px" data-in="13">
    <span class="chip bS">137 µs</span><span class="chip bA">205 µs</span><span class="chip bM">342 µs</span>
    <span class="sm mute" style="align-self:center">time per exchange, this machine</span>
  </div>
  <div class="abs card bC" style="left:350px;top:440px;width:1100px" data-in="20">
    <div class="mid">Bigger hello can spill past one network packet (~1,500 B)</div>
    <div class="sm mute">Some old middleboxes choked on that during early rollouts.</div></div>
  <div class="stamp" style="left:1290px;top:318px;color:var(--amber);border-color:var(--amber)" data-in="13.5" data-a="pop">~36× BYTES</div>
  `,
  cues: [
    [0.4, 'The marketing number is "quantum-safe." The engineering number is *bytes*.'],
    [6.0, 'X25519 key exchange: *64 bytes* round trip. ML-KEM-768: *2,272*.'],
    [13.0, 'That\'s about *36× more data*, but compute is still microseconds on this machine.'],
    [20.0, 'Bigger hellos can spill past *one network packet*, and some old middleboxes choke on that.'],
    [28.0, 'So for key exchange the cost is *bandwidth and compatibility*, not CPU.'],
  ] },

// 7 ─ How it fails ───────────────────────────────────────────
{ id: 'fail', dur: 38, q: 'How does it fail?',
  html: `
  <div class="abs" style="left:0;top:0;width:1680px;height:200px">
    <div class="abs card bS" style="left:0;top:20px;width:340px;text-align:center" data-in="6"><div class="mid">2026</div><div class="sm mute">encrypted traffic</div></div>
    <div class="arrow" style="left:360px;top:80px;width:220px;color:var(--coral);background:var(--coral)" data-in="7" data-a="left"></div>
    <div class="abs card bC" style="left:600px;top:20px;width:400px;text-align:center" data-in="8"><div class="mid">📼 recorded & stored</div><div class="sm mute">costs almost nothing</div></div>
    <div class="arrow" style="left:1020px;top:80px;width:220px;color:var(--coral);background:var(--coral)" data-in="12" data-a="left"></div>
    <div class="abs card bC" style="left:1260px;top:20px;width:420px;text-align:center" data-in="12.5"><div class="mid">20?? math falls</div><div class="sm coral">→ recordings open</div></div>
  </div>
  <div class="abs" style="left:0;top:250px;width:1680px">
    ${[['Harvest now, decrypt later','Long-lived secrets exposed today','Hybrid PQ key exchange now',6],
       ['Unpatchable boxes','Firewalls, VPNs, appliances stuck on old crypto','Inventory, isolate, replace',20],
       ['Silent fallback','No PQ on one side → quietly classical','Monitor negotiated groups',27]].map(r=>`
      <div style="display:grid;grid-template-columns:460px 1fr 520px;gap:20px;margin:0 0 16px;align-items:center" data-in="${r[3]}">
        <div class="mid coral">${r[0]}</div><div class="sm mute">${r[1]}</div><div class="sm mint">✚ ${r[2]}</div></div>`).join('')}
  </div>`,
  cues: [
    [0.4, 'Crypto rarely fails loudly. It fails *later*.'],
    [6.0, 'An attacker can *record* encrypted traffic today and just store it.'],
    [12.0, 'If the math falls years from now, those recordings *open*. Long-lived secrets are exposed now.'],
    [20.0, 'Second failure: *old boxes*. Firewalls, VPNs, appliances that can\'t be upgraded.'],
    [27.0, 'Third: silent *fallback*. If either side lacks PQ, the connection quietly goes classical.'],
    [33.0, 'That\'s why NSA\'s first step is boring: *inventory* where public-key crypto lives.'],
  ] },

// 8 ─ Hard constraint: certificates (demo 3) ─────────────────
{ id: 'certs', dur: 44, q: 'What\'s the hard constraint?',
  html: `
  <div class="abs big amber" style="left:0;top:-10px" data-in="0.5">Certificates.</div>
  <div class="abs sm mute" style="left:0;top:60px" data-in="6">signature bytes per handshake (est.: 2 public keys + 5 signatures) · real sizes, demo 3</div>
  <div class="abs" style="left:0;top:100px;width:1600px">
    ${bar('ECDSA P-256', 450/20449*78, 'var(--sky)', '450 B', 7)}
    ${bar('ECDSA P-384', 674/20449*78, 'var(--sky)', '674 B', 8)}
    ${bar('RSA-2048', 1792/20449*78, 'var(--sky)', '1,792 B', 9)}
    ${bar('ML-DSA-44', 14724/20449*78, 'var(--amber)', '14,724 B', 12)}
    ${bar('ML-DSA-65', 78, 'var(--amber)', '20,449 B', 13)}
  </div>
  <div class="stamp" style="left:1180px;top:200px;color:var(--amber);border-color:var(--amber)" data-in="14" data-a="pop">~33×</div>
  <div class="abs card bC" style="left:0;top:470px;width:780px" data-in="20"><div class="mid">No publicly trusted PQ certificate authorities yet</div><div class="xs dim">Mozilla, Dec 3 2026</div></div>
  <div class="abs card bM" style="left:820px;top:470px;width:860px" data-in="27"><div class="mid">Merkle Tree Certificates</div><div class="sm mute">keep big signatures off every connection</div></div>
  <div class="abs card bC" style="left:330px;top:150px;width:1020px;text-align:center;background:#2a1430" data-in="34" data-a="pop">
    <div class="sm coral" style="letter-spacing:3px">CHROME · GOOGLE BLOG, DEC 3 2026</div>
    <div style="font-size:54px;font-weight:700;margin-top:6px">P-256 CA keys distrusted<br>from <span class="coral">15 March 2027</span></div></div>
  `,
  cues: [
    [0.4, 'Key exchange got a drop-in upgrade. *Proving who you are* didn\'t.'],
    [6.0, 'Every connection carries signatures: certificates, the handshake, transparency logs.'],
    [12.0, 'Swap P-256 for post-quantum ML-DSA and that\'s about *33× more bytes*, every connection.'],
    [20.0, 'And today there are *no publicly trusted post-quantum certificate authorities*.'],
    [27.0, 'Chrome and Mozilla\'s answer: *Merkle Tree Certificates*, keeping big signatures off the hot path.'],
    [34.0, 'Meanwhile, Chrome plans to stop trusting *P-256 CA keys* on March 15, 2027.'],
  ] },

// 9 ─ Contested & stale ──────────────────────────────────────
{ id: 'myths', dur: 40, q: 'What\'s contested, and what\'s stale?',
  html: `
  <div class="abs" style="left:0;top:0;width:1680px;display:grid;grid-template-columns:1fr 1fr;gap:28px">
    ${[['"AI broke internet encryption."','No break announced. "Not an immediate and widespread threat."','WRONG','coral',6],
       ['"Anthropic broke post-quantum crypto."','Theoretical. Cost called "galactic." No practical attack.','WRONG','coral',13],
       ['"RSA-2048 is broken."','Forum speculation. Nothing primary.','UNVERIFIED','amber',20],
       ['"P-256 is the weak one."','Browsers are moving off it. Nobody has said why.','UNKNOWN','amber',27]].map(r=>`
      <div class="card" style="position:relative;height:250px" data-in="${r[4]-0.8}">
        <div class="mid" style="width:60%">${r[0]}</div>
        <div class="sm mute" style="margin-top:16px;width:64%">${r[1]}</div>
        <div class="stamp" style="right:20px;top:24px;color:var(--${r[3]});border-color:var(--${r[3]});font-size:32px" data-in="${r[4]}" data-a="pop">${r[2]}</div>
      </div>`).join('')}
  </div>`,
  cues: [
    [0.4, 'Four claims you\'ll see in the comments this week. Let\'s stamp them.'],
    [6.0, '"AI broke internet encryption": *wrong*. Officials say no immediate, widespread threat.'],
    [13.0, '"Anthropic broke post-quantum crypto": *wrong*. The attack\'s cost is called "galactic."'],
    [20.0, '"RSA-2048 is broken": *unverified*. That\'s forum speculation, not a source.'],
    [27.0, '"P-256 is the weak one": *unknown*. Browsers are moving off it without saying why.'],
    [34.0, 'Until an algorithm is named, treat every specific claim as *a guess*.'],
  ] },

// 10 ─ What do I do / smallest test ──────────────────────────
{ id: 'do', dur: 40, q: 'What do I do, and how do I test it?',
  html: `
  <div class="abs" style="left:0;top:0;width:960px">
    ${[['Browser','DevTools → Security → look for X25519MLKEM768',6],
       ['Server','Enable X25519MLKEM768 · P-384 as fallback',13],
       ['Certificates','CA chain off P-256 before 15 Mar 2027',20],
       ['Inventory','Where else is RSA/ECC? VPN · SSH · firmware signing',24]].map(r=>`
      <div class="card bM" style="margin-bottom:18px;display:flex;gap:22px;align-items:center;padding:18px 24px" data-in="${r[2]}" data-a="left">
        <div class="big mint">✓</div><div><div class="mid">${r[0]}</div><div class="sm mute">${r[1]}</div></div></div>`).join('')}
  </div>
  <div class="abs" style="left:1010px;top:0;width:670px" data-in="27" data-a="right">
    <div class="sm amber" style="letter-spacing:3px;margin-bottom:10px">SMALLEST TEST · PREDICT, THEN RUN</div>
    <div class="term" style="font-size:22px;white-space:pre-wrap"><span class="hd">LAB · OpenSSL ≥ 3.5 on your laptop · untested here</span><span class="p">$</span> openssl s_client \\
   -connect yoursite.com:443 \\
   -groups X25519MLKEM768</div>
    <div class="mid" style="margin-top:20px">Your prediction:<br><span class="mint">✓ hybrid</span> or <span class="coral">✗ classical only</span>?</div>
  </div>`,
  cues: [
    [0.4, 'You don\'t need a quantum computer to act on this. Four moves.'],
    [6.0, 'Check your browser: DevTools, the *Security* tab, look for X25519MLKEM768.'],
    [13.0, 'Running a server? Turn on the *hybrid group*, and P-384 as a fallback.'],
    [20.0, 'Get your certificate chain off *P-256* before March 15, 2027. Then inventory the rest.'],
    [27.0, 'Smallest test: *predict* which group your site negotiates, then run it and see.'],
  ] },

// 11 ─ Verdict ───────────────────────────────────────────────
{ id: 'verdict', dur: 15, q: '',
  html: `
  <div class="abs" style="left:0;top:-40px;width:1680px;text-align:center" data-in="0.3" data-a="pop">
    <div class="sm amber" style="letter-spacing:4px">VERDICT · OUR JUDGMENT</div>
    <div style="font-size:78px;font-weight:700;line-height:1.08;margin-top:10px">Not broken for you today.<br><span class="amber">Replaced early, on purpose.</span></div>
  </div>
  <div class="abs" style="left:240px;top:290px;width:1200px">
    <div class="mid" style="margin:10px 0" data-in="2"><span class="mint">✓</span> Key exchange: hybrid post-quantum, shipping now</div>
    <div class="mid" style="margin:10px 0" data-in="3"><span class="amber">◷</span> Certificates: the slow part (2027)</div>
    <div class="mid" style="margin:10px 0" data-in="4"><span class="coral">?</span> Watch for: which algorithm, and the cost to attack it</div>
    <div class="sm dim" style="margin-top:22px" data-in="5">Sources and demo code in the description.</div>
  </div>`,
  cues: [
    [0.4, 'Verdict: nothing\'s broken for you today. The locks are being *replaced early, on purpose*.'],
    [7.5, 'The one thing to watch: *which algorithm* gets named, and what it costs to attack.'],
  ] },
] };
