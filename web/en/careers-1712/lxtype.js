/* ============ v69 · GÕ CÂU GIAO TIẾP cho các khóa ngoại ngữ (Trung, Tây Ban Nha, Mã Lai, Hàn và mọi khóa khác) ============
   Cách học giống bên tiếng Anh: đọc nghĩa, gõ lại cả câu bằng ngôn ngữ đang học, Enter để kiểm tra.
   Chữ Hán, Hangul, Kana, Thái, Kirin: gõ chữ gốc hoặc phiên âm Latin (pinyin không cần dấu thanh).
   Ngôn ngữ chữ Latin: gõ thiếu dấu vẫn tính đúng nhưng nhắc lại dấu. Câu gõ sai vào "Từ sai cần ôn" và lịch ôn của khóa. */
(function(){"use strict";
if(typeof lxItems!=="function"||typeof NEW==="undefined")return;
const TY={q:[],i:0,res:[],fb:null,ui:"",listen:false,hint:0};
const strip=s=>String(s||"").normalize("NFD").replace(/[\u0300-\u036f]/g,"").normalize("NFC");
const clean=s=>String(s||"").toLowerCase().replace(/[\s.,!?¿¡;:"'“”‘’()\[\]«»。，！？、；：…·\-–—]/g,"");
const ipaLike=r=>/^\s*\//.test(r||"");
function lev(a,b){if(a===b)return 0;const m=a.length,n=b.length;if(!m)return n;if(!n)return m;let p=Array(n+1).fill(0).map((_,j)=>j);for(let i=1;i<=m;i++){const c=[i];for(let j=1;j<=n;j++)c[j]=Math.min(p[j]+1,c[j-1]+1,p[j-1]+(a[i-1]===b[j-1]?0:1));p=c}return p[n]}
function grade(it,you){
 const L=LXL[lxCode]||{},t=clean(it.t),y=clean(you);
 const romOk=!L.lat&&it.r&&!ipaLike(it.r)&&it.r!==it.t;
 if(!y)return{ok:false,near:false};
 if(y===t)return{ok:true,exact:true};
 if(romOk){const r=clean(strip(it.r)).replace(/ü/g,"u"),yy=clean(strip(you)).replace(/ü|v/g,"u");if(yy===r)return{ok:true,rom:true}}
 if(L.lat!==false&&clean(strip(you))===clean(strip(it.t)))return{ok:true,accent:true};
 const base=romOk&&!/[^\x00-\x7f]/.test(you)?clean(strip(it.r)):t,dist=lev(romOk&&!/[^\x00-\x7f]/.test(you)?clean(strip(you)):y,base);
 return{ok:false,near:base.length>3&&dist/base.length<=0.2};
}
function pick(ui){const p=lxP(),today=gToday();let items=lxItems("p");if(ui!==""&&ui!==undefined)items=items.filter(x=>x.u===+ui);
 const due=items.filter(x=>p.s[x.k]&&p.s[x.k][1]<=today),fresh=items.filter(x=>!p.s[x.k]),rest=items.filter(x=>p.s[x.k]&&p.s[x.k][1]>today);
 const sh=a=>a.sort(()=>Math.random()-.5);return sh(due).concat(fresh,sh(rest)).slice(0,8).map(x=>x.k)}
function start(ui,listen){TY.ui=ui===undefined?"":ui;TY.q=pick(TY.ui);TY.i=0;TY.res=[];TY.fb=null;TY.hint=0;TY.listen=!!listen;lxV="type";render();window.scrollTo({top:0});if(TY.listen)setTimeout(()=>{const it=lxByKey(TY.q[0]);if(it)lxSay(it.t,0.85)},250)}
function wordsIn(it){const W=lxItems("w"),s=it.t.toLowerCase(),cjk=lxCJK(it.t),out=[],seen={};
 W.slice().sort((a,b)=>b.t.length-a.t.length).forEach(w=>{const k=w.t.toLowerCase().replace(/[.!?¿¡]/g,"").trim();if(!k||seen[k]||out.length>=6)return;
  const hit=cjk?(k.length>=1&&s.indexOf(k)>=0&&k.length<s.length):new RegExp("(^|[^\\p{L}])"+k.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+"($|[^\\p{L}])","u").test(s);
  if(hit&&clean(k)!==clean(s)&&!out.some(o=>o.t.toLowerCase().indexOf(k)>=0)){seen[k]=1;out.push(w)}});return out}
function view(){
 const L=LXL[lxCode]||{};
 if(!TY.q.length)return lxBack()+'<p class="sub">'+T("Khóa này chưa có mẫu câu để gõ.","This course has no phrases to type yet.")+'</p>';
 if(TY.i>=TY.q.length){const ok=TY.res.filter(x=>x).length,sc=Math.round(ok*100/TY.res.length);
  return'<div class="panel" style="text-align:center"><div style="font-size:calc(48px*var(--fz,1))">'+(sc>=80?"🎉":"💪")+'</div><h2>'+ok+'/'+TY.res.length+'</h2><p>'+T("Gõ lại cả câu giúp nhớ trật tự từ, chính tả và cách dùng thật. Câu sai đã vào lịch ôn.","Typing whole sentences locks in word order, spelling and real use. Missed ones are in your review.")+'</p><p><button class="btn" data-lxt="again">▶ '+T("Gõ thêm 8 câu","Type 8 more")+'</button> <button class="chip" data-lxt="mode">'+(TY.listen?"📖 "+T("Đọc nghĩa rồi gõ","Read the meaning, then type"):"👂 "+T("Nghe rồi gõ","Listen, then type"))+'</button> <button class="chip" data-lx="go" data-a="home">'+T("Về trang khóa học","Course home")+'</button></p></div>'}
 const it=lxByKey(TY.q[TY.i]),fb=TY.fb,romOk=!L.lat&&it.r&&!ipaLike(it.r)&&it.r!==it.t;
 let h='<p><button class="chip" data-lx="go" data-a="home">✕</button> <span class="sub">⌨️ '+T("Gõ câu giao tiếp","Type the sentence")+' '+(TY.i+1)+'/'+TY.q.length+'</span></p><div class="panel lxdet">';
 h+=TY.listen?'<p><button class="btn" data-lxt="play">🔊 '+T("Nghe","Play")+'</button> <button class="chip" data-lxt="play" data-slow="1">🐢 '+T("Chậm","Slow")+'</button></p><p class="sub">'+T("Nghe rồi gõ lại cả câu.","Listen, then type the whole sentence.")+'</p>'
  :'<p class="sub">'+T("Gõ câu này bằng "+(L.vi||""),"Type this in "+(L.en||""))+'</p><div class="lxbig" style="font-size:calc(24px*var(--fz,1));line-height:1.35">'+esc(lxMean(it))+'</div>';
 if(!fb){
  if(TY.hint){const src=romOk?it.r:it.t,ws=src.split(/\s+/);h+='<p class="lxrom">💡 '+esc(ws.map((w,i)=>i<TY.hint?w:w.replace(/[^\s.,!?¿¡。，！？]/g,"_")).join(" "))+'</p>'}
  h+='<p><input id="lxtin" class="lxin" autocomplete="off" autocapitalize="off" spellcheck="false" lang="'+esc((L.tts||"").slice(0,2))+'" placeholder="'+esc(romOk?T("Gõ chữ gốc hoặc phiên âm ("+(lxCode==="zh"?"pinyin, không cần dấu":"Latin")+")","Original script or romanization ("+(lxCode==="zh"?"pinyin, no tone marks needed":"Latin")+")"):T("Gõ cả câu","Type the whole sentence"))+'" style="width:100%"></p>'
   +'<p><button class="btn" data-lxt="check">'+T("Kiểm tra","Check")+' ↵</button> <button class="chip" data-lxt="hint">💡 '+T("Gợi ý từng từ","Reveal a word")+'</button> <button class="chip" data-lxt="idk">'+T("Xem đáp án","Show answer")+'</button>'+(TY.listen?'':' <button class="chip" data-lxt="play">🔊</button>')+'</p>';
 }else{
  const ws=wordsIn(it);
  h+='<div class="lxfb '+(fb.ok?"ok":"bad")+'"><b>'+(fb.ok?(fb.accent?"✓ "+T("Đúng, nhớ thêm dấu","Correct, mind the accents"):fb.rom?"✓ "+T("Đúng phiên âm. Thử gõ cả chữ gốc nhé","Right romanization. Try the original script too"):"✓ "+T("Chính xác!","Exactly right!")):fb.idk?T("Đáp án","Answer"):fb.near?T("Gần đúng, xem lại chỗ khác","Almost, check the difference"):"✗ "+T("Chưa đúng","Not quite"))+'</b>'
   +'<div class="lxbig" style="font-size:calc(26px*var(--fz,1));line-height:1.35">'+esc(it.t)+'</div>'+(it.r&&it.r!==it.t?'<div class="lxrom">'+esc(it.r)+'</div>':'')+'<p>'+esc(lxMean(it))+'</p>'
   +(fb.you&&!fb.exact?'<p class="sub">'+T("Bạn gõ","You typed")+': '+(fb.ok?esc(fb.you):'<s>'+esc(fb.you)+'</s>')+'</p>':'')+'</div>'
   +(ws.length?'<div class="panel" style="margin-top:10px"><b>🧩 '+T("Từ trong câu","Words in this sentence")+'</b>'+ws.map(w=>'<div style="display:flex;align-items:center;gap:10px;padding:8px 0;border-top:1px solid var(--line)"><button class="chip" data-lx="say" data-t="'+esc(w.t)+'" aria-label="🔊">🔊</button><b style="font-size:calc(18px*var(--fz,1))">'+esc(w.t)+'</b>'+(w.r&&w.r!==w.t&&!ipaLike(w.r)?'<span class="lxrom">'+esc(w.r)+'</span>':'')+'<span style="margin-left:auto;text-align:right">'+esc(lxMean(w))+'</span></div>').join("")+'</div>':'')
   +'<p><button class="btn" data-lxt="next">'+(TY.i+1<TY.q.length?T("Câu tiếp","Next"):T("Xem kết quả","See results"))+' ↵</button> <button class="chip" data-lxt="play">🔊 '+T("Nghe lại","Play again")+'</button> <button class="chip" data-lxt="play" data-slow="1">🐢</button></p>';
 }
 return h+'</div>';
}
function check(idk){const it=lxByKey(TY.q[TY.i]),inp=document.getElementById("lxtin"),you=idk?"":(inp?inp.value.trim():"");
 if(!idk&&!you){inp&&inp.focus();return}
 const g=idk?{ok:false}:grade(it,you);TY.fb=Object.assign({you,idk:!!idk},g);
 lxGrade({q:TY.q,i:TY.i,res:TY.res},!!g.ok);if(g.ok)lxMark(g.exact?3:2);else lxMark(0);
 render();setTimeout(()=>lxSay(it.t,0.85),120)}
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-lxt]");if(!b)return;e.preventDefault();e.stopPropagation();const a=b.dataset.lxt;
 if(a==="start"){start(b.dataset.u,b.dataset.l==="1");return}
 if(a==="again"){start(TY.ui,TY.listen);return}
 if(a==="mode"){start(TY.ui,!TY.listen);return}
 if(a==="check"){check(false);return}
 if(a==="idk"){check(true);return}
 if(a==="hint"){TY.hint++;render();const i=document.getElementById("lxtin");if(i)i.focus();return}
 if(a==="play"){const it=lxByKey(TY.q[TY.i]);if(it)lxSay(it.t,b.dataset.slow?0.55:0.85);return}
 if(a==="next"){TY.i++;TY.fb=null;TY.hint=0;render();window.scrollTo({top:0});if(TY.listen&&TY.i<TY.q.length)setTimeout(()=>{const it=lxByKey(TY.q[TY.i]);if(it)lxSay(it.t,0.85)},200);return}
},true);
document.addEventListener("keydown",e=>{if(e.key!=="Enter"||e.isComposing||typeof lxV==="undefined"||lxV!=="type"||tab!=="world")return;
 const b=document.querySelector(TY.fb?'[data-lxt="next"]':'[data-lxt="check"]');if(b){e.preventDefault();b.click()}});
const _rw=NEW.world;NEW.world=function(){if(typeof lxCode!=="undefined"&&lxCode&&lxV==="type"&&lxC())return view();return _rw.apply(this,arguments)};
const _rr=render;render=function(){_rr.apply(this,arguments);if(tab==="world"&&lxV==="type"&&!TY.fb){const i=document.getElementById("lxtin");if(i&&document.activeElement!==i)try{i.focus({preventScroll:true})}catch(x){}}};
/* lối vào: trang khóa học và từng chủ đề mẫu câu */
const tile=()=>'<div class="panel" style="margin:12px 0;display:flex;gap:12px;align-items:center;flex-wrap:wrap"><div style="font-size:calc(30px*var(--fz,1))">⌨️</div><div style="flex:1;min-width:180px"><b>'+T("Gõ câu giao tiếp","Type everyday sentences")+'</b><br><small class="sub">'+T("Đọc nghĩa, gõ lại cả câu. Câu sai tự vào lịch ôn.","Read the meaning, type the whole sentence. Misses go into review.")+'</small></div><button class="btn" data-lxt="start">▶ '+T("Gõ 8 câu","Type 8")+'</button> <button class="chip" data-lxt="start" data-l="1">👂 '+T("Nghe rồi gõ","Listen and type")+'</button></div>';
const _lh=lxHome;lxHome=function(){const h=_lh.apply(this,arguments);if(!lxC()||!lxItems("p").length)return h;const k=h.indexOf('<div class="stats">');return k<0?h+tile():h.slice(0,k)+tile()+h.slice(k)};
const _lt=lxTopic;lxTopic=function(){const h=_lt.apply(this,arguments);const t=lxA.t||{};if(t.kind!=="p")return h;const k=h.indexOf('data-lx="dictT"');if(k<0)return h;const s=h.lastIndexOf("<button",k);return h.slice(0,s)+'<button class="chip" data-lxt="start" data-u="'+t.ui+'">⌨️ '+T("Gõ câu","Type it")+'</button> '+h.slice(s)};
})();
