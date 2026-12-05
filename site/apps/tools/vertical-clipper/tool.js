/* Vertical Clipper: cut clips from a local video, reframe to 9:16, burn in SRT/VTT captions, record in the browser.
   The pure part (module.exports.Clipper in Node) is unit-tested in site/apps/tests/test_vertical-clipper.cjs */
(function(root){
var C=root.Clipper={};
function clamp(v,a,b){return Math.min(b,Math.max(a,v))}
C.sec=function(s){var m=/^(?:(\d+):)?(\d{1,2}):(\d{1,2})(?:[.,](\d{1,3}))?$/.exec(String(s).trim());
 return m?(+(m[1]||0))*3600+(+m[2])*60+(+m[3])+(m[4]?+('0.'+m[4]):0):NaN};
/* SRT and WebVTT: any block with a "-->" line is a cue; NOTE/STYLE blocks have none */
C.parse=function(text){var out=[];String(text).replace(/^﻿/,'').replace(/\r\n?/g,'\n').split(/\n[ \t]*\n/).forEach(function(b){
  var L=b.split('\n'),i=0;if(/^(NOTE|STYLE|REGION)\b/.test(L[0]))return;while(i<L.length&&L[i].indexOf('-->')<0)i++;if(i>=L.length)return;
  var p=L[i].split('-->'),s=C.sec(p[0]),e=C.sec(String(p[1]).trim().split(/\s+/)[0]);
  var t=L.slice(i+1).join(' ').replace(/<[^>]*>/g,'').replace(/\{\\[^}]*\}/g,'').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&').replace(/\s+/g,' ').trim();
  if(t&&e>s)out.push({s:s,e:e,t:t})});
 return out.sort(function(a,b){return a.s-b.s})};
/* words with "space before" flag; scripts written without spaces are cut with Intl.Segmenter (or per character) */
var NOSP=/[฀-໿က-႟ក-៿぀-ヿ㐀-鿿豈-﫿]/;
C.tokens=function(text){var out=[];String(text).split(/\s+/).filter(Boolean).forEach(function(w){
  var parts=[w];if(NOSP.test(w)){if(typeof Intl!=='undefined'&&Intl.Segmenter){parts=[];Array.from(new Intl.Segmenter(undefined,{granularity:'word'}).segment(w)).forEach(function(g){if(!g.isWordLike&&parts.length)parts[parts.length-1]+=g.segment;else parts.push(g.segment)})}else parts=Array.from(w)}
  parts.forEach(function(p,i){out.push({t:p,sp:i===0&&out.length>0})})});return out};
/* ESTIMATED word timing: the cue duration is shared in proportion to word length. Not measured from audio. */
C.timing=function(cue){var tk=C.tokens(cue.t),sum=tk.reduce(function(a,w){return a+Array.from(w.t).length+1},0),t=cue.s,d=cue.e-cue.s;
 return tk.map(function(w,i){var s=t;t=i===tk.length-1?cue.e:t+d*(Array.from(w.t).length+1)/sum;return {t:w.t,sp:w.sp,s:s,e:t}})};
/* cue time = position inside the clip minus the offset (positive offset = captions later) */
C.cueAt=function(cues,videoTime,clipStart,offset){var t=videoTime-clipStart-(offset||0);for(var i=0;i<cues.length;i++)if(t>=cues[i].s&&t<cues[i].e)return {cue:cues[i],t:t};return null};
/* source rectangle for "crop": largest tw:th rectangle, divided by zoom, placed by x/y percent of the free space */
C.crop=function(sw,sh,tw,th,zoom,x,y){var a=tw/th,w=sw,h=sw/a;if(h>sh){h=sh;w=sh*a}var z=clamp(+zoom||1,1,4);w/=z;h/=z;
 return {x:(sw-w)*clamp(x,0,100)/100,y:(sh-h)*clamp(y,0,100)/100,w:w,h:h}};
C.fit=function(sw,sh,tw,th){var k=Math.min(tw/sw,th/sh),w=sw*k,h=sh*k;return {x:(tw-w)/2,y:(th-h)/2,w:w,h:h}};
/* null when the range cannot be exported */
C.range=function(s,e,dur){s=+s;e=+e;if(!isFinite(s)||!isFinite(e))return null;s=Math.max(0,s);e=Math.min(dur,e);return e-s>=0.2?{s:s,e:e}:null};
C.wrap=function(words,measure,max){var lines=[],line=[],s='';words.forEach(function(w,i){var n=line.length?s+(w.sp?' ':'')+w.t:w.t;
  if(line.length&&measure(n)>max){lines.push(line);line=[];n=w.t}line.push(i);s=n});if(line.length)lines.push(line);return lines};
C.fmt=function(t){t=Math.max(0,t||0);var d=Math.round(t*10),m=Math.floor(d/600),s=(d%600)/10;return m+':'+(s<10?'0':'')+s.toFixed(1)};
C.name=function(base,i){return (String(base).replace(/\.[^.]+$/,'').toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu,'-').replace(/^-|-$/g,'').slice(0,40)||'video')+'-clip'+i+'-9x16'};
C.srt=function(cues){function ts(t){var ms=Math.round(t*1000),p=function(n,l){return String(n).padStart(l||2,'0')};return p(Math.floor(ms/3600000))+':'+p(Math.floor(ms/60000)%60)+':'+p(Math.floor(ms/1000)%60)+','+p(ms%1000,3)}
 return cues.map(function(c,i){return (i+1)+'\n'+ts(c.s)+' --> '+ts(c.e)+'\n'+c.t+'\n'}).join('\n')};
})(typeof module!=='undefined'&&module.exports?module.exports:window);

