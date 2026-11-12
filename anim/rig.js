/* Rigged character renderer for FuryVocab animations.
 * Characters are drawn every frame from joint angles, so limbs, head, ears, tail,
 * eyes and mouth all move independently (walk, wave, shrug, facepalm, lip sync...).
 * window.setupRig(CHARS, ACTIONS, ENV, FPS) then window.render(t) per frame.
 */
(function () {
  const N = "#04213F";
  const PAL = {
    fury: { body: "#FF5CB8", belly: "#FFF3E6", dark: "#D93A96" },
    leo: { body: "#5AA9FF", belly: "#EAF4FF", dark: "#2F7DE1" },
    mia: { body: "#FFB547", belly: "#FFF6E6", dark: "#E08A00" },
    sam: { body: "#7ED957", belly: "#F1FFEA", dark: "#3FA02A" },
    gray: { body: "#B8C2CC", belly: "#F4F6F8", dark: "#7C8A96" },
  };
  const rad = d => d * Math.PI / 180;
  const ease = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
  const lerp = (a, b, w) => a + (b - a) * w;

  function armPath(sx, sy, side, a1, a2, L1 = 27, L2 = 25) {
    const d1 = [side * Math.sin(rad(a1)), Math.cos(rad(a1))];
    const ex = sx + d1[0] * L1, ey = sy + d1[1] * L1;
    const a = a1 + a2, d2 = [side * Math.sin(rad(a)), Math.cos(rad(a))];
    const hx = ex + d2[0] * L2, hy = ey + d2[1] * L2;
    return { d: `M${sx},${sy} L${ex.toFixed(1)},${ey.toFixed(1)} L${hx.toFixed(1)},${hy.toFixed(1)}`, hx, hy };
  }
  function limb(d, col) {
    return `<path d="${d}" fill="none" stroke="${N}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>` +
      `<path d="${d}" fill="none" stroke="${col}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>`;
  }
  function eyes(s, p) {
    const lx = s.lx, ly = s.ly, bl = s.blink;
    const e = s.eyes;
    if (e === "happy") return `<path d="M-27,-15 Q-18,-28 -9,-15 M9,-15 Q18,-28 27,-15" fill="none" stroke="${N}" stroke-width="4" stroke-linecap="round"/>`;
    if (e === "closed" || bl > .85) return `<path d="M-26,-17 Q-18,-12 -10,-17 M10,-17 Q18,-12 26,-17" fill="none" stroke="${N}" stroke-width="4" stroke-linecap="round"/>`;
    if (e === "dizzy") return `<path d="M-25,-25 l14,14 m0,-14 l-14,14 M11,-25 l14,14 m0,-14 l-14,14" stroke="${N}" stroke-width="4" stroke-linecap="round"/>`;
    const r = e === "wide" ? 10 : 7, sy = 1 - bl;
    let out = "";
    for (const cx of [-18, 18]) {
      if (e === "wide") out += `<circle cx="${cx}" cy="-18" r="13" fill="#fff" stroke="${N}" stroke-width="3"/>`;
      out += `<ellipse cx="${cx + lx}" cy="${-18 + ly}" rx="${r}" ry="${r * sy}" fill="${N}"/>` +
        `<circle cx="${cx + lx + 2.5}" cy="${-20 + ly}" r="${r * .36}" fill="#fff" opacity="${sy}"/>`;
    }
    if (e === "angry") out += `<path d="M-30,-34 L-8,-27 M8,-27 L30,-34" stroke="${N}" stroke-width="4.5" stroke-linecap="round"/>`;
    if (e === "sad") out += `<path d="M-28,-28 L-10,-34 M10,-34 L28,-28" stroke="${N}" stroke-width="4" stroke-linecap="round"/>`;
    if (e === "worried") out += `<path d="M-28,-30 Q-18,-37 -9,-31 M9,-31 Q18,-37 28,-30" fill="none" stroke="${N}" stroke-width="4" stroke-linecap="round"/>`;
    return out;
  }
  function mouth(s, p) {
    const o = s.open;
    if (o > .06) {
      const ry = 3 + 10 * o, rx = s.mouth === "o" ? 6 : 9;
      return `<ellipse cx="0" cy="${12 + ry * .4}" rx="${rx}" ry="${ry}" fill="${p.dark}" stroke="${N}" stroke-width="2.6"/>` +
        (ry > 7 ? `<ellipse cx="0" cy="${12 + ry * .9}" rx="${rx * .55}" ry="${ry * .3}" fill="#FF8FA3"/>` : "");
    }
    switch (s.mouth) {
      case "grin": return `<path d="M-13,8 Q0,26 13,8 Z" fill="${p.dark}" stroke="${N}" stroke-width="2.6" stroke-linejoin="round"/><path d="M-10,9 L10,9" stroke="#fff" stroke-width="3"/>`;
      case "flat": return `<path d="M-8,13 L8,12" stroke="${N}" stroke-width="3" stroke-linecap="round"/>`;
      case "sad": return `<path d="M-9,16 Q0,8 9,16" fill="none" stroke="${N}" stroke-width="3" stroke-linecap="round"/>`;
      case "wobble": return `<path d="M-11,14 Q-5,9 0,14 Q5,19 11,14" fill="none" stroke="${N}" stroke-width="3" stroke-linecap="round"/>`;
      case "o": return `<ellipse cx="0" cy="14" rx="5" ry="6" fill="${p.dark}" stroke="${N}" stroke-width="2.5"/>`;
      default: return `<path d="M-9,10 Q0,19 9,10" fill="none" stroke="${N}" stroke-width="3" stroke-linecap="round"/>`;
    }
  }
  function acc(list, where, p) {
    let o = "";
    for (const a of list || []) {
      if (where === "head" && a === "chefhat") o += `<g transform="translate(0,-58)"><rect x="-26" y="-6" width="52" height="16" rx="4" fill="#fff" stroke="${N}" stroke-width="3"/><circle cx="-16" cy="-14" r="14" fill="#fff" stroke="${N}" stroke-width="3"/><circle cx="2" cy="-22" r="16" fill="#fff" stroke="${N}" stroke-width="3"/><circle cx="18" cy="-12" r="13" fill="#fff" stroke="${N}" stroke-width="3"/><rect x="-24" y="-4" width="48" height="10" fill="#fff"/></g>`;
      if (where === "head" && a === "glasses") o += `<g fill="none" stroke="${N}" stroke-width="3.5"><circle cx="-18" cy="-18" r="12"/><circle cx="18" cy="-18" r="12"/><path d="M-6,-19 L6,-19"/></g>`;
      if (where === "head" && a === "cap") o += `<path d="M-40,-44 Q0,-84 40,-44 Z" fill="#2F7DE1" stroke="${N}" stroke-width="3"/><path d="M28,-46 L62,-40" stroke="${N}" stroke-width="7" stroke-linecap="round"/>`;
      if (where === "head" && a === "headset") o += `<path d="M-46,-14 Q-46,-74 0,-74 Q46,-74 46,-14" fill="none" stroke="${N}" stroke-width="7"/><rect x="-56" y="-26" width="16" height="28" rx="6" fill="#2F7DE1" stroke="${N}" stroke-width="3"/><rect x="40" y="-26" width="16" height="28" rx="6" fill="#2F7DE1" stroke="${N}" stroke-width="3"/>`;
      if (where === "head" && a === "strawhat") o += `<ellipse cx="0" cy="-46" rx="74" ry="16" fill="#F2D27A" stroke="${N}" stroke-width="3"/><path d="M-36,-48 Q-34,-92 0,-92 Q34,-92 36,-48 Z" fill="#F2D27A" stroke="${N}" stroke-width="3"/><path d="M-35,-56 Q0,-48 35,-56 L35,-48 Q0,-40 -35,-48Z" fill="#E0384B"/>`;
      if (where === "head" && a === "sunglasses") o += `<g stroke="${N}" stroke-width="3"><rect x="-34" y="-30" width="28" height="20" rx="8" fill="${N}"/><rect x="6" y="-30" width="28" height="20" rx="8" fill="${N}"/><path d="M-6,-22 L6,-22" fill="none"/></g><path d="M-28,-26 l8,0 M12,-26 l8,0" stroke="#fff" stroke-width="3" opacity=".7"/>`;
      if (where === "head" && a === "santahat") o += `<path d="M-44,-46 Q-10,-120 50,-90 L36,-46Z" fill="#E0384B" stroke="${N}" stroke-width="3"/><circle cx="52" cy="-90" r="11" fill="#fff" stroke="${N}" stroke-width="3"/><rect x="-48" y="-54" width="96" height="16" rx="8" fill="#fff" stroke="${N}" stroke-width="3"/>`;
      if (where === "head" && a === "crown") o += `<path d="M-30,-50 L-34,-84 L-16,-66 L0,-92 L16,-66 L34,-84 L30,-50Z" fill="#FFD23F" stroke="${N}" stroke-width="3" stroke-linejoin="round"/><circle cx="0" cy="-62" r="5" fill="#FF5CB8"/>`;
      if (where === "body" && a === "backpack") o += `<path d="M-30,26 Q-24,60 -30,84 M30,26 Q24,60 30,84" stroke="#E07A5F" stroke-width="7" fill="none"/>`;
      if (where === "body" && a === "scarf") o += `<path d="M-30,22 Q0,36 30,22 L30,32 Q0,46 -30,32Z" fill="#E0384B" stroke="${N}" stroke-width="2.5"/><path d="M14,34 L22,64 L10,66 L6,38Z" fill="#E0384B" stroke="${N}" stroke-width="2.5"/>`;
      if (where === "body" && a === "apron") o += `<path d="M-26,24 L26,24 L30,80 Q0,90 -30,80 Z" fill="#fff" stroke="${N}" stroke-width="3"/><rect x="-10" y="44" width="20" height="14" rx="3" fill="none" stroke="${N}" stroke-width="2.5"/>`;
      if (where === "body" && a === "tie") o += `<path d="M0,22 L-7,30 L0,64 L7,30 Z" fill="#E0384B" stroke="${N}" stroke-width="2.5"/>`;
      if (where === "body" && a === "vest") o += `<path d="M-34,26 L-8,26 L-4,82 L-36,74 Z M34,26 L8,26 L4,82 L36,74 Z" fill="#04213F" opacity=".85"/>`;
    }
    return o;
  }
  function drawChar(c, s) {
    const p = PAL[c.palette || "fury"];
    const ra = armPath(34, 24, 1, s.rs1, s.rs2), la = armPath(-34, 24, -1, s.ls1, s.ls2);
    const legR = `M14,76 L${14 + 16 * Math.sin(rad(s.rl))},${76 + 16 * Math.cos(rad(s.rl))}`;
    const legL = `M-14,76 L${-14 + 16 * Math.sin(rad(s.ll))},${76 + 16 * Math.cos(rad(s.ll))}`;
    const foot = (a, x) => `<ellipse cx="${x + 16 * Math.sin(rad(a)) + 4}" cy="${76 + 16 * Math.cos(rad(a)) + 4}" rx="14" ry="8" fill="${p.belly}" stroke="${N}" stroke-width="3"/>`;
    const tail = `<g transform="rotate(${s.tail} -40 30)"><path d="M-36,40 C-110,44 -122,-26 -80,-46 C-86,-8 -62,10 -36,16 Z" fill="${p.body}" stroke="${N}" stroke-width="3"/><path d="M-104,-12 C-96,-8 -88,-14 -84,-24" fill="none" stroke="${p.belly}" stroke-width="7" stroke-linecap="round"/></g>`;
    const ear = (sgn, ang) => `<g transform="rotate(${sgn * ang} ${sgn * 26} -42)"><polygon points="${sgn * 44},-34 ${sgn * 38},-82 ${sgn * 8},-52" fill="${p.body}" stroke="${N}" stroke-width="3" stroke-linejoin="round"/><polygon points="${sgn * 36},-48 ${sgn * 34},-68 ${sgn * 20},-54" fill="${p.dark}"/></g>`;
    const head = `<g transform="translate(0,${s.headY}) rotate(${s.head} 0 22)">` + ear(-1, s.earL) + ear(1, s.earR) +
      `<ellipse cx="0" cy="-14" rx="50" ry="40" fill="${p.body}" stroke="${N}" stroke-width="3"/>` +
      `<path d="M-50,-6 Q-24,18 0,6 Q24,18 50,-6 Q30,26 0,24 Q-30,26 -50,-6Z" fill="${p.belly}"/>` +
      eyes(s, p) + `<ellipse cx="0" cy="0" rx="7" ry="5" fill="${N}"/>` + mouth(s, p) +
      `<circle cx="-33" cy="4" r="7" fill="${p.dark}" opacity="${.3 + .5 * s.blush}"/><circle cx="33" cy="4" r="7" fill="${p.dark}" opacity="${.3 + .5 * s.blush}"/>` +
      acc(c.acc, "head", p) + `</g>`;
    const body = `<g transform="translate(0,${s.breath * -2}) scale(1,${1 + s.breath * .02})"><ellipse cx="0" cy="40" rx="42" ry="44" fill="${p.body}" stroke="${N}" stroke-width="3"/><ellipse cx="0" cy="50" rx="26" ry="30" fill="${p.belly}"/>` + acc(c.acc, "body", p) + `</g>`;
    const hand = h => `<circle cx="${h.hx.toFixed(1)}" cy="${h.hy.toFixed(1)}" r="10" fill="${p.belly}" stroke="${N}" stroke-width="2.6"/>`;
    const backArm = s.dir > 0 ? la : ra, frontArm = s.dir > 0 ? ra : la;
    const inner = `<ellipse cx="0" cy="98" rx="${60 * (1 - s.lift * .5)}" ry="8" fill="${N}" opacity="${.12 * (1 - s.lift * .6)}" transform="translate(0,${-s.y0 / s.scale})"/>` +
      tail + limb(legL, p.body) + limb(legR, p.body) + foot(s.ll, -14) + foot(s.rl, 14) +
      limb(backArm.d, p.body) + hand(backArm) + body + head + limb(frontArm.d, p.body) + hand(frontArm);
    return `<g transform="translate(${s.x.toFixed(1)},${(s.y + s.y0).toFixed(1)}) rotate(${s.rot}) scale(${(s.scale * s.sx * s.dir).toFixed(3)},${(s.scale * s.sy).toFixed(3)}) translate(0,-96)">${inner}</g>` +
      (s.extra ? `<g transform="translate(${s.x.toFixed(1)},${(s.y + s.y0).toFixed(1)}) scale(${s.scale}) translate(0,-96)">${s.extra}</g>` : "");
  }

  /* actions: {c, a, t0, t1, p} . Each returns channel targets with a weight. */
  const ACT = {
    walk(s, u, T, p) { const ph = (T * (p.speed || 2.2)) * Math.PI * 2; s.x = lerp(p.x0, p.x1, ease(u)); s.rl = 28 * Math.sin(ph); s.ll = -28 * Math.sin(ph); s.rs1 = 18 - 22 * Math.sin(ph); s.ls1 = 18 + 22 * Math.sin(ph); s.y0 += -10 * Math.abs(Math.sin(ph)) * s.scale; s.head += 3 * Math.sin(ph); },
    run(s, u, T, p) { const ph = T * 4 * Math.PI * 2; s.x = lerp(p.x0, p.x1, u); s.rl = 45 * Math.sin(ph); s.ll = -45 * Math.sin(ph); s.rs1 = 40 - 50 * Math.sin(ph); s.rs2 = -70; s.ls1 = 40 + 50 * Math.sin(ph); s.ls2 = -70; s.y0 += -18 * Math.abs(Math.sin(ph)) * s.scale; s.rot = 8 * s.dir; s.earL = s.earR = -20; },
    wave(s, u, T, p) { s.rs1 = 150; s.rs2 = -20 + 30 * Math.sin(T * 18); s.head += 4; s.eyes = s.eyes || "normal"; },
    point(s, u, T, p) { s.rs1 = 95; s.rs2 = -8 + 4 * Math.sin(T * 10); s.lx = 3; },
    think(s, u, T, p) { s.rs1 = 150; s.rs2 = 130; s.head = 10 + 3 * Math.sin(T * 3); s.ly = -4; s.lx = 3; s.mouth = "flat"; },
    shrug(s, u, T, p) { const k = Math.sin(Math.min(1, u * 3) * Math.PI / 2); s.rs1 = 70 * k; s.rs2 = -80 * k; s.ls1 = 70 * k; s.ls2 = -80 * k; s.head = -10 * k; s.headY = 4 * k; s.eyes = "worried"; s.mouth = "flat"; },
    cheer(s, u, T, p) { s.rs1 = 165; s.rs2 = 10 * Math.sin(T * 20); s.ls1 = 165; s.ls2 = 10 * Math.sin(T * 20 + 1); s.eyes = "happy"; s.mouth = "grin"; s.earL = s.earR = 10; },
    facepalm(s, u, T, p) { const k = ease(u * 4); s.rs1 = lerp(10, 165, k); s.rs2 = lerp(0, 155, k); s.head = 14 * k; s.eyes = "closed"; s.mouth = "wobble"; s.earL = s.earR = -25 * k; },
    hips(s, u, T, p) { s.rs1 = 40; s.rs2 = -130; s.ls1 = 40; s.ls2 = -130; s.head = -6; },
    cover(s, u, T, p) { s.rs1 = 150; s.rs2 = 160; s.ls1 = 150; s.ls2 = 160; s.eyes = "closed"; s.blush = 1; },
    jump(s, u, T, p) { const h = p.h || 150; if (u < .15) { const k = u / .15; s.sx = 1 + .18 * k; s.sy = 1 - .2 * k; } else if (u < .85) { const k = (u - .15) / .7; s.y0 += -h * 4 * k * (1 - k) * s.scale / 2.5; s.sx = .92; s.sy = 1.1; s.lift = 4 * k * (1 - k); s.rl = -20; s.ll = 20; s.rs1 = 140; s.ls1 = 140; } else { const k = (u - .85) / .15; s.sx = 1.15 - .15 * k; s.sy = .85 + .15 * k; } },
    shake(s, u, T, p) { s.x += 10 * Math.sin(T * 60) * s.scale / 2.5; s.eyes = "worried"; s.mouth = "wobble"; },
    nod(s, u, T, p) { s.head += 9 * Math.sin(T * 14); },
    no(s, u, T, p) { s.head += 0; s.lx = 5 * Math.sin(T * 16); s.rot += 4 * Math.sin(T * 16); },
    tilt(s, u, T, p) { s.head = (p.deg || 14) * ease(u * 3); },
    fall(s, u, T, p) { const k = ease(u * 2.5); s.rot = -88 * k * s.dir; s.eyes = "dizzy"; s.mouth = "o"; s.rs1 = 150 * k; s.ls1 = 120 * k; },
    spin(s, u, T, p) { s.sx = Math.cos(u * Math.PI * 4); },
    lean(s, u, T, p) { s.rot = (p.deg || 10) * ease(u * 3); },
    look(s, u, T, p) { s.lx = p.lx || 0; s.ly = p.ly || 0; },
    expr(s, u, T, p) { if (p.eyes) s.eyes = p.eyes; if (p.mouth) s.mouth = p.mouth; if (p.blush !== undefined) s.blush = p.blush; },
    turn(s, u, T, p) { s.dir = p.dir; },
    move(s, u, T, p) { s.x = lerp(p.x0, p.x1, ease(u)); if (p.y0 !== undefined) s.y = lerp(p.y0, p.y1, ease(u)); },
    sweat(s, u, T, p) { const y = -60 + 60 * ((T * 1.2) % 1); s.extra = (s.extra || "") + `<path d="M46,${y} q8,14 0,20 q-8,-6 0,-20Z" fill="#7FD4FF" stroke="${N}" stroke-width="2"/>`; },
    sparkle(s, u, T, p) { const k = (Math.sin(T * 8) + 1) / 2; s.extra = (s.extra || "") + `<text x="52" y="-70" font-size="${22 + 10 * k}">✨</text><text x="-86" y="-40" font-size="${16 + 8 * (1 - k)}">✨</text>`; },
    angry(s, u, T, p) { s.eyes = "angry"; s.extra = (s.extra || "") + `<text x="34" y="-64" font-size="${26 + 6 * Math.sin(T * 12)}">💢</text>`; s.x += 3 * Math.sin(T * 50); },
    qmark(s, u, T, p) { s.extra = (s.extra || "") + `<text x="40" y="${-74 + 4 * Math.sin(T * 6)}" font-size="34" font-weight="900" fill="${N}">?</text>`; },
    slump(s, u, T, p) { const k = ease(u * 4); s.head = 14 * k; s.headY = 8 * k; s.rs1 = 4; s.ls1 = 4; s.earL = s.earR = -28 * k; s.eyes = "sad"; s.mouth = "sad"; s.sy = 1 - .05 * k; s.sx = 1 + .03 * k; s.breath *= .3; },
    dance(s, u, T, p) { const ph = T * 2.2 * Math.PI * 2; s.rot = 9 * Math.sin(ph); s.y0 += -22 * Math.abs(Math.sin(ph)) * s.scale / 2.4; s.rs1 = 150 + 20 * Math.sin(ph); s.rs2 = -40; s.ls1 = 60 - 30 * Math.sin(ph); s.ls2 = -90; s.rl = 20 * Math.sin(ph); s.ll = -20 * Math.cos(ph); s.eyes = "happy"; s.mouth = "grin"; s.head = -8 * Math.sin(ph); },
    laugh(s, u, T, p) { s.eyes = "happy"; s.mouth = "grin"; s.open = Math.max(s.open, .45 + .4 * Math.abs(Math.sin(T * 14))); s.y0 += -6 * Math.abs(Math.sin(T * 14)); s.rs1 = 40; s.rs2 = -120; s.ls1 = 40; s.ls2 = -120; s.head = -8; s.extra = (s.extra || "") + `<text x="44" y="-70" font-size="26" font-weight="900" fill="${N}">HA</text>`; },
    stop(s, u, T, p) { s.ls1 = 92; s.ls2 = -70; s.eyes = "wide"; s.mouth = "o"; },
    heart(s, u, T, p) { s.extra = (s.extra || "") + `<text x="40" y="${-70 - 30 * ((T * .8) % 1)}" font-size="28" opacity="${1 - (T * .8) % 1}">💗</text>`; },
  };

  let CH, ACTS, ENV, FPS;
  window.setupRig = (chars, acts, env, fps) => { CH = chars; ACTS = acts; ENV = env; FPS = fps; };
  window.render = t => {
    const layer = document.getElementById("rig");
    let svg = "";
    for (const [id, c] of Object.entries(CH)) {
      if (t < (c.in || 0) || t > (c.out || 1e9)) continue;
      if (c.hide && c.hide.some(([a, b]) => t >= a && t < b)) continue;
      const s = { x: c.x, y: c.y, y0: 0, rot: 0, sx: 1, sy: 1, scale: c.scale || 2.4, dir: c.dir || 1, head: 0, headY: 0, earL: 0, earR: 0,
        rs1: 12, rs2: 0, ls1: 12, ls2: 0, rl: 0, ll: 0, tail: 0, lx: 0, ly: 0, eyes: c.eyes || "normal", mouth: c.mouth || "smile", open: 0, blush: 0, blink: 0, breath: 0, lift: 0, extra: "" };
      // idle life
      s.breath = Math.sin(t * 2.4 + c.x) ; s.tail = 8 * Math.sin(t * 4 + c.x * .01); s.earL = 4 * Math.sin(t * 1.7); s.earR = 4 * Math.sin(t * 1.9 + 1);
      const bp = (t + (c.x % 3)) % 3.6; s.blink = bp < .12 ? Math.sin(bp / .12 * Math.PI) : 0;
      s.rs1 += 3 * Math.sin(t * 2.4); s.ls1 += 3 * Math.sin(t * 2.4 + .5);
      for (const a of ACTS) {
        if (a.c !== id || t < a.t0 || t > a.t1) continue;
        const u = (t - a.t0) / Math.max(.001, a.t1 - a.t0);
        const base = Object.assign({}, s);
        ACT[a.a](s, u, t - a.t0, a.p || {});
        const bi = a.blend === undefined ? .12 : a.blend;
        const w = Math.min(1, (t - a.t0) / bi, (a.t1 - t) / bi);
        if (w < 1 && !["walk", "run", "move", "turn", "expr", "sweat", "sparkle", "angry", "qmark", "heart", "jump", "fall", "spin"].includes(a.a)) {
          for (const k of ["rs1", "rs2", "ls1", "ls2", "head", "headY", "rot", "lx", "ly", "rl", "ll"]) s[k] = lerp(base[k], s[k], ease(w));
        }
      }
      const env = ENV[id]; if (env) { const f = Math.floor(t * FPS); s.open = Math.max(s.open, env[f] || 0); s.head += 5 * s.open * Math.sin(t * 9); s.earL += 6 * s.open; s.earR += 6 * s.open; }
      svg += drawChar(c, s);
    }
    layer.innerHTML = svg;
  };
})();
