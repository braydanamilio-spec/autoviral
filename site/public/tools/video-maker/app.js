/* Video maker app. No network calls except an OPTIONAL AI endpoint (CONFIG.aiEndpoint, empty = disabled). */
(function(){
var CONFIG={aiEndpoint:"",maxScenes:12,maxChars:220,site:"aistepguide.com"};
var $=function(i){return document.getElementById(i)};
var q=new URLSearchParams(location.search),LANG=(q.get("lang")||document.documentElement.lang||navigator.language||"en").slice(0,2).toLowerCase();
if(!window.STR[LANG])LANG="en";window.LANG=LANG;
function applyI18n(){document.querySelectorAll("[data-i]").forEach(function(e){e.textContent=t(e.dataset.i)});document.querySelectorAll("[data-ph]").forEach(function(e){e.placeholder=t(e.dataset.ph)});document.title=t("title")+" | AI Step Guide";}
var canvas=$("cv"),ctx=canvas.getContext("2d"),state={playing:false};
function fmt(){return $("fmt").value==="169"?[1280,720]:[720,1280];}
function sizeCanvas(){var s=fmt();canvas.width=s[0];canvas.height=s[1];canvas.style.aspectRatio=s[0]+"/"+s[1];}
function parse(){var lines=$("script").value.split("\n").map(function(s){return s.trim()}).filter(Boolean).slice(0,CONFIG.maxScenes),sc=[];
 lines.forEach(function(l,i){var type=i===0?"hook":"point",big="";if(l[0]==="#"){type="stat";l=l.slice(1).trim();}
  var title="",text=l,k=l.indexOf("|");if(k>-1){title=l.slice(0,k).trim();text=l.slice(k+1).trim();}
  if(type==="stat"){big=title;title="";}
  text=text.slice(0,CONFIG.maxChars);var words=text.split(/\s+/).length;sc.push({type:type,title:title.slice(0,80),text:text,big:big.slice(0,12),dur:Math.max(3.2,Math.min(9,words*.42+1.2))});});
 if(sc.length){sc.push({type:"cta",title:t("ctaTitle"),sub:t("ctaSub"),btn:t("ctaBtn"),dur:3.5});}
 return sc;}
function total(sc){return sc.reduce(function(a,s){return a+s.dur},0)}
function frame(sc,T){var acc=0,i=0;for(;i<sc.length;i++){if(T<acc+sc[i].dur)break;acc+=sc[i].dur;}if(i>=sc.length){i=sc.length-1;acc-=sc[i].dur;}
 var p=Math.min(1,(T-acc)/sc[i].dur);drawScene(ctx,canvas.width,canvas.height,sc[i],p,i,sc.length,THEMES[$("theme").value],t("wm"),T);return i;}
function info(){var sc=parse();$("info").textContent=sc.length?sc.length+" "+t("scenes")+" · ~"+Math.round(total(sc))+" "+t("secs"):"";if(!state.playing){if(sc.length)frame(sc,0.01+ (sc[0].dur*.9));else{ctx.fillStyle="#0a0e1a";ctx.fillRect(0,0,canvas.width,canvas.height);}}}
var raf=0;
function run(opts){ // opts:{voice,onEnd,record}
 var sc=parse();if(!sc.length)return;stop(true);state.playing=true;$("play").textContent=t("stop");var T0=performance.now(),T=total(sc),last=-1;
 function say(i){if(!opts.voice||!window.speechSynthesis)return;speechSynthesis.cancel();var s=sc[i];var u=new SpeechSynthesisUtterance((s.title&&s.type!=="stat"?s.title+". ":"")+(s.text||s.title));u.lang={vi:"vi-VN",pt:"pt-BR",de:"de-DE",fr:"fr-FR",en:"en-US"}[LANG];speechSynthesis.speak(u);}
 (function tick(now){if(!state.playing)return;var el=(now-T0)/1000;if(el>=T){state.playing=false;$("play").textContent=t("play");if(opts.onEnd)opts.onEnd();return;}var i=frame(sc,el);if(i!==last){last=i;say(i);}raf=requestAnimationFrame(tick);})(T0);}
function stop(silent){state.playing=false;cancelAnimationFrame(raf);if(window.speechSynthesis)speechSynthesis.cancel();$("play").textContent=t("play");if(!silent)info();}
$("play").onclick=function(){state.playing?stop():run({voice:$("voice").checked});};
// ---- draft helper (offline heuristic) ----
function draft(){var tp=$("topic").value.trim()||t("topicPh");
 var tpl={en:[tp+" | In 30 seconds",
 "What is it? | "+tp+" explained in plain words, no jargon.","# 3 | simple steps are all you need to get started.","Step 1 | Pick one small, real problem to try it on.","Step 2 | Write down what you want in one clear sentence.","Step 3 | Check the result, fix one thing, repeat.","Remember | Start small, learn by doing, share what you build."],
 vi:[tp+" | Trong 30 giây","Là gì? | "+tp+" giải thích đơn giản, không thuật ngữ.","# 3 | bước đơn giản là đủ để bắt đầu.","Bước 1 | Chọn một vấn đề nhỏ, có thật để thử.","Bước 2 | Viết điều bạn muốn trong một câu rõ ràng.","Bước 3 | Kiểm tra kết quả, sửa một điểm, lặp lại.","Ghi nhớ | Bắt đầu nhỏ, học bằng làm, chia sẻ thành quả."]};
 $("script").value=(tpl[LANG]||tpl.en).join("\n");info();}
$("draft").onclick=draft;$("sample").onclick=function(){$("topic").value=LANG==="vi"?"Token trong AI là gì?":"What is a token in AI?";draft();};
$("ai").onclick=function(){if(!CONFIG.aiEndpoint){alert(t("aiOff"));return;}
 fetch(CONFIG.aiEndpoint,{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({topic:$("topic").value,lang:LANG})}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){$("script").value=String(j.script||"").slice(0,3000);info();}).catch(function(){alert(t("aiOff"))});};
if(!CONFIG.aiEndpoint){$("ai").disabled=true;$("ai").title=t("aiOff");}
// ---- export ----
function pickMime(){var c=["video/mp4;codecs=avc1","video/mp4","video/webm;codecs=vp9","video/webm;codecs=vp8","video/webm"];for(var i=0;i<c.length;i++){if(window.MediaRecorder&&MediaRecorder.isTypeSupported(c[i]))return c[i];}return "";}
function musicTrack(){var AC=window.AudioContext||window.webkitAudioContext;if(!AC)return null;var ac=new AC(),dest=ac.createMediaStreamDestination(),g=ac.createGain();g.gain.value=.05;g.connect(dest);
 [220,277.2,329.6].forEach(function(f,i){var o=ac.createOscillator();o.type="sine";o.frequency.value=f;var l=ac.createGain();l.gain.value=.5;var lfo=ac.createOscillator();lfo.frequency.value=.15+i*.07;var lg=ac.createGain();lg.gain.value=.3;lfo.connect(lg);lg.connect(l.gain);o.connect(l);l.connect(g);o.start();lfo.start();});
 return{stream:dest.stream,close:function(){ac.close()}};}
$("export").onclick=function(){var sc=parse();if(!sc.length)return;var mime=pickMime();if(!mime||!canvas.captureStream){$("status").textContent=t("unsupported");return;}
 stop(true);var stream=canvas.captureStream(30),mus=$("music").checked?musicTrack():null;if(mus)mus.stream.getAudioTracks().forEach(function(a){stream.addTrack(a)});
 var rec=new MediaRecorder(stream,{mimeType:mime,videoBitsPerSecond:4e6}),chunks=[];rec.ondataavailable=function(e){if(e.data.size)chunks.push(e.data)};
 $("export").disabled=true;$("status").textContent=t("exporting");$("result").hidden=true;
 rec.onstop=function(){if(mus)mus.close();var ext=mime.indexOf("mp4")>-1?"mp4":"webm",blob=new Blob(chunks,{type:mime.split(";")[0]}),url=URL.createObjectURL(blob);
  $("vid").src=url;$("dl").href=url;$("dl").download="ai-step-guide-video."+ext;$("result").hidden=false;$("status").textContent=t("done");$("export").disabled=false;
  $("share").onclick=function(){var f=new File([blob],"ai-step-guide-video."+ext,{type:blob.type});if(navigator.canShare&&navigator.canShare({files:[f]}))navigator.share({files:[f],text:t("wm")}).catch(function(){});else $("dl").click();};};
 rec.start(250);run({voice:false,onEnd:function(){setTimeout(function(){rec.stop()},400);}});};
["theme","fmt"].forEach(function(i){$(i).onchange=function(){sizeCanvas();info();}});$("script").oninput=info;$("topic").oninput=function(){};
sizeCanvas();applyI18n();$("lang").textContent=LANG.toUpperCase();$("sample").click();
})();
