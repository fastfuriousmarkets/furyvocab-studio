/* Fury động: linh vật Fast & Furious dùng chung cho fastfuriousmarkets.com và english.fastfuriousmarkets.com
 *
 * Cách dùng:
 *   <script src="https://fastfuriousmarkets.com/assets/fury.js" defer></script>
 *   <ff-fury pose="wave" size="120" say="Chào bạn!"></ff-fury>
 *
 * Tư thế (pose): wave, point, think, warn, yay, oops, listen, speak
 * size: chiều rộng tính bằng px (mặc định 120)
 * say: chữ trong bong bóng thoại (bỏ trống thì không hiện)
 * flip: thêm thuộc tính flip để Fury quay sang trái
 *
 * JavaScript:
 *   el.react("yay")         đổi tư thế 1,6 giây rồi trở lại tư thế cũ
 *   el.react("oops", 2000)  đổi trong 2 giây
 *   el.pose = "listen"      đổi hẳn
 *
 * Tự dừng khi ra khỏi màn hình, tôn trọng chế độ giảm chuyển động của máy.
 */
(function () {
  if (window.customElements && customElements.get("ff-fury")) return;

  var P = "#FF5CB8", C = "#FFF3E6", N = "#04213F", D = "#D93A96";
  var POSES = ["wave", "point", "think", "warn", "yay", "oops", "listen", "speak"];

  function arm(d, hx, hy, cls) {
    return '<g' + (cls ? ' class="' + cls + '"' : "") + '><path d="' + d + '" fill="none" stroke="' + N + '" stroke-width="20" stroke-linecap="round"/>' +
      '<path d="' + d + '" fill="none" stroke="' + P + '" stroke-width="14" stroke-linecap="round"/>' +
      '<circle cx="' + hx + '" cy="' + hy + '" r="9" fill="' + C + '" stroke="' + N + '" stroke-width="2.5"/></g>';
  }
  var REST_L = arm("M-34,22 Q-34,44 -14,50", -12, 50);
  var REST_R = arm("M34,22 Q34,44 14,50", 12, 50);

  var EYES = {
    normal: '<g class="blink"><circle cx="-18" cy="-18" r="7" fill="' + N + '"/><circle cx="18" cy="-18" r="7" fill="' + N + '"/><circle cx="-16" cy="-20" r="2.5" fill="#fff"/><circle cx="20" cy="-20" r="2.5" fill="#fff"/></g>',
    right: '<g class="blink"><circle cx="-12" cy="-18" r="7" fill="' + N + '"/><circle cx="24" cy="-18" r="7" fill="' + N + '"/><circle cx="-9" cy="-20" r="2.5" fill="#fff"/><circle cx="27" cy="-20" r="2.5" fill="#fff"/></g>',
    up: '<g class="blink"><circle cx="-15" cy="-23" r="7" fill="' + N + '"/><circle cx="21" cy="-23" r="7" fill="' + N + '"/><circle cx="-13" cy="-26" r="2.5" fill="#fff"/><circle cx="23" cy="-26" r="2.5" fill="#fff"/></g>',
    serious: '<circle cx="-18" cy="-17" r="7" fill="' + N + '"/><circle cx="18" cy="-17" r="7" fill="' + N + '"/><circle cx="-16" cy="-19" r="2.5" fill="#fff"/><circle cx="20" cy="-19" r="2.5" fill="#fff"/>' +
      '<path d="M-29,-32 L-9,-27 M9,-27 L29,-32" stroke="' + N + '" stroke-width="3.5" stroke-linecap="round"/>',
    happy: '<path d="M-27,-15 Q-18,-27 -9,-15 M9,-15 Q18,-27 27,-15" fill="none" stroke="' + N + '" stroke-width="4" stroke-linecap="round"/>',
    calm: '<path d="M-27,-18 Q-18,-10 -9,-18 M9,-18 Q18,-10 27,-18" fill="none" stroke="' + N + '" stroke-width="4" stroke-linecap="round"/>',
    sad: '<circle cx="-18" cy="-15" r="6" fill="' + N + '"/><circle cx="18" cy="-15" r="6" fill="' + N + '"/><circle cx="-16" cy="-17" r="2" fill="#fff"/><circle cx="20" cy="-17" r="2" fill="#fff"/>' +
      '<path d="M-28,-26 L-10,-31 M10,-31 L28,-26" stroke="' + N + '" stroke-width="3.5" stroke-linecap="round"/>'
  };
  var MOUTH = {
    smile: '<path d="M-9,10 Q0,18 9,10" fill="none" stroke="' + N + '" stroke-width="3" stroke-linecap="round"/>',
    open: '<path d="M-10,9 Q0,24 10,9 Z" fill="' + D + '" stroke="' + N + '" stroke-width="2.5" stroke-linejoin="round"/>',
    small: '<ellipse cx="0" cy="13" rx="4.5" ry="5" fill="' + D + '" stroke="' + N + '" stroke-width="2.5"/>',
    flat: '<path d="M-7,13 L7,12" stroke="' + N + '" stroke-width="3" stroke-linecap="round"/>',
    wobble: '<path d="M-10,14 Q-5,9 0,14 Q5,19 10,14" fill="none" stroke="' + N + '" stroke-width="3" stroke-linecap="round"/>',
    talk: '<g class="talk"><ellipse cx="0" cy="13" rx="8" ry="7" fill="' + D + '" stroke="' + N + '" stroke-width="2.5"/></g>'
  };

  /* mỗi tư thế: mắt, miệng, phần sau lưng (vẽ trước thân), phần trước (vẽ sau đầu), phần trên đầu */
  var DEF = {
    wave: { e: "normal", m: "smile", front: REST_L + arm("M34,24 Q60,0 66,-40", 66, -44, "waver") + '<text class="spark" x="78" y="-58" font-size="18">✨</text>' },
    point: { e: "right", m: "smile", front: REST_L + '<g class="poke">' + arm("M34,22 Q66,18 92,6", 95, 4) +
      '<path d="M112,4 l14,0 m-6,-6 l6,6 l-6,6" fill="none" stroke="#0A5EB0" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>' },
    think: { e: "up", m: "flat", front: REST_L + arm("M34,26 Q48,40 22,30", 22, 28) +
      '<g class="bob"><circle cx="58" cy="-48" r="4" fill="#fff" stroke="' + N + '" stroke-width="2"/><circle cx="70" cy="-62" r="6" fill="#fff" stroke="' + N + '" stroke-width="2"/>' +
      '<circle cx="92" cy="-86" r="18" fill="#fff" stroke="' + N + '" stroke-width="2.5"/><text x="92" y="-78" font-size="24" font-weight="900" text-anchor="middle" fill="#0A5EB0" font-family="Inter,sans-serif">?</text></g>' },
    warn: { e: "serious", m: "small", front: REST_L + '<g class="sign">' + '<line x1="62" y1="-30" x2="62" y2="-62" stroke="#8B5A2B" stroke-width="5" stroke-linecap="round"/>' +
      '<path d="M62,-112 L92,-62 L32,-62 Z" fill="#F5B400" stroke="' + N + '" stroke-width="3" stroke-linejoin="round"/>' +
      '<text x="62" y="-68" font-size="30" font-weight="900" text-anchor="middle" fill="' + N + '" font-family="Inter,sans-serif">!</text>' + arm("M34,22 Q58,4 60,-26", 62, -30) + '</g>' },
    yay: { e: "happy", m: "open", jump: 1, front: arm("M34,22 Q52,-8 48,-50", 48, -54) + arm("M-34,22 Q-52,-8 -48,-50", -48, -54),
      top: '<g class="conf"><rect class="cf" x="-90" y="-110" width="8" height="12" rx="2" fill="' + P + '"/><rect class="cf k2" x="-30" y="-118" width="8" height="12" rx="2" fill="#0A5EB0"/>' +
        '<rect class="cf k3" x="26" y="-114" width="8" height="12" rx="2" fill="#F5B400"/><rect class="cf k4" x="82" y="-118" width="8" height="12" rx="2" fill="#0A8F4E"/><rect class="cf k5" x="-62" y="-122" width="7" height="10" rx="2" fill="#F5B400"/><rect class="cf k6" x="56" y="-124" width="7" height="10" rx="2" fill="' + P + '"/></g>' },
    oops: { e: "sad", m: "wobble", shake: 1, front: REST_L + '<g class="scratch">' + arm("M34,22 Q62,-6 42,-46", 40, -50) + '</g>' +
      '<path class="drop" d="M-50,-44 Q-56,-34 -50,-30 Q-44,-34 -50,-44 Z" fill="#9DD4FF" stroke="' + N + '" stroke-width="2"/>' },
    listen: { e: "calm", m: "smile", nod: 1, head: '<path d="M-52,-18 Q-52,-80 0,-80 Q52,-80 52,-18" fill="none" stroke="' + N + '" stroke-width="7" stroke-linecap="round"/>' +
      '<rect x="-62" y="-32" width="18" height="30" rx="8" fill="#0A5EB0" stroke="' + N + '" stroke-width="2.5"/><rect x="44" y="-32" width="18" height="30" rx="8" fill="#0A5EB0" stroke="' + N + '" stroke-width="2.5"/>',
      front: REST_L + REST_R + '<g class="notes"><text class="nt" x="74" y="-40" font-size="22" fill="#0A5EB0">♪</text><text class="nt n2" x="96" y="-66" font-size="18" fill="' + P + '">♫</text><text class="nt n3" x="66" y="-86" font-size="16" fill="#0A5EB0">♪</text></g>' },
    speak: { e: "normal", m: "talk", front: REST_L + arm("M34,24 Q60,40 82,32", 84, 30) +
      '<g class="waves"><path class="wv1" d="M60,-18 Q68,-8 60,2" fill="none" stroke="#0A5EB0" stroke-width="4" stroke-linecap="round"/><path class="wv2" d="M72,-28 Q86,-8 72,12" fill="none" stroke="#0A5EB0" stroke-width="4" stroke-linecap="round"/><path class="wv3" d="M84,-38 Q104,-8 84,22" fill="none" stroke="#0A5EB0" stroke-width="4" stroke-linecap="round"/></g>' }
  };

  function svg(pose) {
    var d = DEF[pose] || DEF.wave;
    return '<svg viewBox="-130 -130 260 230" role="img" aria-label="Fury" xmlns="http://www.w3.org/2000/svg">' +
      '<ellipse class="sh" cx="0" cy="92" rx="62" ry="8" fill="' + N + '" opacity=".12"/>' +
      '<g class="all' + (d.jump ? " jump" : "") + (d.shake ? " shake" : "") + '">' +
      '<g class="tail"><path d="M-60,40 C-120,40 -120,-30 -78,-48 C-84,-10 -60,10 -40,14 Z" fill="' + P + '" stroke="' + N + '" stroke-width="3"/><path d="M-104,-12 C-96,-8 -88,-14 -84,-24" fill="none" stroke="' + C + '" stroke-width="7" stroke-linecap="round"/></g>' +
      '<ellipse cx="0" cy="38" rx="42" ry="46" fill="' + P + '" stroke="' + N + '" stroke-width="3"/><ellipse cx="0" cy="48" rx="26" ry="32" fill="' + C + '"/>' +
      '<g class="head' + (d.nod ? " nod" : "") + '">' +
      '<polygon points="-44,-34 -38,-82 -8,-52" fill="' + P + '" stroke="' + N + '" stroke-width="3" stroke-linejoin="round"/><polygon points="44,-34 38,-82 8,-52" fill="' + P + '" stroke="' + N + '" stroke-width="3" stroke-linejoin="round"/>' +
      '<polygon points="-36,-48 -34,-68 -20,-54" fill="' + D + '"/><polygon points="36,-48 34,-68 20,-54" fill="' + D + '"/>' +
      '<ellipse cx="0" cy="-14" rx="50" ry="40" fill="' + P + '" stroke="' + N + '" stroke-width="3"/>' +
      '<path d="M-50,-6 Q-24,18 0,6 Q24,18 50,-6 Q30,26 0,24 Q-30,26 -50,-6Z" fill="' + C + '"/>' +
      EYES[d.e] + '<ellipse cx="0" cy="0" rx="7" ry="5" fill="' + N + '"/>' + MOUTH[d.m] +
      '<circle cx="-33" cy="2" r="6" fill="' + D + '" opacity=".35"/><circle cx="33" cy="2" r="6" fill="' + D + '" opacity=".35"/>' +
      (d.head || "") + '</g>' + d.front + '</g>' + (d.top || "") + '</svg>';
  }

  var CSS = ':host{display:inline-block;position:relative;width:120px;line-height:1.3;vertical-align:middle}' +
    ':host([flip]) svg{transform:scaleX(-1)}svg{display:block;width:100%;height:auto;overflow:visible;cursor:pointer}' +
    '.bub{position:relative;background:#fff;color:#04213F;border:2px solid #04213F;border-radius:14px;padding:6px 10px;font:600 13px/1.35 Inter,"Segoe UI",system-ui,sans-serif;margin:0 auto 6px;max-width:220px;width:max-content;text-align:center;box-shadow:0 4px 0 #04213F;animation:pop .35s ease-out both}' +
    '.bub:empty{display:none}.bub:after{content:"";position:absolute;left:50%;bottom:-8px;margin-left:-6px;border:6px solid transparent;border-top-color:#04213F;border-bottom:0}' +
    '.all,.tail,.head,.blink,.waver,.poke,.bob,.sign,.scratch,.drop,.nt,.talk,.wv1,.wv2,.wv3,.cf,.spark{transform-box:fill-box}' +
    '.all{transform-origin:50% 100%;animation:float 3s ease-in-out infinite}' +
    '.all.jump{animation:jump .7s ease-in-out infinite alternate}.all.shake{animation:shake 2.4s ease-in-out infinite}' +
    '.tail{transform-origin:100% 75%;animation:wag 1.2s ease-in-out infinite}' +
    '.blink{transform-origin:50% 50%;animation:blink 4s infinite}' +
    '.head.nod{transform-origin:50% 100%;animation:nod 1.1s ease-in-out infinite}' +
    '.waver{transform-origin:0% 100%;animation:wave .6s ease-in-out infinite alternate}' +
    '.spark{animation:tw 1.2s ease-in-out infinite}' +
    '.poke{animation:poke 1.2s ease-in-out infinite}' +
    '.bob{animation:bob 2s ease-in-out infinite}' +
    '.sign{transform-origin:30% 100%;animation:sign 1.6s ease-in-out infinite}' +
    '.scratch{transform-origin:0% 100%;animation:scr .4s ease-in-out infinite alternate}' +
    '.drop{animation:drop 2s ease-in infinite}' +
    '.nt{animation:note 2.4s ease-out infinite}.nt.n2{animation-delay:.8s}.nt.n3{animation-delay:1.6s}' +
    '.talk{transform-origin:50% 0%;animation:talk .32s ease-in-out infinite alternate}' +
    '.wv1,.wv2,.wv3{animation:wv 1.2s ease-out infinite}.wv2{animation-delay:.2s}.wv3{animation-delay:.4s}' +
    '.cf{animation:conf 1.6s linear infinite}.k2{animation-delay:.3s}.k3{animation-delay:.6s}.k4{animation-delay:.9s}.k5{animation-delay:1.2s}.k6{animation-delay:.45s}' +
    '.hop{animation:hop .45s ease-out}' +
    ':host(.off) svg *{animation-play-state:paused!important}' +
    '@media (prefers-reduced-motion:reduce){*{animation:none!important}}' +
    '@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}' +
    '@keyframes jump{from{transform:translateY(0)}to{transform:translateY(-14px)}}' +
    '@keyframes shake{0%,70%,100%{transform:translateX(0)}74%{transform:translateX(-4px)}78%{transform:translateX(4px)}82%{transform:translateX(-3px)}86%{transform:translateX(3px)}}' +
    '@keyframes wag{0%,100%{transform:rotate(0)}50%{transform:rotate(9deg)}}' +
    '@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}' +
    '@keyframes nod{0%,100%{transform:rotate(-3deg)}50%{transform:rotate(3deg)}}' +
    '@keyframes wave{from{transform:rotate(-8deg)}to{transform:rotate(12deg)}}' +
    '@keyframes tw{0%,100%{opacity:.3;transform:scale(.8)}50%{opacity:1;transform:scale(1.1)}}' +
    '@keyframes poke{0%,100%{transform:translateX(0)}50%{transform:translateX(7px)}}' +
    '@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}' +
    '@keyframes sign{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(5deg)}}' +
    '@keyframes scr{from{transform:rotate(-6deg)}to{transform:rotate(6deg)}}' +
    '@keyframes drop{0%{opacity:0;transform:translateY(-4px)}20%{opacity:1}100%{opacity:0;transform:translateY(16px)}}' +
    '@keyframes note{0%{opacity:0;transform:translate(0,8px)}25%{opacity:1}100%{opacity:0;transform:translate(10px,-22px)}}' +
    '@keyframes talk{from{transform:scaleY(.35)}to{transform:scaleY(1)}}' +
    '@keyframes wv{0%{opacity:0}30%{opacity:1}100%{opacity:0}}' +
    '@keyframes conf{0%{transform:translateY(0) rotate(0);opacity:1}100%{transform:translateY(120px) rotate(300deg);opacity:0}}' +
    '@keyframes pop{from{opacity:0;transform:translateY(6px) scale(.9)}to{opacity:1;transform:none}}' +
    '@keyframes hop{0%{transform:translateY(0)}40%{transform:translateY(-12px)}100%{transform:translateY(0)}}';

  function Fury() { return Reflect.construct(HTMLElement, [], Fury); }
  Fury.prototype = Object.create(HTMLElement.prototype);
  Fury.prototype.constructor = Fury;
  Fury.observedAttributes = ["pose", "size", "say"];

  Fury.prototype.connectedCallback = function () {
    if (!this._r) {
      var r = this._r = this.attachShadow({ mode: "open" });
      r.innerHTML = '<style>' + CSS + '</style><div class="bub" part="bubble"></div><div class="box" part="body"></div>';
      var self = this;
      r.querySelector(".box").addEventListener("click", function () {
        var b = r.querySelector(".box");
        b.classList.remove("hop"); void b.offsetWidth; b.classList.add("hop");
        self.dispatchEvent(new CustomEvent("fury-tap", { bubbles: true }));
      });
    }
    this._draw(); this._size(); this._say();
    if ("IntersectionObserver" in window && !this._io) {
      var me = this;
      this._io = new IntersectionObserver(function (es) { me.classList.toggle("off", !es[0].isIntersecting); });
      this._io.observe(this);
    }
  };
  Fury.prototype.disconnectedCallback = function () { if (this._io) { this._io.disconnect(); this._io = null; } };
  Fury.prototype.attributeChangedCallback = function (n) {
    if (!this._r) return;
    if (n === "pose") this._draw(); else if (n === "size") this._size(); else this._say();
  };
  Fury.prototype._draw = function () {
    var p = this.getAttribute("pose");
    if (POSES.indexOf(p) < 0) p = "wave";
    this._r.querySelector(".box").innerHTML = svg(p);
  };
  Fury.prototype._size = function () {
    var s = parseInt(this.getAttribute("size"), 10);
    this.style.width = (s > 0 ? s : 120) + "px";
  };
  Fury.prototype._say = function () {
    this._r.querySelector(".bub").textContent = this.getAttribute("say") || "";
  };
  Object.defineProperty(Fury.prototype, "pose", {
    get: function () { return this.getAttribute("pose") || "wave"; },
    set: function (v) { this.setAttribute("pose", v); }
  });
  /* Đổi tư thế tạm thời, ví dụ khi người học trả lời đúng hoặc sai */
  Fury.prototype.react = function (pose, ms, say) {
    var me = this;
    if (me._t) clearTimeout(me._t); else { me._base = me.pose; me._baseSay = me.getAttribute("say"); }
    me.pose = pose;
    if (say != null) me.setAttribute("say", say);
    me._t = setTimeout(function () {
      me._t = null; me.pose = me._base;
      if (me._baseSay) me.setAttribute("say", me._baseSay); else me.removeAttribute("say");
    }, ms || 1600);
  };

  customElements.define("ff-fury", Fury);
  window.FuryPoses = POSES.slice();
})();