if(typeof document!=='undefined'&&typeof window!=='undefined'&&window.AppKit)(function(){
var K=AppKit,C=window.Clipper,W=window,$=K.$,T=K.t,el={};
['file','msg','aw','vid','work','cv','guide','play','seek','now','guides','ed','clips','add','del','start','end','setS','setE','mode','px','py','zoom','sub','subMsg','subDel','off','size','vpos','kar','res','eta','exp','expAll','rbox','prog','cancel','rmsg','out','unsup','fmtL'].forEach(function(i){el[i]=document.getElementById(i)});
var v=el.vid,cv=el.cv,x=cv.getContext&&cv.getContext('2d'),clips=[],cur=0,dur=0,url=null,fname='',raf=0,playing=false,job=null,demo=false,gen=0,AC=null,srcNode=null,recDest=null,outs=[];
function mime(){if(!W.MediaRecorder||!cv.captureStream)return null;var c=['video/mp4;codecs=avc1.42E01E,mp4a.40.2','video/mp4','video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm'];
 for(var i=0;i<c.length;i++)if(MediaRecorder.isTypeSupported&&MediaRecorder.isTypeSupported(c[i]))return c[i];return ''}
var MIME=mime(),CAN=MIME!==null;
if(!CAN)el.unsup.hidden=false;else if(MIME)el.fmtL.textContent=T('fmt_here',{f:MIME.indexOf('mp4')>0?'MP4':'WebM'});
var LS='apps:vertical-clipper';
try{var st=JSON.parse(localStorage.getItem(LS)||'{}');if(st.res==='1080')el.res.value='1080';if(st.guides===false)el.guides.checked=false;var DEF={mode:st.mode==='fit'?'fit':'crop',kar:!!st.kar,size:+st.size||5,vpos:+st.vpos||70}}catch(e){}
DEF=DEF||{mode:'crop',kar:false,size:5,vpos:70};
function save(){var c=clips[cur]||DEF;try{localStorage.setItem(LS,JSON.stringify({res:el.res.value,guides:el.guides.checked,mode:c.mode,kar:c.kar,size:c.size,vpos:c.vpos}))}catch(e){}}
function say(k,vars){el.msg.textContent=k?T(k,vars):''}
function newClip(s,e){var b=clips[cur]||DEF;return {s:s,e:e,mode:b.mode,x:b.x==null?50:b.x,y:b.y==null?50:b.y,zoom:b.zoom||1,kar:b.kar,size:b.size,vpos:b.vpos,off:0,cues:[],sub:''}}

/* ---- drawing ---- */
var s1=document.createElement('canvas'),s2=document.createElement('canvas');s1.width=108;s1.height=192;s2.width=27;s2.height=48;
function draw(){var c=clips[cur];if(!c||!x)return;var Wd=cv.width,H=cv.height,sw=v.videoWidth,sh=v.videoHeight;x.fillStyle='#000';x.fillRect(0,0,Wd,H);if(!sw||v.readyState<2)return;
 if(c.mode==='fit'){var b=C.crop(sw,sh,9,16,1,50,50),a=s1.getContext('2d'),d=s2.getContext('2d');a.drawImage(v,b.x,b.y,b.w,b.h,0,0,108,192);d.drawImage(s1,0,0,27,48);a.drawImage(s2,0,0,108,192);
  x.imageSmoothingEnabled=true;x.drawImage(s1,0,0,Wd,H);x.fillStyle='rgba(0,0,0,.35)';x.fillRect(0,0,Wd,H);var f=C.fit(sw,sh,Wd,H);x.drawImage(v,f.x,f.y,f.w,f.h)}
 else{var r=C.crop(sw,sh,Wd,H,c.zoom,c.x,c.y);x.drawImage(v,r.x,r.y,r.w,r.h,0,0,Wd,H)}
 caption(c,Wd,H)}
function caption(c,Wd,H){var hit=C.cueAt(c.cues,v.currentTime,c.s,c.off);if(!hit)return;var words=C.timing(hit.cue),px=Math.round(Wd*c.size/100),lh=px*1.3;
 var rtl=/[֐-ࣿיִ-ﻼ]/.test(hit.cue.t);
 x.save();x.direction=rtl?'rtl':'ltr';x.font='800 '+px+'px system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=px*.2;x.strokeStyle='rgba(0,0,0,.85)';
 var lines=C.wrap(words,function(s){return x.measureText(s).width},Wd*.82),act=0;words.forEach(function(w,i){if(hit.t>=w.s)act=i});
 var li=0;lines.forEach(function(l,i){if(l.indexOf(act)>-1)li=i});var from=Math.floor(li/3)*3,show=lines.slice(from,from+3),y=H*c.vpos/100-(show.length-1)*lh/2;
 show.forEach(function(l){var text=l.map(function(i,n){return (n&&words[i].sp?' ':'')+words[i].t}).join('');
  if(!c.kar){x.textAlign='center';x.strokeText(text,Wd/2,y);x.fillStyle='#fff';x.fillText(text,Wd/2,y)}
  else{var total=x.measureText(text).width,pos=rtl?(Wd+total)/2:(Wd-total)/2;x.textAlign=rtl?'right':'left';
   l.forEach(function(i,n){var w=words[i],gap=n&&w.sp?x.measureText(' ').width:0,wd=x.measureText(w.t).width;pos+=rtl?-gap:gap;x.strokeText(w.t,pos,y);x.fillStyle=i===act?'#facc15':'#fff';x.fillText(w.t,pos,y);pos+=rtl?-wd:wd})}
  y+=lh});x.restore()}
function clock(){el.seek.value=v.currentTime;el.now.textContent=C.fmt(v.currentTime)}
function setSize(){var h=el.res.value==='1080';cv.width=h?1080:720;cv.height=h?1920:1280;draw()}

/* ---- preview ---- */
function stopPlay(){playing=false;cancelAnimationFrame(raf);v.pause();el.play.textContent=T('b_play');el.play.setAttribute('aria-pressed','false')}
function loop(){if(!playing)return;var c=clips[cur];draw();clock();if(v.ended||v.currentTime>=c.e){stopPlay();return}raf=requestAnimationFrame(loop)}
el.play.addEventListener('click',function(){if(playing){stopPlay();return}var c=clips[cur];if(!c||job)return;if(AC)AC.resume();
 if(v.currentTime<c.s||v.currentTime>=c.e-.05)v.currentTime=c.s;v.muted=false;
 v.play().then(function(){playing=true;el.play.textContent=T('b_pause');el.play.setAttribute('aria-pressed','true');loop()},function(){say('e_play')})});
el.seek.addEventListener('input',function(){if(job)return;stopPlay();v.currentTime=+el.seek.value;el.now.textContent=C.fmt(+el.seek.value)});
v.addEventListener('seeked',function(){if(!job){draw();clock()}});
v.addEventListener('loadeddata',function(){draw()});

/* ---- clips ---- */
function list(){el.clips.textContent='';clips.forEach(function(c,i){var li=document.createElement('li'),b=document.createElement('button');b.type='button';b.className='btn sm';b.setAttribute('aria-pressed',i===cur);
  var a=document.createElement('span'),t=document.createElement('span');a.textContent=T('clip_n',{n:i+1});t.dir='ltr';t.textContent=C.fmt(c.s)+' – '+C.fmt(c.e);b.appendChild(a);b.appendChild(t);
  b.addEventListener('click',function(){select(i);var q=el.clips.querySelectorAll('button')[i];if(q)q.focus()});li.appendChild(b);el.clips.appendChild(li)});
 var total=0;clips.forEach(function(c){var r=C.range(c.s,c.e,dur);if(r)total+=r.e-r.s});var c0=clips[cur],r0=c0&&C.range(c0.s,c0.e,dur);
 el.eta.textContent=T('eta',{a:K.num(r0?r0.e-r0.s:0,1),b:K.num(total,1)});el.del.disabled=clips.length<2}
function fill(){var c=clips[cur];el.start.value=+c.s.toFixed(2);el.end.value=+c.e.toFixed(2);el.mode.value=c.mode;el.px.value=c.x;el.py.value=c.y;el.zoom.value=c.zoom;el.off.value=c.off;el.size.value=c.size;el.vpos.value=c.vpos;el.kar.checked=c.kar;
 el.px.disabled=el.py.disabled=el.zoom.disabled=c.mode==='fit';el.subDel.hidden=!c.cues.length;el.subMsg.textContent=c.cues.length?T('sub_ok',{f:c.sub,n:c.cues.length}):T('sub_none')}
function select(i){stopPlay();cur=i;fill();list();v.currentTime=clips[i].s;draw()}
el.add.addEventListener('click',function(){if(clips.length>=20){say('e_max');return}var s=v.currentTime<dur-.2?v.currentTime:0;clips.push(newClip(s,Math.min(dur,s+30)));select(clips.length-1)});
el.del.addEventListener('click',function(){if(clips.length<2)return;clips.splice(cur,1);select(Math.max(0,cur-1))});
function times(){var c=clips[cur],s=parseFloat(el.start.value),e=parseFloat(el.end.value),r=C.range(s,e,dur);document.getElementById('rng').textContent=r?'':T('e_range');if(!r){fill();return}c.s=r.s;c.e=r.e;say();fill();list();draw()}
el.start.addEventListener('change',function(){times();v.currentTime=clips[cur].s});el.end.addEventListener('change',times);
el.setS.addEventListener('click',function(){el.start.value=v.currentTime.toFixed(2);times()});
el.setE.addEventListener('click',function(){el.end.value=v.currentTime.toFixed(2);times()});
[['mode','mode'],['px','x'],['py','y'],['zoom','zoom'],['off','off'],['size','size'],['vpos','vpos'],['kar','kar']].forEach(function(p){var e=el[p[0]];e.addEventListener(p[0]==='mode'||p[0]==='kar'?'change':'input',function(){var c=clips[cur];if(!c)return;
  c[p[1]]=p[1]==='kar'?e.checked:p[1]==='mode'?e.value:(parseFloat(e.value)||0);if(p[1]==='mode')el.px.disabled=el.py.disabled=el.zoom.disabled=c.mode==='fit';save();draw()})});
el.res.addEventListener('change',function(){setSize();save()});
el.guides.addEventListener('change',function(){el.guide.hidden=!el.guides.checked;save()});el.guide.hidden=!el.guides.checked;

/* ---- captions file ---- */
el.sub.addEventListener('change',function(){var f=el.sub.files[0],c=clips[cur];if(!f||!c)return;el.sub.value='';
 if(f.size>2e6){el.subMsg.textContent=T('e_sub');return}
 var r=new FileReader();r.onload=function(){var q=C.parse(r.result);if(!q.length){el.subMsg.textContent=T('e_sub');return}c.cues=q;c.sub=f.name;if(c===clips[cur]){fill();draw()}};r.onerror=function(){el.subMsg.textContent=T('e_sub')};r.readAsText(f)});
el.subDel.addEventListener('click',function(){var c=clips[cur];c.cues=[];c.sub='';fill();draw()});

/* ---- does the source have sound? true, false, or null when this engine cannot tell (then say nothing).
   Engines with only decoded-byte counters (Chromium) can answer after playback, not at load. ---- */
function hasAudio(played){if(typeof v.mozHasAudio==='boolean')return v.mozHasAudio;
 if(v.audioTracks){if(v.audioTracks.length)return true;return v.videoTracks&&v.videoTracks.length?false:null}
 if(v.webkitAudioDecodedByteCount>0)return true;
 return played&&v.webkitAudioDecodedByteCount===0&&v.webkitVideoDecodedByteCount>0?false:null}
function warnAudio(no){el.aw.textContent=no?T('src_silent'):'';el.aw.hidden=!no}

/* ---- load video ---- */
function clearOut(){outs.forEach(function(u){URL.revokeObjectURL(u)});outs=[];el.out.textContent='';el.rmsg.textContent=''}
el.file.addEventListener('change',function(){var f=el.file.files[0];if(!f||job)return;var my=++gen,isDemo=demo;demo=false;stopPlay();clearOut();el.work.hidden=true;warnAudio(false);clips=[];cur=0;
 if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(f);fname=f.name;say('loading');
 var timer=setTimeout(function(){fail('e_load')},20000),done=false;
 function fail(k){if(done||my!==gen)return;done=true;clearTimeout(timer);say(k)}
 function ready(){if(done||my!==gen)return;if(!isFinite(v.duration))return;done=true;clearTimeout(timer);v.ondurationchange=v.ontimeupdate=null;
  if(!v.videoWidth){say('e_novideo');return}dur=v.duration;el.seek.max=dur;el.work.hidden=false;
  if(isDemo){var a=newClip(.5,Math.min(dur,3.5));a.mode='crop';a.kar=true;a.x=50;clips=[a];var b=newClip(Math.min(2,dur-1),dur);b.mode='fit';b.kar=false;clips.push(b)}else clips=[newClip(0,Math.min(dur,30))];
  warnAudio(hasAudio(false)===false);
  setSize();select(0);say(isDemo?'demo_ready':'ready',{a:C.fmt(dur),b:'\u2066'+v.videoWidth+' × '+v.videoHeight+'\u2069'});
  if(isDemo){var cues=[{s:0,e:1.5,t:T('demo_c1')},{s:1.5,e:3,t:T('demo_c2')}];K.setFiles(el.sub,new File([C.srt(cues)],'example.srt',{type:'text/plain'}))}}
 v.onerror=function(){fail('e_load')};
 v.onloadedmetadata=function(){if(my!==gen)return;if(isFinite(v.duration))ready();
  else{/* recordings often have no duration until the browser has seeked to the end */v.ondurationchange=v.ontimeupdate=function(){if(isFinite(v.duration)){v.ondurationchange=v.ontimeupdate=null;v.currentTime=0;ready()}};v.currentTime=1e101}};
 v.src=url;v.load()});

/* ---- one-click example: a 6 s synthetic landscape video with tones, recorded here ---- */
function example(){if(!CAN){say('unsupported');return Promise.reject(new Error('unsupported'))}
 if(document.hidden){say('e_hidden');return Promise.reject(new Error('hidden'))}
 say('demo_making');var c=document.createElement('canvas');c.width=640;c.height=360;var g=c.getContext('2d');
 function paint(t){var gr=g.createLinearGradient(0,0,640,360);gr.addColorStop(0,'#0e7490');gr.addColorStop(1,'#6d28d9');g.fillStyle=gr;g.fillRect(0,0,640,360);
  g.fillStyle='rgba(255,255,255,.18)';for(var i=0;i<640;i+=80)g.fillRect(i,0,2,360);g.fillStyle='#facc15';g.beginPath();g.arc(320+170*Math.sin(t*1.4),180,55,0,7);g.fill();
  g.fillStyle='#fff';g.font='700 44px system-ui,sans-serif';g.textAlign='center';g.fillText(t.toFixed(1)+' s',320,70)}
 paint(0);var stream=c.captureStream(30),ac=null,osc=null,Ctx=W.AudioContext||W.webkitAudioContext;
 try{if(Ctx){ac=new Ctx();ac.resume();var d=ac.createMediaStreamDestination(),gn=ac.createGain();osc=ac.createOscillator();gn.gain.value=.08;osc.frequency.value=330;[1,2,3,4,5].forEach(function(s){osc.frequency.setValueAtTime(330+55*s,ac.currentTime+s)});osc.connect(gn);gn.connect(d);d.stream.getAudioTracks().forEach(function(t){stream.addTrack(t)});osc.start()}}catch(e){}
 return new Promise(function(res,rej){var chunks=[],mr;function clean(){stream.getTracks().forEach(function(t){t.stop()});if(ac)ac.close()}
  try{mr=new MediaRecorder(stream,MIME?{mimeType:MIME}:{})}catch(e){clean();say('e_rec');rej(e);return}
  mr.ondataavailable=function(e){if(e.data&&e.data.size)chunks.push(e.data)};
  mr.onstop=function(){clean();var type=(mr.mimeType||MIME||'video/webm').split(';')[0];if(!chunks.length){say('e_rec');rej(new Error('empty'));return}demo=true;res(new File(chunks,'example.'+(type.indexOf('mp4')>0?'mp4':'webm'),{type:type}))};
  mr.start(250);var t0=performance.now(),iv=setInterval(function(){var t=(performance.now()-t0)/1000;paint(Math.min(t,6));if(t>=6){clearInterval(iv);mr.stop()}},33)})}
K.sample('file',example);

/* ---- export: real-time recording of the canvas + the video's own audio ---- */
function audioTrack(){var Ctx=W.AudioContext||W.webkitAudioContext;if(!Ctx)return null;
 try{if(!AC)AC=new Ctx();AC.resume();if(!srcNode){var d=AC.createMediaStreamDestination(),n=AC.createMediaElementSource(v);n.connect(AC.destination);n.connect(d);srcNode=n;recDest=d}return recDest.stream.getAudioTracks()[0]||null}catch(e){return null}}
function seekTo(t){return new Promise(function(res,rej){if(Math.abs(v.currentTime-t)<.01&&!v.seeking){res();return}
  var to=setTimeout(function(){v.removeEventListener('seeked',ok);rej(new Error('seek'))},15000);function ok(){clearTimeout(to);v.removeEventListener('seeked',ok);res()}v.addEventListener('seeked',ok);v.currentTime=t})}
function record(i,at){var c=clips[i],r=C.range(c.s,c.e,dur);return seekTo(r.s).then(function(){return new Promise(function(res,rej){
  if(job.stop){rej(new Error(job.stop));return}
  cur=i;draw();var stream=cv.captureStream(30);if(at)stream.addTrack(at.clone());var mr,chunks=[],iv=0,frame=0,last=-1,stuck=Date.now(),over=false,why='';
  function clean(){over=true;cancelAnimationFrame(frame);clearInterval(iv);v.pause();stream.getTracks().forEach(function(t){t.stop()});job.end=null}
  try{mr=new MediaRecorder(stream,MIME?{mimeType:MIME,videoBitsPerSecond:el.res.value==='1080'?8e6:5e6}:{})}catch(e){clean();rej(new Error('e_rec'));return}
  function end(k){if(over)return;why=why||k||'';over=true;if(mr.state!=='inactive')mr.stop();else{clean();rej(new Error(why||'e_rec'))}}
  job.end=end;
  mr.ondataavailable=function(e){if(e.data&&e.data.size)chunks.push(e.data)};
  mr.onerror=function(){end('e_rec')};
  mr.onstop=function(){clean();if(why){rej(new Error(why));return}if(!chunks.length){rej(new Error('e_rec'));return}
   var type=(mr.mimeType||MIME||'video/webm').split(';')[0];res({blob:new Blob(chunks,{type:type}),ext:type.indexOf('mp4')>0?'mp4':'webm'})};
  function tick(){if(over)return;draw();clock();el.prog.value=(job.done+Math.min(1,(v.currentTime-r.s)/(r.e-r.s)))/job.total;if(v.currentTime>=r.e||v.ended){end();return}frame=requestAnimationFrame(tick)}
  v.play().then(function(){if(over)return;mr.start(500);stuck=Date.now();tick();iv=setInterval(function(){if(v.currentTime!==last){last=v.currentTime;stuck=Date.now()}else if(Date.now()-stuck>8000)end('e_stall')},500)},function(){clean();rej(new Error('e_play'))})})})}
function exportClips(ids){if(job||!clips.length)return;if(!CAN){el.rmsg.textContent=T('unsupported');return}if(document.hidden){el.rmsg.textContent=T('e_hidden');return}
 for(var k=0;k<ids.length;k++)if(!C.range(clips[ids[k]].s,clips[ids[k]].e,dur)){el.rmsg.textContent=T('e_range');return}
 stopPlay();clearOut();var back=cur,at=audioTrack();v.muted=false;v.volume=1;
 /* unlock playback while we still have the click (needed where play() requires a user gesture) */
 var p=v.play();if(p)p.catch(function(){});v.pause();
 job={done:0,total:ids.length,stop:'',end:null};el.ed.disabled=true;el.file.disabled=true;el.play.disabled=true;el.seek.disabled=true;var ex=$('[data-sample="file"]');if(ex)ex.disabled=true;el.rbox.hidden=false;el.prog.value=0;
 var chain=Promise.resolve();ids.forEach(function(i){chain=chain.then(function(){if(job.stop)throw new Error(job.stop);el.rmsg.textContent=T('recording',{n:job.done+1,a:job.total});return record(i,at).then(function(o){result(i,o);job.done++})})});
 chain.then(function(){var no=hasAudio(true)===false;warnAudio(no);el.rmsg.textContent=T('done',{n:job.done})+(no?' '+T('src_silent'):at?'':' '+T('no_audio'))},function(e){el.rmsg.textContent=T(/^(e_hidden|e_stall|e_play|e_rec|cancelled)$/.test(e.message)?e.message:'e_rec')}).then(function(){
  job=null;el.ed.disabled=false;el.file.disabled=false;el.play.disabled=false;el.seek.disabled=false;if(ex)ex.disabled=false;el.rbox.hidden=true;select(back)})}
function result(i,o){var u=URL.createObjectURL(o.blob),name=C.name(fname,i+1)+'.'+o.ext,li=document.createElement('li'),pv=document.createElement('video'),a=document.createElement('a'),s=document.createElement('p');outs.push(u);
 pv.controls=true;pv.playsInline=true;pv.preload='metadata';pv.src=u;pv.setAttribute('aria-label',T('clip_n',{n:i+1}));a.className='btn sm';a.href=u;a.download=name;a.textContent=T('download')+' · '+name;s.className='small';s.textContent=K.num(o.blob.size/1048576,2)+' MB · '+o.ext.toUpperCase();
 li.appendChild(pv);li.appendChild(a);li.appendChild(s);el.out.appendChild(li)}
function abort(k){if(!job)return;job.stop=k;if(job.end)job.end(k)}
el.exp.addEventListener('click',function(){exportClips([cur])});
el.expAll.addEventListener('click',function(){exportClips(clips.map(function(c,i){return i}))});
el.cancel.addEventListener('click',function(){abort('cancelled')});
document.addEventListener('visibilitychange',function(){if(!document.hidden)return;if(job)abort('e_hidden');else if(playing)stopPlay()});
if(!CAN){el.exp.disabled=el.expAll.disabled=true;var chip=$('[data-sample="file"]');if(chip)chip.disabled=true}
})();
