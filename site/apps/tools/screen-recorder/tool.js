/* Screen Recorder: screen / window / tab (+ webcam picture-in-picture on a canvas), camera only or microphone only,
   audio mixed with Web Audio, recorded by MediaRecorder. Nothing is uploaded. Pure part first (Node unit tests). */
(function(G){
var R={};
var VIDEO=['video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm','video/mp4;codecs=avc1.42E01E,mp4a.40.2','video/mp4'];
var AUDIO=['audio/webm;codecs=opus','audio/webm','audio/mp4','audio/ogg;codecs=opus'];
/* first supported type, '' = let the browser choose */
R.pickMime=function(kind,ok,hasAudio){var L=kind==='audio'?AUDIO:VIDEO;for(var i=0;i<L.length;i++){var m=L[i];if(kind!=='audio'&&hasAudio===false)m=m.replace(/,(opus|mp4a[.\d]*)$/,'');try{if(ok(m))return m}catch(e){}}return ''};
R.ext=function(mime,kind){mime=String(mime||'').toLowerCase();if(/mp4/.test(mime))return kind==='audio'?'m4a':'mp4';if(/ogg/.test(mime))return 'ogg';return 'webm'};
R.time=function(ms){var s=Math.max(0,Math.floor(ms/1000)),h=Math.floor(s/3600),m=Math.floor(s%3600/60);function p(n){return (n<10?'0':'')+n}return (h?h+':':'')+p(m)+':'+p(s%60)};
/* canvas size: keep the aspect ratio, longest side <= max, even numbers (video encoders) */
R.size=function(w,h,max){w=w||1280;h=h||720;var k=Math.min(1,(max||1920)/Math.max(w,h));return {w:Math.max(2,Math.round(w*k/2)*2),h:Math.max(2,Math.round(h*k/2)*2)}};
R.contain=function(sw,sh,W,H){var k=Math.min(W/sw,H/sh),w=sw*k,h=sh*k;return {x:(W-w)/2,y:(H-h)/2,w:w,h:h}};
/* overlay box (x,y,w,h) and the centre crop (sx,sy,sw,sh) of the camera picture. pct = width as % of the canvas width */
R.pip=function(W,H,cw,ch,corner,pct,shape){cw=cw||640;ch=ch||480;var w=Math.round(W*pct/100),h=shape==='circle'?w:Math.round(w*ch/cw),m=Math.round(Math.min(W,H)*0.03);
 if(h>H-2*m){var k=(H-2*m)/h;w=Math.round(w*k);h=Math.round(h*k)}
 var x=corner.charAt(1)==='l'?m:W-m-w,y=corner.charAt(0)==='t'?m:H-m-h,a=w/h,sw=cw,sh=ch;if(cw/ch>a)sw=ch*a;else sh=cw/a;
 return {x:x,y:y,w:w,h:h,sx:(cw-sw)/2,sy:(ch-sh)/2,sw:sw,sh:sh}};
G.ScreenRec=R;
})(typeof module!=='undefined'&&module.exports?module.exports:window);

