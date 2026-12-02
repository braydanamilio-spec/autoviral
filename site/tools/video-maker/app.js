/* Video maker app. No network calls except an OPTIONAL AI endpoint (CONFIG.aiEndpoint, empty = disabled). */
(function(){
"use strict";
var CONFIG={aiEndpoint:"",maxScenes:12,maxChars:220,maxScript:4000,site:"aistepguide.com"};
var $=function(i){return document.getElementById(i)};
var q=new URLSearchParams(location.search),LANG=(q.get("lang")||document.documentElement.lang||navigator.language||"en").slice(0,2).toLowerCase();
if(!window.TPL[LANG])LANG="en";window.LANG=LANG;
var RM=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;
function applyI18n(){document.querySelectorAll("[data-i]").forEach(function(e){e.textContent=t(e.dataset.i)});document.querySelectorAll("[data-ph]").forEach(function(e){e.placeholder=t(e.dataset.ph)});
 document.title=t("title")+" | AI Step Guide";var L=$("lang");if(L)L.textContent=LANG.toUpperCase();}
var canvas=$("cv"),ctx=canvas.getContext("2d"),cvw=$("cvw"),state={playing:false,exporting:false},curURL=null;
function fmt(){return $("fmt").value==="169"?[1280,720]:[720,1280];}
function sizeCanvas(){var s=fmt();canvas.width=s[0];canvas.height=s[1];if(cvw)cvw.setAttribute("data-fmt",s[0]>s[1]?"169":"916");}
function parse(){var raw=$("script").value.slice(0,CONFIG.maxScript),lines=raw.split("\n").map(function(s){return s.trim()}).filter(Boolean).slice(0,CONFIG.maxScenes),sc=[];
 lines.forEach(function(l,i){var type=i===0?"hook":"point",big="";if(l[0]==="#"){type="stat";l=l.slice(1).trim();}
  var title="",text=l,k=l.indexOf("|");if(k>-1){title=l.slice(0,k).trim();text=l.slice(k+1).trim();}
  if(type==="stat"){big=title;title="";}
  text=text.slice(0,CONFIG.maxChars);var words=text.split(/\s+/).length;sc.push({type:type,title:title.slice(0,80),text:text,big:big.slice(0,12),dur:Math.max(3.2,Math.min(9,words*.42+1.2))});});
 if(sc.length){sc.push({type:"cta",title:t("ctaTitle"),sub:t("ctaSub"),btn:t("ctaBtn"),dur:3.5});}
 return sc;}
function total(sc){return sc.reduce(function(a,s){return a+s.dur},0)}
function frame(sc,T){var acc=0,i=0;for(;i<sc.length;i++){if(T<acc+sc[i].dur)break;acc+=sc[i].dur;}if(i>=sc.length){i=sc.length-1;acc-=sc[i].dur;}
 var p=Math.min(1,(T-acc)/sc[i].dur);try{drawScene(ctx,canvas.width,canvas.height,sc[i],p,i,sc.length,THEMES[$("theme").value]||THEMES.neon,t("wm"),RM?0:T);}catch(e){}return i;}
var infoQ=0;
function info(){cancelAnimationFrame(infoQ);infoQ=requestAnimationFrame(function(){var sc=parse();$("info").textContent=sc.length?sc.length+" "+t("scenes")+" · ~"+Math.round(total(sc))+" "+t("secs"):" ";
 canvas.setAttribute("aria-label",t("cvLabel")+(sc.length?": "+(sc[0].title||sc[0].text).slice(0,80):""));
 $("export").disabled=state.exporting||!sc.length||!canRecord();$("play").disabled=state.exporting||!sc.length;
 if(!state.playing){if(sc.length)frame(sc,0.01+(sc[0].dur*.9));else{ctx.fillStyle="#0a0e1a";ctx.fillRect(0,0,canvas.width,canvas.height);}}});}
var raf=0,runId=0;
function run(opts){var sc=parse();if(!sc.length)return;stop(true);state.playing=true;$("play").textContent=t("stop");var id=++runId,T0=performance.now(),T=total(sc),last=-1;
 function say(i){if(!opts.voice||!window.speechSynthesis)return;try{speechSynthesis.cancel();var s=sc[i],u=new SpeechSynthesisUtterance((s.title&&s.type!=="stat"?s.title+". ":"")+(s.text||s.title));u.lang=SPEECH[LANG]||"en-US";speechSynthesis.speak(u);}catch(e){}}
 (function tick(now){if(!state.playing||id!==runId)return;var el=(now-T0)/1000;if(el>=T){state.playing=false;$("play").textContent=t("play");if(opts.onEnd)opts.onEnd();return;}var i=frame(sc,el);if(i!==last){last=i;say(i);}raf=requestAnimationFrame(tick);})(T0);}
function stop(silent){state.playing=false;runId++;cancelAnimationFrame(raf);try{if(window.speechSynthesis)speechSynthesis.cancel();}catch(e){}$("play").textContent=t("play");if(!silent)info();}
$("play").onclick=function(){state.playing?stop():run({voice:$("voice").checked});};
if(!window.speechSynthesis){$("voice").disabled=true;$("voice").checked=false;}
// ---- draft helper (offline, all 15 languages) ----
function draft(){var tp=$("topic").value.trim().slice(0,120)||t("topicPh");$("script").value=(TPL[LANG]||TPL.en).map(function(l){return l.split("{t}").join(tp)}).join("\n");info();}
$("draft").onclick=draft;$("sample").onclick=function(){$("topic").value=t("sampleTopic");draft();};
$("ai").onclick=function(){if(!CONFIG.aiEndpoint){alert(t("aiOff"));return;}
 fetch(CONFIG.aiEndpoint,{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({topic:$("topic").value,lang:LANG})}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){$("script").value=String(j.script||"").slice(0,CONFIG.maxScript);info();}).catch(function(){alert(t("aiOff"))});};
if(!CONFIG.aiEndpoint){$("ai").disabled=true;$("ai").title=t("aiOff");}
// ---- export ----
function pickMime(){if(!window.MediaRecorder)return "";var c=["video/mp4;codecs=avc1","video/mp4","video/webm;codecs=vp9","video/webm;codecs=vp8","video/webm"];for(var i=0;i<c.length;i++){try{if(MediaRecorder.isTypeSupported(c[i]))return c[i];}catch(e){}}return "";}
function canRecord(){return !!(canvas.captureStream&&pickMime());}
function musicTrack(){try{var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return null;var ac=new AC(),dest=ac.createMediaStreamDestination(),g=ac.createGain();g.gain.value=.05;g.connect(dest);var nodes=[];
 [220,277.2,329.6].forEach(function(f,i){var o=ac.createOscillator();o.type="sine";o.frequency.value=f;var l=ac.createGain();l.gain.value=.5;var lfo=ac.createOscillator();lfo.frequency.value=.15+i*.07;var lg=ac.createGain();lg.gain.value=.3;lfo.connect(lg);lg.connect(l.gain);o.connect(l);l.connect(g);o.start();lfo.start();nodes.push(o,lfo);});
 return{stream:dest.stream,close:function(){nodes.forEach(function(n){try{n.stop()}catch(e){}});try{ac.close()}catch(e){}}};}catch(e){return null;}}
var cancelExport=null;
function endExport(msgKey){state.exporting=false;cancelExport=null;$("export").disabled=false;$("play").disabled=false;$("export").removeAttribute("aria-busy");if(msgKey)$("status").textContent=t(msgKey);info();}
$("export").onclick=function(){var sc=parse();if(!sc.length||state.exporting)return;
 var mime=pickMime();if(!mime||!canvas.captureStream){$("status").textContent=t("unsupported");return;}
 stop(true);var stream,mus=null,rec,chunks=[],aborted=null;
 try{stream=canvas.captureStream(30);mus=$("music").checked?musicTrack():null;if(mus)mus.stream.getAudioTracks().forEach(function(a){stream.addTrack(a)});
  rec=new MediaRecorder(stream,{mimeType:mime,videoBitsPerSecond:4e6});}catch(e){if(mus)mus.close();$("status").textContent=t("failed");return;}
 state.exporting=true;$("export").disabled=true;$("play").disabled=true;$("export").setAttribute("aria-busy","true");$("status").textContent=t("exporting");$("result").hidden=true;
 function cleanup(){if(mus)mus.close();try{stream.getTracks().forEach(function(k){k.stop()})}catch(e){}document.removeEventListener("visibilitychange",onVis);}
 function onVis(){if(document.hidden&&state.exporting){aborted="hidden";stop(true);try{if(rec.state!=="inactive")rec.stop();}catch(e){}}}
 document.addEventListener("visibilitychange",onVis);
 cancelExport=function(){aborted="cancel";stop(true);try{if(rec.state!=="inactive")rec.stop();}catch(e){}};
 rec.ondataavailable=function(e){if(e.data&&e.data.size)chunks.push(e.data)};
 rec.onerror=function(){aborted=aborted||"failed";cleanup();stop(true);endExport("failed");};
 rec.onstop=function(){cleanup();if(aborted==="failed")return;if(aborted){chunks=[];endExport(aborted==="hidden"?"hidden":"");if(aborted==="cancel")$("status").textContent="";return;}
  if(!chunks.length){endExport("failed");return;}
  var ext=mime.indexOf("mp4")>-1?"mp4":"webm",blob=new Blob(chunks,{type:mime.split(";")[0]});chunks=[];
  if(curURL){try{URL.revokeObjectURL(curURL)}catch(e){}}curURL=URL.createObjectURL(blob);
  $("vid").src=curURL;$("dl").href=curURL;$("dl").download="ai-step-guide-video."+ext;$("result").hidden=false;$("status").textContent=t("done");endExport("");$("status").textContent=t("done");
  $("share").onclick=function(){try{var f=new File([blob],"ai-step-guide-video."+ext,{type:blob.type});if(navigator.canShare&&navigator.canShare({files:[f]}))navigator.share({files:[f],text:t("wm")}).catch(function(){});else $("dl").click();}catch(e){$("dl").click();}};
  try{$("dl").focus();}catch(e){}};
 try{rec.start(250);}catch(e){cleanup();endExport("failed");return;}
 run({voice:false,onEnd:function(){setTimeout(function(){try{if(rec.state!=="inactive")rec.stop();}catch(e){}},400);}});};
["theme","fmt"].forEach(function(i){$(i).onchange=function(){sizeCanvas();info();}});$("script").oninput=info;
window.addEventListener("pagehide",function(){stop(true);if(cancelExport)cancelExport();if(curURL){try{URL.revokeObjectURL(curURL)}catch(e){}}});
$("script").maxLength=CONFIG.maxScript;
sizeCanvas();applyI18n();if(!canRecord()){$("status").textContent=t("unsupported");}$("sample").click();
})();
