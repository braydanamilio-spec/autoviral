/* "Listen" player for AI Step Guide. Free mode: Web Speech API (on-device, no server).
   Optional "Natural voice ✦": the reader's own ElevenLabs or Gemini key from /apps "AI connections"
   (localStorage "apps:keys"), sent straight from the browser to that provider, one paragraph at a time.
   Loaded lazily by the inline button script; exposes window.ASGListen.open(). */
(function(){
"use strict";
if(window.ASGListen)return;
var D=document,W=window,SS=W.speechSynthesis,H=D.documentElement;
var LANG=(H.lang||"en").toLowerCase().split("-")[0];
var T=(W.ASG_LISTEN_STR||{})[LANG]||(W.ASG_LISTEN_STR||{}).en||{};
function t(k){return T[k]||((W.ASG_LISTEN_STR||{}).en||{})[k]||k}
function ls(k,v){try{if(v===undefined)return localStorage.getItem(k);if(v===null)localStorage.removeItem(k);else localStorage.setItem(k,v)}catch(e){return null}}
var ROOTS=[].slice.call(D.querySelectorAll("[data-listen]"));if(!ROOTS.length&&D.querySelector("article.post"))ROOTS=[D.querySelector("article.post")];var ROOT=ROOTS[0];
function inRoot(n){return ROOTS.some(function(r){return r.contains(n)})}
var POSK="listen:pos:"+location.pathname,VK="listen:voice:"+LANG,RK="listen:rate";
var CJK=/^(ja|ko|zh|th)$/.test(LANG);
var CPS=CJK?6.5:14.5;               /* characters per second at 1x, used for time estimates */
var SKIP=".crumbs,.badge,.kbbtn,.nx,form,nav,.share,.printbar,.btns,.dl,.toc,script,style,noscript,figure,img,svg,.listen,.ls-bar,button,aside,.adslot,.consent";
var segs=[],blocks=[],cur=0,playing=false,done=false,rate=parseFloat(ls(RK))||1,voice=null,mode="free",bar,el={},utt=null,audio=null,silent=null,prefetch={};
/* pre-rendered site voice ("ag"): one mp3 + per-sentence timings made on CI (site/listen_tts.py) */
var BTN=D.querySelector("[data-listen-btn]"),AG=BTN&&BTN.getAttribute("data-audio"),AGT=BTN&&BTN.getAttribute("data-timing"),pa=null,agOK=false,agLoad=null,agDur=0,lastSave=-1;

/* ---------- text extraction ---------- */
var ABBR=/(?:^|[\s(])(?:mr|mrs|ms|dr|prof|sr|sra|srta|dra|jr|vs|fig|inc|ltd|approx|dept|sgt)\.\s*$/i;
function split(s){   /* keep identical to split() in site/listen_tts.py */
  s=s.replace(/\s+/g," ").trim();if(!s)return [];
  var out=[],re=CJK?/[^。！？!?．.]+[。！？!?．.]*[」』）)]*\s*/g:/[^.!?…]+(?:[.!?…]+["'”’)\]]*)?\s*/g,m;
  while((m=re.exec(s))){if(m[0].trim())out.push(m[0])}
  if(!out.length)out=[s];
  if(!CJK){var mg=[],i=0;while(i<out.length){var x=out[i];
    while(i+1<out.length&&((/(?:^|[\s(])\p{L}\.\s*$/u.test(x)&&/^\p{L}\./u.test(out[i+1]))||(/(?:\p{L}\.){2,}\s*$/u.test(x)&&/^[\p{Ll}\d]/u.test(out[i+1]))||ABBR.test(x))){i++;x+=out[i]}
    mg.push(x);i++}
    out=mg}
  var res=[];out.forEach(function(x){
    while(x.length>180){var cut=Math.max(x.lastIndexOf(", ",178),x.lastIndexOf("; ",178));if(cut<60)cut=-1;
      if(cut>=0)cut+=1;else if(x.length>220){cut=x.lastIndexOf(" ",200);if(cut<60)cut=200}else break;
      res.push(x.slice(0,cut));x=x.slice(cut)}
    if(x.trim())res.push(x)});
  return res.map(function(r){return r.trim()})}
function collect(){
  if(!ROOT)return;
  var h1=D.querySelector("main h1");if(h1&&!inRoot(h1)&&h1.textContent.trim()){blocks.push({el:h1,start:0,end:1});segs.push({b:0,text:h1.textContent.trim(),off:0,len:h1.textContent.trim().length})}
  var sel="h1,h2,h3,h4,p,li,blockquote,pre,table,dt,dd,summary,.faq-a,details>div";
  var nodes=[];ROOTS.forEach(function(r){nodes=nodes.concat([].slice.call(r.querySelectorAll(sel)))});
  for(var i=0;i<nodes.length;i++){
    var n=nodes[i];
    if(n.closest(SKIP))continue;
    if(n.matches("li")&&n.querySelector("p,li"))continue;          /* nested lists: read the inner items */
    if(n.matches("p")&&n.closest("li,blockquote,td,th,dd,.faq-a"))continue;
    if(n.matches("li,dd,dt,blockquote,.faq-a,details>div")&&n.closest("table"))continue;
    if(n.closest("pre")&&!n.matches("pre"))continue;
    var b={el:n,start:segs.length},txt;
    if(n.matches("pre")){segs.push({b:blocks.length,text:t("code"),off:-1});}
    else if(n.matches("table")){var c=n.querySelector("caption");segs.push({b:blocks.length,text:(c&&c.textContent.trim())||t("table"),off:-1});}
    else{
      txt=n.textContent;var parts=split(txt);if(!parts.length)continue;
      var pos=0,norm=txt;parts.forEach(function(p){var k=norm.indexOf(p.trim().slice(0,12),pos);segs.push({b:blocks.length,text:p.trim(),off:k<0?-1:k,len:p.trim().length});if(k>=0)pos=k+1});
    }
    b.end=segs.length;blocks.push(b);
  }
}
function charsUpTo(i){var c=0;for(var k=0;k<i&&k<segs.length;k++)c+=segs[k].text.length;return c}
var TOTAL=0;
function fmt(s){s=Math.max(0,Math.round(s));var m=Math.floor(s/60),x=s%60;return m+":"+(x<10?"0":"")+x}

/* ---------- site voice (pre-rendered) ---------- */
function nk(s){try{return (s||"").toLowerCase().replace(/[^\p{L}\p{N}]+/gu,"").slice(0,40)}catch(e){return (s||"").toLowerCase().replace(/\s+/g,"").slice(0,40)}}
function agV2(J){if(!J||J.v!==2)return J;var p=0;return{dur:J.d,blocks:(J.b||[]).map(function(r){var t=[];for(var i=1;i+1<r.length;i+=2){var s=p+r[i];p=s+r[i+1];t.push([s/100,p/100])}return{k:r[0],t:t,s:t.length?t[0][0]:0,e:t.length?t[t.length-1][1]:0}})}}
function agMap(J){
  J=agV2(J);var tb=(J&&J.blocks)||[],p=0,ok=0;if(!tb.length)return false;agDur=J.dur||0;
  segs.forEach(function(s){s.ts=null;s.te=null});
  blocks.forEach(function(b){
    var ss=segs.slice(b.start,b.end),k=nk(ss.map(function(x){return x.text}).join(""));if(!k)return;
    for(var j=p;j<Math.min(tb.length,p+8);j++){if(tb[j].k===k||(tb[j].k.length===12&&k.slice(0,12)===tb[j].k)||(k.length>=20&&tb[j].k.slice(0,20)===k.slice(0,20))){
      var T=tb[j],tt=T.t||[];
      if(tt.length===ss.length)ss.forEach(function(x,m){x.ts=tt[m][0];x.te=tt[m][1]});
      else{var L=ss.reduce(function(a,x){return a+x.text.length},0)||1,a=T.s;ss.forEach(function(x){var d=(T.e-T.s)*x.text.length/L;x.ts=a;x.te=a+d;a+=d})}
      p=j+1;ok++;break}}
  });
  return ok>=blocks.length*.6}
function agLoadTiming(){
  if(!agLoad)agLoad=(AG&&AGT&&W.fetch?fetch(AGT).then(function(r){return r.ok?r.json():null}).then(function(J){agOK=agMap(J)}):Promise.resolve()).catch(function(){agOK=false});
  return agLoad}
function agEl(){
  if(pa)return pa;pa=W.ASG_LISTEN_AUDIO||new Audio();if(!pa.src)pa.src=AG;pa.preload="auto";pa.muted=false;pa.preservesPitch=true;pa.webkitPreservesPitch=true;
  pa.addEventListener("timeupdate",agTick);pa.addEventListener("ended",function(){if(mode==="ag")finish()});
  pa.addEventListener("error",function(){if(mode==="ag")agFail()});
  return pa}
function agFind(x){var i=0;for(var k=0;k<segs.length;k++){if(segs[k].ts!=null&&segs[k].ts<=x+.05)i=k}return i}
function agTick(){
  if(mode!=="ag"||!pa||done)return;var x=pa.currentTime,i=agFind(x);
  if(i!==cur){cur=i;mark(i)}
  var sec=Math.floor(x);if(sec!==lastSave&&playing){lastSave=sec;ls(POSK,cur+"|"+sec)}
  progress()}
function agFail(){
  status(t("natural_err"));agOK=false;if(pa)pa.pause();
  if(el.voice){var o=el.voice.querySelector('option[value="ag"]');if(o)o.remove();pickVoice(el.voice.value)}
  if(playing)say(cur)}

/* ---------- highlight ---------- */
var HL=W.CSS&&CSS.highlights&&W.Highlight;
function rangeFor(node,off,len){
  if(off<0)return null;var w=D.createTreeWalker(node,NodeFilter.SHOW_TEXT),acc=0,r=D.createRange(),s=false,n;
  while((n=w.nextNode())){var L=n.nodeValue.length;
    if(!s&&acc+L>off){r.setStart(n,off-acc);s=true}
    if(s&&acc+L>=off+len){r.setEnd(n,off+len-acc);return r}
    acc+=L}
  return null}
function mark(i){
  var old=D.querySelector(".ls-cur");if(old)old.classList.remove("ls-cur");
  var sg=segs[i];if(!sg)return;var b=blocks[sg.b];b.el.classList.add("ls-cur");
  if(HL){try{CSS.highlights.delete("ls-sent");var r=(mode==="free"||mode==="ag")?rangeFor(b.el,sg.off,sg.len):null;if(r)CSS.highlights.set("ls-sent",new Highlight(r))}catch(e){}}
  var rc=b.el.getBoundingClientRect(),vh=W.innerHeight;
  if(rc.top<80||rc.bottom>vh-110)b.el.scrollIntoView({block:"center",behavior:W.matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"});
}
function unmark(){var o=D.querySelector(".ls-cur");if(o)o.classList.remove("ls-cur");if(HL)try{CSS.highlights.delete("ls-sent")}catch(e){}}

/* ---------- voices ---------- */
var GOOD=/natural|neural|online|google/i;   /* only natural-sounding device voices; compact/robotic ones are never used */
function voices(){var v=(SS&&SS.getVoices())||[];return v.filter(function(x){return (x.lang||"").toLowerCase().replace("_","-").split("-")[0]===LANG&&GOOD.test(x.name)}).sort(function(a,b){return (GOOD.test(b.name)?2:0)+(b.localService?0:1)-((GOOD.test(a.name)?2:0)+(a.localService?0:1))})}
function keys(){try{var o=JSON.parse(ls("apps:keys")||"{}");return o&&typeof o==="object"?o:{}}catch(e){return {}}}
function premium(){var k=keys(),out=[];if(k.elevenlabs&&k.elevenlabs.k)out.push("el");if(k.gemini&&k.gemini.k)out.push("gm");return out}
function fillVoices(){
  var s=el.voice;if(!s)return;s.textContent="";var vs=voices(),saved=ls(VK);
  if(agOK){var oa=D.createElement("option");oa.value="ag";oa.textContent=t("ours")+" ✦";s.appendChild(oa)}
  vs.slice(0,15).forEach(function(v){var o=D.createElement("option");o.value="v:"+v.name;o.textContent=v.name.replace(/\s*\(.*?\)\s*/g," ").trim()+(GOOD.test(v.name)?" ★":"");s.appendChild(o)});
  premium().forEach(function(p){var o=D.createElement("option");o.value=p;o.textContent=t("natural")+" ✦ ("+(p==="el"?"ElevenLabs":"Gemini")+")";s.appendChild(o)});
  if(saved&&[].some.call(s.options,function(o){return o.value===saved}))s.value=saved;
  pickVoice(s.value)}
function pickVoice(v){mode=(v==="el"||v==="gm"||(v==="ag"&&agOK))?v:"free";if(mode!=="ag"&&pa)pa.pause();voice=null;if(mode==="free"){var n=(v||"").slice(2);voice=voices().filter(function(x){return x.name===n})[0]||voices()[0]||null}}

/* ---------- premium (BYOK) ---------- */
function consent(p){var k="listen:consent:"+p;if(ls(k))return true;var ok=W.confirm(t("consent").replace("{p}",p==="el"?"ElevenLabs":"Gemini"));if(ok)ls(k,"1");return ok}
function wav(b64){var bin=atob(b64),n=bin.length,buf=new ArrayBuffer(44+n),v=new DataView(buf),i;
  function s(o,x){for(i=0;i<x.length;i++)v.setUint8(o+i,x.charCodeAt(i))}
  s(0,"RIFF");v.setUint32(4,36+n,true);s(8,"WAVEfmt ");v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,24000,true);v.setUint32(28,48000,true);v.setUint16(32,2,true);v.setUint16(34,16,true);s(36,"data");v.setUint32(40,n,true);
  for(i=0;i<n;i++)v.setUint8(44+i,bin.charCodeAt(i));return new Blob([buf],{type:"audio/wav"})}
function blockText(bi){var b=blocks[bi];return segs.slice(b.start,b.end).map(function(s){return s.text}).join(" ")}
function fetchAudio(bi){
  if(prefetch[bi])return prefetch[bi];var k=keys(),txt=blockText(bi),p;
  if(mode==="el"){p=fetch("https://api.elevenlabs.io/v1/text-to-speech/"+(k.elevenlabs.voice||"21m00Tcm4TlvDq8ikWAM")+"?output_format=mp3_44100_128",{method:"POST",headers:{"xi-api-key":k.elevenlabs.k,"Content-Type":"application/json","Accept":"audio/mpeg"},body:JSON.stringify({text:txt,model_id:"eleven_multilingual_v2"})}).then(function(r){if(!r.ok)throw new Error("HTTP "+r.status);return r.blob()})}
  else{p=fetch("https://generativelanguage.googleapis.com/v1beta/models/"+(k.gemini.tts||"gemini-2.5-flash-preview-tts")+":generateContent",{method:"POST",headers:{"x-goog-api-key":k.gemini.k,"Content-Type":"application/json"},body:JSON.stringify({contents:[{parts:[{text:txt}]}],generationConfig:{responseModalities:["AUDIO"],speechConfig:{voiceConfig:{prebuiltVoiceConfig:{voiceName:"Kore"}}}}})}).then(function(r){if(!r.ok)throw new Error("HTTP "+r.status);return r.json()}).then(function(j){return wav(j.candidates[0].content.parts[0].inlineData.data)})}
  prefetch[bi]=p;p.catch(function(){delete prefetch[bi]});return p}

/* ---------- playback ---------- */
function say(i){
  if(i>=segs.length){finish();return}
  if(mode==="ag"){
    var k=i;while(k<segs.length&&segs[k].ts==null)k++;if(k>=segs.length){finish();return}
    cur=k;mark(k);var a=agEl();a.asgOn=true;a.muted=false;a.playbackRate=rate;if(Math.abs(a.currentTime-segs[k].ts)>.3)a.currentTime=segs[k].ts;
    a.play().catch(function(e){if(e&&e.name!=="AbortError")agFail()});progress();return}
  cur=i;ls(POSK,i+"|"+Math.round(charsUpTo(i)/CPS));mark(i);progress();
  if(mode!=="free"){
    var bi=segs[i].b;fetchAudio(bi).then(function(bl){
      if(!playing||segs[cur].b!==bi)return;
      if(audio){audio.pause();URL.revokeObjectURL(audio.src)}
      audio=new Audio(URL.createObjectURL(bl));audio.playbackRate=rate;
      audio.onended=function(){if(playing)say(blocks[bi].end)};
      audio.play().catch(function(){});if(bi+1<blocks.length)fetchAudio(bi+1);
    }).catch(function(e){status(t("natural_err")+" ("+e.message+")");el.voice.value=voices()[0]?"v:"+voices()[0].name:"";pickVoice(el.voice.value);if(playing)say(i)});
    return}
  SS.cancel();
  var u=new SpeechSynthesisUtterance(segs[i].text);utt=u;
  if(voice){u.voice=voice;u.lang=voice.lang}else u.lang=H.lang||LANG;
  u.rate=rate;
  u.onend=function(){if(utt===u&&playing)say(i+1)};
  u.onerror=function(e){if(utt===u&&playing&&e.error!=="interrupted"&&e.error!=="canceled")say(i+1)};
  SS.speak(u);
}
function play(from){
  if(!segs.length)return;if(done){done=false;cur=0;from=from==null?0:from;if(pa&&mode==="ag")pa.currentTime=0}playing=true;el.pp.setAttribute("aria-pressed","true");el.pp.innerHTML=ICON.pause;el.pp.setAttribute("aria-label",t("pause"));
  silentOn();media("playing");status(t("playing"));say(from==null?cur:from)}
function pause(){
  playing=false;if(pa)pa.asgOn=false;utt=null;if(SS)SS.cancel();if(audio)audio.pause();if(pa)pa.pause();
  el.pp.setAttribute("aria-pressed","false");el.pp.innerHTML=ICON.play;el.pp.setAttribute("aria-label",t("play"));silentOff();media("paused");status(t("paused"))}
function toggle(){playing?pause():play()}
function step(d){done=false;var i=Math.max(0,Math.min(segs.length-1,cur+d));if(mode==="el"||mode==="gm"){var b=segs[cur].b+(d>0?1:-1);b=Math.max(0,Math.min(blocks.length-1,b));i=blocks[b].start}cur=i;if(playing)play(i);else{mark(i);progress()}}
function restart(){pause();done=false;cur=0;lastSave=-1;ls(POSK,null);if(audio){audio.pause();audio=null}if(pa)pa.currentTime=0;if(el.prog)el.prog.value=0;play(0)}
function finish(){pause();done=true;ls(POSK,null);cur=0;unmark();status(t("finished"));progress()}
function close(){pause();unmark();if(bar)bar.hidden=true;H.classList.remove("ls-open");var b=D.querySelector("[data-listen-btn]");if(b)b.focus()}
function setRate(r){rate=Math.max(.75,Math.min(2,Math.round(r*4)/4));ls(RK,String(rate));if(el.rate)el.rate.value=String(rate);if(audio)audio.playbackRate=rate;if(pa)pa.playbackRate=rate;if(playing&&mode==="free")play(cur);progress()}
function progress(){if(!el.prog)return;
  if(mode==="ag"&&pa){var D_=pa.duration||agDur||1,x=Math.min(D_,pa.currentTime||0);el.prog.value=Math.round(x/D_*100);el.left.textContent=t("left").replace("{t}",fmt((D_-x)/rate));return}
  var done=charsUpTo(cur),pct=TOTAL?done/TOTAL*100:0;el.prog.value=Math.round(pct);el.left.textContent=t("left").replace("{t}",fmt((TOTAL-done)/CPS/rate));
  if("mediaSession" in navigator&&navigator.mediaSession.setPositionState){try{navigator.mediaSession.setPositionState({duration:Math.max(1,TOTAL/CPS/rate),position:Math.min(TOTAL/CPS/rate,done/CPS/rate),playbackRate:1})}catch(e){}}}
function status(s){if(el.live)el.live.textContent=s}

/* silent audio keeps the Media Session (lock screen / headphone buttons) alive while speech plays */
function silentOn(){if(mode!=="free")return;try{if(!silent){var b=new ArrayBuffer(44+800),v=new DataView(b),s=function(o,x){for(var i=0;i<x.length;i++)v.setUint8(o+i,x.charCodeAt(i))};s(0,"RIFF");v.setUint32(4,836,true);s(8,"WAVEfmt ");v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,8000,true);v.setUint32(28,8000,true);v.setUint16(32,1,true);v.setUint16(34,8,true);s(36,"data");v.setUint32(40,800,true);for(var i=0;i<800;i++)v.setUint8(44+i,128);silent=new Audio(URL.createObjectURL(new Blob([b],{type:"audio/wav"})));silent.loop=true;silent.volume=.01}silent.play().catch(function(){})}catch(e){}}
function silentOff(){if(silent)silent.pause()}
function media(state){
  if(!("mediaSession" in navigator))return;var ms=navigator.mediaSession;
  try{ms.metadata=new MediaMetadata({title:(D.querySelector("h1")||{}).textContent||D.title,artist:"AI Step Guide",artwork:[{src:"/android-chrome-512x512.png",sizes:"512x512",type:"image/png"}]});ms.playbackState=state;
    [["play",function(){play()}],["pause",pause],["stop",close],["previoustrack",function(){step(-1)}],["nexttrack",function(){step(1)}],["seekbackward",function(){step(-1)}],["seekforward",function(){step(1)}]].forEach(function(a){try{ms.setActionHandler(a[0],a[1])}catch(e){}})}catch(e){}}

/* ---------- UI ---------- */
var ICON={
 play:'<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M7 4.5v15l12-7.5z"/></svg>',
 pause:'<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>',
 back:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 17 6 12l5-5"/><path d="M18 17l-5-5 5-5"/></svg>',
 fwd:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m13 17 5-5-5-5"/><path d="m6 17 5-5-5-5"/></svg>',
 restart:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5"/></svg>',
 x:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>'};
function build(){
  bar=D.createElement("div");bar.className="ls-bar";bar.setAttribute("role","region");bar.setAttribute("aria-label",t("player"));
  bar.innerHTML='<div class="ls-in"><button type="button" class="btn ls-i" data-a="restart"></button><button type="button" class="btn ls-i" data-a="back"></button><button type="button" class="btn primary ls-pp" data-a="pp" aria-pressed="false"></button><button type="button" class="btn ls-i" data-a="fwd"></button>'
   +'<div class="ls-mid"><progress class="ls-prog" max="100" value="0"></progress><span class="ls-left"></span></div>'
   +'<label class="ls-sel"><span class="sr-only"></span><select class="ls-rate"></select></label><label class="ls-sel ls-vsel"><span class="sr-only"></span><select class="ls-voice"></select></label>'
   +'<button type="button" class="btn ls-i" data-a="x"></button><p class="sr-only" aria-live="polite"></p></div>';
  D.body.appendChild(bar);
  el.pp=bar.querySelector(".ls-pp");el.prog=bar.querySelector(".ls-prog");el.left=bar.querySelector(".ls-left");el.rate=bar.querySelector(".ls-rate");el.voice=bar.querySelector(".ls-voice");el.live=bar.querySelector("[aria-live]");
  el.pp.innerHTML=ICON.play;el.pp.setAttribute("aria-label",t("play"));
  var bk=bar.querySelector('[data-a="back"]'),fw=bar.querySelector('[data-a="fwd"]'),xx=bar.querySelector('[data-a="x"]');
  bk.innerHTML=ICON.back;bk.setAttribute("aria-label",t("prev"));bk.title=t("prev")+" (J)";fw.innerHTML=ICON.fwd;fw.setAttribute("aria-label",t("next"));fw.title=t("next")+" (L)";xx.innerHTML=ICON.x;xx.setAttribute("aria-label",t("close"));
  var rs=bar.querySelector('[data-a="restart"]');rs.innerHTML=ICON.restart;rs.setAttribute("aria-label",t("restart"));rs.title=t("restart")+" (R)";
  el.pp.title=t("play")+" / "+t("pause")+" (K)";
  var sl=bar.querySelectorAll(".ls-sel .sr-only");sl[0].textContent=t("speed");sl[1].textContent=t("voice");
  [.75,1,1.25,1.5,1.75,2].forEach(function(r){var o=D.createElement("option");o.value=String(r);o.textContent=r+"×";el.rate.appendChild(o)});el.rate.value=String(rate);
  el.prog.setAttribute("aria-label",t("progress"));
  bar.addEventListener("click",function(e){var a=e.target.closest("[data-a]");if(!a)return;var k=a.getAttribute("data-a");if(k==="pp")toggle();else if(k==="restart")restart();else if(k==="back")step(-1);else if(k==="fwd")step(1);else if(k==="x")close()});
  el.rate.addEventListener("change",function(){setRate(parseFloat(el.rate.value))});
  el.voice.addEventListener("change",function(){var v=el.voice.value;if((v==="el"||v==="gm")&&!consent(v)){fillVoices();return}ls(VK,v);var was=playing;pause();pickVoice(v);prefetch={};if(was)play((mode==="el"||mode==="gm")?blocks[segs[cur].b].start:cur)});
  fillVoices();if(SS&&"onvoiceschanged" in SS)SS.addEventListener("voiceschanged",fillVoices);
  /* click a paragraph to start there (not when clicking a link or a control) */
  ROOTS.forEach(function(R){R.addEventListener("click",function(e){if(!H.classList.contains("ls-open")||e.target.closest("a,button,input,select,textarea,summary,label"))return;
    for(var i=0;i<blocks.length;i++){if(blocks[i].el.contains(e.target)){play(blocks[i].start);return}}})});
  D.addEventListener("keydown",function(e){var tg=e.target&&e.target.closest?e.target:D.body;if(!H.classList.contains("ls-open")||e.ctrlKey||e.metaKey||e.altKey||tg.closest("input,textarea,select,[contenteditable]"))return;
    var k=e.key;if(k==="k"||k==="K"&&!e.shiftKey){e.preventDefault();toggle()}else if(k==="r"||k==="R"){e.preventDefault();restart()}else if(k==="j"||k==="J"){e.preventDefault();step(-1)}else if(k==="l"||k==="L"){e.preventDefault();step(1)}
    else if(k==="<"||(e.shiftKey&&k===",")){e.preventDefault();setRate(rate-.25)}else if(k===">"||(e.shiftKey&&k===".")){e.preventDefault();setRate(rate+.25)}});
  W.addEventListener("pagehide",function(){if(SS)SS.cancel()});
}
function open(resume){
  if(!segs.length){collect();TOTAL=charsUpTo(segs.length)||1}
  if(!segs.length)return;
  if(AG&&!agLoad){if(W.ASG_LISTEN_AUDIO)agEl();agLoadTiming().then(function(){open(resume)});return}
  if(!bar)build();bar.hidden=false;H.classList.add("ls-open");
  var sp=(ls(POSK)||"").split("|"),saved=parseInt(sp[0],10);cur=(resume&&saved>0&&saved<segs.length)?saved:0;
  if(mode==="ag"&&resume&&parseInt(sp[1],10)>0){var a=agEl();a.currentTime=parseInt(sp[1],10);cur=agFind(a.currentTime)}
  play(cur);el.pp.focus();
}
W.ASGListen={open:open,toggle:toggle,close:close,_segs:function(){return segs}};
})();