(function(){if(typeof document==='undefined'||!window.AppKit)return;var K=AppKit,$=K.$,R=window.ScreenRec;
var md=navigator.mediaDevices||{},AC=window.AudioContext||window.webkitAudioContext;
var CAN={rec:typeof window.MediaRecorder==='function',canvas:!!(window.HTMLCanvasElement&&HTMLCanvasElement.prototype.captureStream),screen:!!md.getDisplayMedia,user:!!md.getUserMedia};
var el={};['unsup','mode','cd','audbox','mic','sys','sysl','pipbox','cam','corner','psize','shape','start','pause','stop','demo','time','msg','warn','cv','live','result','play','aplay','info','dl'].forEach(function(i){el[i]=$('#'+i)});
var S=null,url=null,LS='apps:screen-recorder',CHECK=['mic','sys','cam'],SEL=['mode','cd','corner','psize','shape'];
function say(k,v){el.msg.textContent=k?K.t(k,v):''}
function show(n,on){n.style.display=on?'block':'none'}
function save(){try{var o={};CHECK.forEach(function(k){o[k]=el[k].checked});SEL.forEach(function(k){o[k]=el[k].value});localStorage.setItem(LS,JSON.stringify(o))}catch(e){}}
function load(){try{var o=JSON.parse(localStorage.getItem(LS)||'{}')||{};CHECK.forEach(function(k){if(typeof o[k]==='boolean')el[k].checked=o[k]});SEL.forEach(function(k){var v=o[k];if(v!=null&&[].some.call(el[k].options,function(x){return x.value===v}))el[k].value=v})}catch(e){}}
/* which controls apply to the mode, and whether this browser can run it */
function why(mode){if(!CAN.rec)return 'u_rec';if(!CAN.user&&mode!=='screen')return 'u_media';if(mode==='screen'){if(!CAN.screen)return 'u_screen';if(el.cam.checked&&(!CAN.canvas||!CAN.user))return 'u_canvas'}return ''}
function ui(){var m=el.mode.value,busy=!!S,u=why(m);
 el.pipbox.style.display=m==='screen'?'':'none';el.audbox.style.display=m==='mic'?'none':'';el.sysl.style.display=m==='screen'?'':'none';
 el.unsup.hidden=!u;el.unsup.textContent=u?K.t(u):'';
 el.start.disabled=busy||!!u;el.demo.disabled=busy||!CAN.rec||!CAN.canvas;
 ['mode','cd','mic','sys','cam'].forEach(function(k){el[k].disabled=busy});
 el.stop.disabled=!busy;el.pause.disabled=!(S&&S.rec&&S.rec.pause);el.pause.textContent=K.t(S&&S.rec&&S.rec.state==='paused'?'resume':'pause')}
/* timer inside a worker: page timers are slowed down in hidden tabs, and requestAnimationFrame stops */
function ticker(fn,ms){try{var u=URL.createObjectURL(new Blob(['setInterval(function(){postMessage(0)},'+ms+')'],{type:'text/javascript'})),w=new Worker(u);w.onmessage=fn;
  return function(){w.terminate();URL.revokeObjectURL(u)}}catch(e){var t=setInterval(fn,ms);return function(){clearInterval(t)}}}
function elapsed(s){if(!s.t0)return 0;return (s.pausedAt||performance.now())-s.t0-s.paused}
function own(s,stream){s.streams.push(stream);return stream}
function release(s){if(s.dead)return;s.dead=true;s.stops.forEach(function(f){try{f()}catch(e){}});
 s.streams.forEach(function(st){st.getTracks().forEach(function(t){t.onended=null;t.stop()})});
 s.videos.forEach(function(v){v.pause();v.srcObject=null});if(s.ac&&s.ac.state!=='closed')s.ac.close().catch(function(){});
 el.live.srcObject=null;show(el.live,false);show(el.cv,false)}
function end(s,key){release(s);if(S===s)S=null;if(key)say(key);ui()}
function video(s,stream){var v=document.createElement('video');v.muted=true;v.playsInline=true;v.setAttribute('playsinline','');v.srcObject=stream;s.videos.push(v);
 return new Promise(function(res){var done=false;function ok(){if(!done){done=true;res(v)}}v.onloadedmetadata=ok;setTimeout(ok,3000);var p=v.play();if(p)p.catch(function(){})})}
/* the compositor: main picture, then the optional overlay; settings are read on every frame so they can change live */
function compose(s,size,main,over){var c=el.cv,x=c.getContext('2d');c.width=size.w;c.height=size.h;
 function draw(){x.fillStyle='#000';x.fillRect(0,0,c.width,c.height);main(x,c.width,c.height);
  if(!over)return;var o=over(),shape=el.shape.value,b=R.pip(c.width,c.height,o.w,o.h,el.corner.value,+el.psize.value,shape);
  x.save();x.beginPath();if(shape==='circle')x.arc(b.x+b.w/2,b.y+b.h/2,b.w/2,0,2*Math.PI);else x.rect(b.x,b.y,b.w,b.h);x.save();x.clip();
  if(o.src)x.drawImage(o.src,b.sx,b.sy,b.sw,b.sh,b.x,b.y,b.w,b.h);else o.paint(x,b);x.restore();
  x.lineWidth=Math.max(2,c.width/400);x.strokeStyle='#fff';x.stroke();x.restore()}
 draw();s.stops.push(ticker(draw,1000/30));show(c,true);return own(s,c.captureStream(30)).getVideoTracks()[0]}
/* one audio track from several sources (a single source is recorded as it is) */
function mix(s,tracks){if(tracks.length<2||!s.ac)return tracks[0]||null;var d=s.ac.createMediaStreamDestination();
 tracks.forEach(function(t){s.ac.createMediaStreamSource(new MediaStream([t])).connect(d)});return own(s,d.stream).getAudioTracks()[0]}
function clearResult(){el.result.hidden=true;el.play.removeAttribute('src');el.aplay.removeAttribute('src');el.dl.removeAttribute('href');if(url){URL.revokeObjectURL(url);url=null}}
function begin(s,vTrack,aTrack){var kind=vTrack?'video':'audio',tracks=[vTrack,aTrack].filter(Boolean),stream=new MediaStream(tracks),
  mime=R.pickMime(kind,function(m){return !MediaRecorder.isTypeSupported||MediaRecorder.isTypeSupported(m)},!!aTrack),rec;
 try{rec=new MediaRecorder(stream,mime?{mimeType:mime}:{})}catch(e){rec=new MediaRecorder(stream)}
 var chunks=[];s.rec=rec;s.kind=kind;
 rec.ondataavailable=function(e){if(e.data&&e.data.size)chunks.push(e.data)};
 rec.onerror=function(){say('e_rec');stopAll()};
 rec.onstop=function(){var dur=elapsed(s),type=rec.mimeType||(chunks[0]&&chunks[0].type)||mime,blob=new Blob(chunks,{type:type});release(s);if(S===s)S=null;
  if(!blob.size){say('e_empty');ui();return}
  clearResult();url=URL.createObjectURL(blob);var p=kind==='video'?el.play:el.aplay;show(el.play,kind==='video');show(el.aplay,kind==='audio');p.src=url;
  var ext=R.ext(type,kind),d=new Date().toISOString().slice(0,19).replace(/[-:]/g,'').replace('T','-');
  el.dl.href=url;el.dl.download=(s.demo?'example-':'recording-')+d+'.'+ext;
  el.info.textContent=K.t('r_info',{fmt:ext.toUpperCase(),mb:K.num(blob.size/1048576,2),time:R.time(dur)});el.result.hidden=false;say('done');ui()};
 rec.start(1000);s.t0=performance.now();s.paused=0;say(s.demo?'demo_rec':'recording');
 s.stops.push(ticker(function(){el.time.textContent=R.time(elapsed(s));if(s.demo&&elapsed(s)>=4000)stopAll()},200));ui()}
function stopAll(){var s=S;if(!s)return;if(s.rec&&s.rec.state!=='inactive'){s.rec.stop();el.stop.disabled=el.pause.disabled=true}else if(!s.rec)end(s,'cancelled')}
function countdown(s,n){return new Promise(function(res){if(!n)return res();var left=n;say('countdown',{n:left});el.time.textContent=String(left);
 var off=ticker(function(){if(s.dead){off();return}left--;if(left>0){say('countdown',{n:left});el.time.textContent=String(left)}else{off();el.time.textContent='00:00';res()}},1000);s.stops.push(off)})}
function session(demo){var s={streams:[],stops:[],videos:[],ac:null,demo:demo};S=s;clearResult();el.warn.textContent='';el.time.textContent='00:00';
 /* created inside the click so that it may start (autoplay rules) */
 if(AC)try{s.ac=new AC();s.ac.resume().catch(function(){})}catch(e){}ui();return s}
function fail(s,what,e){if(s.dead)return;var n=e&&e.name;end(s);say(what==='screen'&&(n==='NotAllowedError'||n==='AbortError')?'e_screen':n==='NotAllowedError'||n==='SecurityError'?'e_denied':n==='NotFoundError'?'e_nodev':'e_start')}
/* ask for one stream; release it at once if the user pressed Stop meanwhile */
function ask(s,what,p){return p.then(function(st){if(s.dead){st.getTracks().forEach(function(t){t.stop()});throw {name:'Stopped'}}return own(s,st)},function(e){fail(s,what,e);throw e})}
function startReal(){var m=el.mode.value;if(S||why(m))return;var wantCam=m==='camera'||(m==='screen'&&el.cam.checked),wantMic=m==='mic'||el.mic.checked,s=session(false),scr=null,cam=null,mic=null,sys=el.sys.checked;say('asking');
 /* getDisplayMedia must be the first request: it needs the click */
 var p=m==='screen'?ask(s,'screen',md.getDisplayMedia({video:{frameRate:30},audio:sys})):Promise.resolve(null);
 p.then(function(st){scr=st;if(scr)scr.getVideoTracks()[0].onended=function(){stopAll()};
   return wantCam?ask(s,'user',md.getUserMedia({video:{width:{ideal:1280},height:{ideal:720}}})):null})
 .then(function(st){cam=st;return wantMic?ask(s,'user',md.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true}})):null})
 .then(function(st){mic=st;
   if(scr&&sys&&!scr.getAudioTracks().length)el.warn.textContent=K.t('w_nosys');
   var live=scr||cam;if(live){el.live.srcObject=new MediaStream(live.getVideoTracks());show(el.live,true)}
   var pip=scr&&cam;return pip?Promise.all([video(s,scr),video(s,cam)]):null})
 .then(function(v){return countdown(s,+el.cd.value).then(function(){return v})})
 .then(function(v){if(s.dead)return;var vt=null;
   if(v){var a=v[0],b=v[1];show(el.live,false);el.live.srcObject=null;
     vt=compose(s,R.size(a.videoWidth,a.videoHeight,1920),function(x,W,H){var q=R.contain(a.videoWidth||W,a.videoHeight||H,W,H);x.drawImage(a,q.x,q.y,q.w,q.h)},function(){return {src:b,w:b.videoWidth,h:b.videoHeight}})}
   else if(scr)vt=scr.getVideoTracks()[0];else if(cam)vt=cam.getVideoTracks()[0];
   var at=[];if(scr)at=at.concat(scr.getAudioTracks().slice(0,1));if(mic)at=at.concat(mic.getAudioTracks().slice(0,1));
   if(at.length>1&&!s.ac){at=at.slice(-1);el.warn.textContent=K.t('w_nomix')}
   begin(s,vt,mix(s,at))})
 .catch(function(e){if(!s.dead)fail(s,'start',e)})}
