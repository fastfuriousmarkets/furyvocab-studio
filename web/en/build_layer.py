import json,sys
sys.path.insert(0,'.')
from dict import D,R,TOPICS
js = r"""<script>/* EN mode cleanup layer: translates leftover Vietnamese UI text, hides Vietnamese glosses for EN learners. Runs only when lang==="en". */
(function(){
var D=%s,R=%s,TP=%s;
var RX=R.map(function(r){return [new RegExp(r[0]),r[1]]});
var VN=/[ăơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]|đ(?=[a-zà-ỹ])|Đ/i;
var VN2=/(^|[\s,(])(và|là|có|câu|tên|ông|bà|ôm|hôn|quên|yêu|gôn|sinh|viên|ôn|ngân|sách|tích|thông|tin|nên|gì|không|người|làm|những|rồi|cũng|này|đã|với|cho|các|một|mình|bạn|cô|dì|chú|chị|em|xem|thêm|rung|chuông|reo|mục)(?=$|[\s,.)?!])/i;
function isVN(s){return VN.test(s)||VN2.test(s)}
function addArr(a){try{a.forEach(function(x){if(x&&typeof x[0]==="string"&&typeof x[1]==="string"&&x[0]!==x[1])D[x[0]]=x[1]})}catch(e){}}
function seed(){try{[ME_TOP,ME_ACC,ME_HAIR,ME_KIND,ME_EYES,ME_MOUTH,ME_MARK,ME_TITLES.map(function(t){return [t[1],t[2]]})].forEach(addArr)}catch(e){}}
var SKIP='.vnroot,#chlist,.chmsg,textarea,input,[contenteditable],[data-noen],[id^="dx"],[id^="sc"],[data-scn],script,style,.lang';
var KEEP='button,a,h1,h2,h3,h4,label,option,.chip,.tag,.btn,b,strong,.step';
window.__enMiss=window.__enMiss||{};
function isEN(){try{return lang==="en"}catch(e){return false}}
function emo(s){return (s.match(/[\u{1F300}-\u{1FAFF}☀-➿▶⏹⏸🔊]/gu)||[]).join(" ")}
function fix(n){
 var v=n.nodeValue;if(!v)return;var p=n.parentElement;if(!p||p.closest(SKIP))return;
 var t=v.trim(),lead=v.match(/^\s*/)[0],tail=v.match(/\s*$/)[0];
 if(D[t]!==undefined){n.nodeValue=lead+D[t]+tail;return}
 if(t.indexOf("＋ Ôn")>=0){t=t.split("＋ Ôn").join("＋ Review");n.nodeValue=lead+t+tail}
 for(var j=0;j<8;j++){var mm=t.match(RX[j][0]);if(mm){n.nodeValue=lead+t.replace(RX[j][0],RX[j][1])+tail;return}}
 if(!isVN(t))return;
 for(var i=0;i<RX.length;i++){var m=t.match(RX[i][0]);if(!m)continue;var rep=RX[i][1];
  if(rep==="TOPIC"){n.nodeValue=lead+"🔒 Finish the topic "+(TP[m[1]]||m[2])+tail;return}
  if(rep==="GLOSSTAIL"){if(!isVN(m[1])){n.nodeValue=lead+m[1]+tail;return}continue}
  t=t.replace(RX[i][0],rep);if(!isVN(t)){n.nodeValue=lead+t+tail;return}}
 if(p.matches(KEEP)){window.__enMiss[t]=1;return}
 n.nodeValue=emo(t)?" "+emo(t)+" ":"";
}
function walk(root){if(!root)return;if(root.nodeType===3){fix(root);return}if(root.nodeType!==1||root.closest&&root.closest(SKIP))return;
 var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT),n,a=[];while(n=w.nextNode())a.push(n);a.forEach(fix)}
var q=[],sched=false;
function flush(){sched=false;if(!isEN()){q=[];return}var x=q;q=[];x.forEach(walk)}
function push(n){q.push(n);if(!sched){sched=true;requestAnimationFrame(flush)}}
function start(){seed();new MutationObserver(function(ms){if(!isEN())return;ms.forEach(function(m){if(m.type==="characterData")push(m.target);else m.addedNodes.forEach(push)})}).observe(document.body,{childList:true,subtree:true,characterData:true});
 if(isEN())push(document.body);document.addEventListener("click",function(e){if(e.target.closest&&e.target.closest('.lang button[data-lang="en"]'))setTimeout(function(){push(document.body)},60)},true)}
if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",start);else start();
})();</script>""" % (json.dumps(D,ensure_ascii=False), json.dumps(R,ensure_ascii=False), json.dumps(TOPICS,ensure_ascii=False))
open('en_layer.html','w').write(js)
print(len(js))
