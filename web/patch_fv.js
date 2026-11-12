/* ============ v65.34 · KÊNH YOUTUBE FuryVocab: khung "Bài học mỗi ngày cùng Fury" ở cuối trang chủ (bấm mới tải video, nhẹ web), nút Đăng ký kênh, liên kết ở chân trang, khai báo kênh cho Google ============ */
(function(){
const YT="https://www.youtube.com/@FuryVocab",SUB=YT+"?sub_confirmation=1",PL="UUKyxbU2G8CaFDUUwxGij0vA";
const st=document.createElement("style");st.textContent=`
.fvyt{margin-top:26px;background:#fff;border:2px solid var(--pink,#FF5CB8);border-radius:24px;padding:20px;box-shadow:0 8px 24px rgba(255,92,184,.15)}
.fvyt .fvh{display:flex;gap:14px;align-items:center}
.fvyt .fvlogo{position:relative;width:64px;height:64px;border-radius:18px;background:#FFF3E6;border:2px solid var(--pink,#FF5CB8);display:flex;align-items:center;justify-content:center;flex-shrink:0}.fvyt .fvlogo svg{width:58px;height:auto}.fvyt .fvlogo i{position:absolute;right:-6px;bottom:-6px;width:24px;height:24px;border-radius:7px;background:#FF0033;color:#fff;font-style:normal;font-size:11px;display:flex;align-items:center;justify-content:center}
.fvyt h3{margin:0;font-size:calc(20px*var(--fz,1))}
.fvyt p{margin:4px 0 0;opacity:.8;font-size:calc(14px*var(--fz,1))}
.fvyt .fvv{margin-top:14px;aspect-ratio:16/9;border-radius:18px;overflow:hidden;background:linear-gradient(135deg,var(--pink,#FF5CB8),var(--deep,#D93A96))}
.fvyt .fvv iframe{width:100%;height:100%;border:0;display:block}
.fvyt .fvplay{width:100%;height:100%;border:0;background:none;color:#fff;cursor:pointer;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;font:inherit}
.fvyt .fvplay b{width:76px;height:76px;border-radius:50%;background:#fff;color:#FF0033;display:flex;align-items:center;justify-content:center;font-size:30px;box-shadow:0 6px 18px rgba(0,0,0,.2)}
.fvyt .fvplay span{font-weight:800;font-size:calc(16px*var(--fz,1))}
.fvyt .fvb{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px}
.fvyt .fvsub{background:#FF0033!important;color:#fff!important}
.fvyt .fvall{background:#fff!important;color:var(--deep,#D93A96)!important;border:2px solid var(--pink,#FF5CB8)}
footer .fvft{color:inherit;font-weight:700;text-decoration:none;white-space:nowrap}`;
document.head.appendChild(st);
function fy(){try{if(typeof FURY!=="undefined"&&FURY.svg)return FURY.svg("wave");if(typeof fury==="function")return fury("wave")}catch(e){}return "🦊"}
function box(){
 return '<section id="fvYT" class="fvyt"><div class="fvh"><span class="fvlogo">'+fy()+'<i>▶</i></span><div><h3>'+T("Bài học mỗi ngày cùng Fury","Daily lessons with Fury")+'</h3><p>'+T("Từ vựng có hình, phát âm IPA, mẫu câu dùng ngay. Video mới mỗi ngày trên YouTube.","Picture vocabulary, IPA pronunciation, phrases you can use today. New videos every day on YouTube.")+'</p></div></div>'
 +'<div class="fvv"><button class="fvplay" data-fvyt="1" type="button"><b>▶</b><span>'+T("Xem video mới nhất","Watch the latest videos")+'</span></button></div>'
 +'<div class="fvb"><a class="btn fvsub" href="'+SUB+'" target="_blank" rel="noopener">🔔 '+T("Đăng ký kênh","Subscribe")+' @FuryVocab</a><a class="btn fvall" href="'+YT+'/shorts" target="_blank" rel="noopener">'+T("Xem tất cả video ngắn","See all Shorts")+'</a></div></section>'}
function inject(){
 try{
  const v=document.getElementById("view"),old=document.getElementById("fvYT");
  if(tab==="home"){if(v&&!old)v.insertAdjacentHTML("beforeend",box())}else if(old)old.remove();
  const f=document.querySelector("footer");
  if(f&&!f.querySelector(".fvft"))f.insertAdjacentHTML("beforeend",' · <a class="fvft" href="'+YT+'" target="_blank" rel="noopener">▶ YouTube @FuryVocab</a>');
 }catch(e){}
}
document.addEventListener("click",e=>{
 const b=e.target.closest&&e.target.closest("[data-fvyt]");if(!b)return;
 const w=b.parentNode;if(!w||w.querySelector("iframe"))return;e.preventDefault();
 w.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/videoseries?list='+PL+'&rel=0&autoplay=1" title="FuryVocab" allow="autoplay;encrypted-media;picture-in-picture" allowfullscreen></iframe>'});
const _rFV=render;render=function(){const r=_rFV.apply(this,arguments);inject();return r};
inject();setTimeout(inject,1500);
try{const ld=document.createElement("script");ld.type="application/ld+json";ld.textContent=JSON.stringify({"@context":"https://schema.org","@type":"Organization","name":"Fast & Furious English","url":"https://english.fastfuriousmarkets.com","sameAs":[YT,"https://t.me/jjgrowth"]});document.head.appendChild(ld)}catch(e){}
})();