/* example: a drawn animation, a drawn "webcam" bubble and a tone, through the same compositor and recorder. No permissions. */
function startDemo(){if(S||!CAN.rec||!CAN.canvas)return;var s=session(true),t0=performance.now();
 try{var audio=null;if(s.ac){var d=s.ac.createMediaStreamDestination(),o=s.ac.createOscillator(),g=s.ac.createGain();g.gain.value=0.2;o.frequency.value=440;o.connect(g);g.connect(d);o.start();audio=own(s,d.stream).getAudioTracks()[0]}
  var vt=compose(s,{w:1280,h:720},function(x,W,H){var t=(performance.now()-t0)/1000;x.fillStyle='#16213a';x.fillRect(0,0,W,H);
    for(var i=0;i<6;i++){x.fillStyle=['#22d3ee','#facc15','#4ade80','#c084fc','#fb7185','#e8edf8'][i];x.fillRect((t*220+i*230)%(W+160)-160,150+i*80,160,48)}
    x.fillStyle='#fff';x.font='700 48px system-ui,sans-serif';x.textAlign='center';x.fillText(K.t('demo_text'),W/2,90);x.fillText(t.toFixed(1)+' s',W/2,H-40)},
   function(){return {w:640,h:480,paint:function(x,b){x.fillStyle='#0e7490';x.fillRect(b.x,b.y,b.w,b.h);x.fillStyle='#fff';var cx=b.x+b.w/2,cy=b.y+b.h/2,r=b.w/8;
     x.beginPath();x.arc(cx,cy-r,r,0,2*Math.PI);x.fill();x.beginPath();x.arc(cx,cy+r*2.4,r*2,Math.PI,2*Math.PI);x.fill()}}});
  begin(s,vt,audio)}catch(e){fail(s,'start',e)}}
el.start.addEventListener('click',startReal);
el.demo.addEventListener('click',startDemo);
el.stop.addEventListener('click',stopAll);
el.pause.addEventListener('click',function(){var s=S;if(!s||!s.rec)return;
 if(s.rec.state==='recording'){s.rec.pause();s.pausedAt=performance.now();say('paused')}else if(s.rec.state==='paused'){s.paused+=performance.now()-s.pausedAt;s.pausedAt=0;s.rec.resume();say('recording')}ui()});
CHECK.concat(SEL).forEach(function(k){el[k].addEventListener('change',function(){save();ui()})});
window.addEventListener('beforeunload',function(e){if(S&&S.rec){e.preventDefault();e.returnValue=''}});
window.addEventListener('pagehide',function(e){if(S&&!e.persisted)release(S)});
load();if(!CAN.screen&&el.mode.value==='screen'){el.mode.value=CAN.user?'camera':'screen';if(CAN.user){el.warn.textContent=K.t('u_screen')}}
ui();
})();
