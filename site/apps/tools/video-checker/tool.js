(function(){
/* ---- pure part (unit-tested in site/apps/tests/test_video-checker.cjs) ---- */
var V={};
/* ITU-R BS.1770-4, 48 kHz coefficients: stage 1 high shelf, stage 2 high-pass */
var PRE=[1.53512485958697,-2.69169618940638,1.19839281085285,-1.69065929318241,0.73248077421585],
 RLB=[1,-2,1,-1.99004745483398,0.99007225036621];
V.RATE=48000;
/* channel weights, Web Audio order: L R C LFE SL SR; quad L R SL SR */
V.weights=function(n){if(n===6)return [1,1,1,0,1.41,1.41];if(n===5)return [1,1,1,1.41,1.41];if(n===4)return [1,1,1.41,1.41];var w=[];while(w.length<n)w.push(1);return w};
function lk(z){return -0.691+10*Math.log(z)/Math.LN10}
V.meter=function(channels){
 var n=channels.length?channels[0].length:0,hop=V.RATE/10,nh=Math.floor(n/hop),E=new Float64Array(nh),W=V.weights(channels.length),peak=0;
 channels.forEach(function(d,c){var g=W[c],x1=0,x2=0,y1=0,y2=0,u1=0,u2=0,v1=0,v2=0;
  for(var i=0;i<d.length;i++){var x=d[i],a=x<0?-x:x;if(a>peak)peak=a;
   var y=PRE[0]*x+PRE[1]*x1+PRE[2]*x2-PRE[3]*y1-PRE[4]*y2;x2=x1;x1=x;
   var v=RLB[0]*y+RLB[1]*u1+RLB[2]*u2-RLB[3]*v1-RLB[4]*v2;u2=u1;u1=y;y2=y1;y1=y;v2=v1;v1=v;
   var h=(i/hop)|0;if(h<nh)E[h]+=g*v*v}});
 /* 400 ms blocks, 75 % overlap; absolute gate -70 LKFS, then relative gate -10 LU */
 var blocks=[];for(var j=0;j+4<=nh;j++){var z=(E[j]+E[j+1]+E[j+2]+E[j+3])/(4*hop);if(z>0&&lk(z)>-70)blocks.push(z)}
 function mean(a){return a.reduce(function(s,x){return s+x},0)/a.length}
 var I=null;if(blocks.length){var thr=lk(mean(blocks))-10,k=blocks.filter(function(z){return lk(z)>thr});if(k.length)I=lk(mean(k))}
 return {lufs:I,peak:peak>0?20*Math.log(peak)/Math.LN10:null}};
/* RGBA -> luma */
V.luma=function(rgba){var o=new Uint8Array(rgba.length/4);for(var i=0,j=0;j<o.length;i+=4,j++)o[j]=(rgba[i]*54+rgba[i+1]*183+rgba[i+2]*19)>>8;return o};
/* black: at least 98 % of pixels with luma <= 26 */
V.isBlack=function(l){var d=0;for(var i=0;i<l.length;i++)if(l[i]<=26)d++;return d>=l.length*0.98};
/* same picture: mean difference <= 1 and under 0.1 % of pixels moved by more than 12 */
V.same=function(a,b){var s=0,m=0;for(var i=0;i<a.length;i++){var d=Math.abs(a[i]-b[i]);s+=d;if(d>12)m++}return s<=a.length&&m<a.length*0.001};
/* samples: [{t,black,same(as previous)}] -> segments of at least min seconds */
V.segments=function(samples,step,dur,min){var black=[],frozen=[],b=null,f=null;
 function push(list,a,z){if(z-a>=min-1e-6)list.push({a:a,b:z})}
 samples.forEach(function(s,i){
  if(s.black){if(b===null)b=s.t}else if(b!==null){push(black,b,s.t);b=null}
  if(s.same&&!s.black&&i&&!samples[i-1].black){if(f===null)f=samples[i-1].t}else if(f!==null){push(frozen,f,samples[i-1].t);f=null}});
 var last=samples.length?samples[samples.length-1].t:0;
 if(b!==null)push(black,b,Math.min(dur,last+step));
 if(f!==null)push(frozen,f,last);
 return {black:black,frozen:frozen}};
V.MAXFRAMES=2400;
V.step=function(dur,want){return Math.max(want,Math.ceil(dur/V.MAXFRAMES*100)/100)};
V.aspect=function(w,h){if(!w||!h)return '';var r=w/h,known=[[16,9],[9,16],[4,3],[3,4],[1,1],[4,5],[21,9]];
 for(var i=0;i<known.length;i++){var k=known[i][0]/known[i][1];if(Math.abs(r/k-1)<0.01)return known[i][0]+':'+known[i][1]}
 return (Math.round(r*100)/100)+':1'};
V.time=function(s){s=Math.max(0,Math.round(s*10)/10);var m=Math.floor(s/60),r=(s-m*60).toFixed(1);return m+':'+(r<10?'0':'')+r};
/* approximate guide zones as fractions of the frame: layout aids only */
V.guides=function(kind){return kind==='9'?[{x:0.05,y:0.1,w:0.83,h:0.7}]:[{x:0.05,y:0.05,w:0.9,h:0.9},{x:0.1,y:0.1,w:0.8,h:0.8}]};
if(typeof module!=='undefined'&&module.exports){module.exports.VideoCheck=V}
if(typeof document==='undefined')return;

/* ---- page ---- */
var K=AppKit,$=K.$,file=$('#file'),go=$('#go'),cancel=$('#cancel'),dl=$('#dl'),msg=$('#msg'),bar=$('#bar'),out=$('#out'),
 target=$('#target'),stepSel=$('#step'),minSel=$('#minseg'),guide=$('#guide'),at=$('#at'),prev=$('#prev');
var MAX_AUDIO_S=900,MAX_AUDIO_B=5e8,cur=null,res=null,run=0,video=null,url='';
var st=K.state.get();if(st.t&&isFinite(+st.t))target.value=st.t;if(st.s)stepSel.value=st.s;if(st.m)minSel.value=st.m;
if(!stepSel.value)stepSel.value='0.5';if(!minSel.value)minSel.value='1';
function save(){K.state.set({t:target.value,s:stepSel.value,m:minSel.value})}
function say(k,v){msg.textContent=K.t(k,v)}
function el(tag,text){var e=document.createElement(tag);e.textContent=text;return e}
function db(v){return v===null?'–':v.toFixed(1)}

function once(node,ok,ms){return new Promise(function(res_,rej){var t=setTimeout(function(){end();rej(new Error('timeout'))},ms);
 function good(){end();res_()}function bad(){end();rej(new Error('media'))}
 function end(){clearTimeout(t);node.removeEventListener(ok,good);node.removeEventListener('error',bad)}
 node.addEventListener(ok,good);node.addEventListener('error',bad)})}
function seek(v,t){if(Math.abs(v.currentTime-t)<1e-3&&v.readyState>=2)return Promise.resolve();var p=once(v,'seeked',15000);v.currentTime=t;return p}
function open(f){
 if(url)URL.revokeObjectURL(url);url=URL.createObjectURL(f);
 var v=document.createElement('video');v.muted=true;v.playsInline=true;v.preload='auto';
 var p=once(v,'loadeddata',20000);v.src=url;v.load();
 return p.then(function(){
  if(isFinite(v.duration))return v;
  /* recordings without a stored duration: seek far past the end so the browser finds it */
  v.currentTime=1e7;var t0=Date.now();
  return new Promise(function(ok,no){(function wait(){if(isFinite(v.duration)&&!v.seeking)ok();else if(Date.now()-t0>20000)no(new Error('duration'));else setTimeout(wait,100)})()}).then(function(){return seek(v,0)}).then(function(){return v})})}

function audio(f,dur){
 var C=window.OfflineAudioContext||window.webkitOfflineAudioContext;
 if(!C)return Promise.resolve({why:'e_noapi'});
 if(f.size>MAX_AUDIO_B||dur>MAX_AUDIO_S)return Promise.resolve({why:'e_long'});
 return f.arrayBuffer().then(function(buf){var c=new C(1,1,V.RATE);
  return new Promise(function(ok,no){var p=c.decodeAudioData(buf,ok,no);if(p&&p.catch)p.catch(function(){})})})
 .then(function(a){if(a.sampleRate!==V.RATE)return {why:'e_noaudio'};var ch=[];for(var i=0;i<a.numberOfChannels;i++)ch.push(a.getChannelData(i));
  var m=V.meter(ch);m.why=m.lufs===null?'e_quiet':'';m.duration=a.duration;return m},function(){return {why:'e_noaudio'}})}

function frames(v,dur,id){
 var step=V.step(dur,+stepSel.value),n=Math.max(1,Math.ceil(dur/step-1e-6)),c=document.createElement('canvas');c.width=160;c.height=90;
 var x=c.getContext('2d',{willReadFrequently:true}),list=[],last=null,i=0;
 function next(){
  if(id!==run)return Promise.reject(new Error('stale'));
  if(i>=n)return Promise.resolve({samples:list,step:step,stopped:null});
  var t=i*step;
  return seek(v,t).then(function(){if(id!==run)return Promise.reject(new Error('stale'));x.drawImage(v,0,0,160,90);var l=V.luma(x.getImageData(0,0,160,90).data);
   list.push({t:t,black:V.isBlack(l),same:!!last&&V.same(last,l)});last=l;i++;bar.value=i/n;say('analyzing',{p:Math.round(i/n*100)});return next()},
   function(){return {samples:list,step:step,stopped:t}})}
 return next()}

function busy(on){bar.hidden=!on;cancel.disabled=!on;go.disabled=on||!cur;if(on)dl.disabled=true}
function analyze(){
 if(!cur)return;var f=cur,id=++run;res=null;video=null;out.hidden=true;busy(true);bar.value=0;say('loading');
 open(f).then(function(v){return v},function(){return null}).then(function(v){
  if(id!==run)return;
  var hasPic=!!(v&&v.videoWidth),dur=v?v.duration:0,r={name:f.name,w:hasPic?v.videoWidth:0,h:hasPic?v.videoHeight:0,dur:dur,v:null};
  return audio(f,dur).then(function(a){
   if(id!==run)return;r.a=a;if(!r.dur&&a.duration)r.dur=a.duration;
   if(!hasPic){if(a.why==='e_noaudio'||a.why==='e_noapi'||(a.why==='e_long'&&!v)){busy(false);say('e_load');return}return finish(r,id)}
   video=v;return frames(v,dur,id).then(function(fr){r.v=fr;return finish(r,id)})})
 }).catch(function(e){if(id!==run)return;busy(false);say('e_fail')})}
function finish(r,id){if(id!==run)return;res=r;busy(false);dl.disabled=false;out.hidden=false;say('done');
 $('#vid').hidden=!r.v;
 if(r.v){at.max=Math.max(0,r.dur-0.05).toFixed(2);at.value=Math.min(0.5,r.dur/2).toFixed(1);guide.value=r.w<r.h?'9':'16';draw()}
 paint()}

function segs(){return V.segments(res.v.samples,res.v.step,res.dur,+minSel.value)}
function segText(s){return K.t('seg',{a:V.time(s.a),b:V.time(s.b),s:(s.b-s.a).toFixed(1)})}
function versus(){var a=res.a,t=parseFloat(target.value);if(a.lufs==null||!isFinite(t))return '';var d=a.lufs-t;return K.t('vs_target',{d:(d>0?'+':'')+d.toFixed(1),t:t})}
function audioNote(){var w=res.a.why;return w?K.t(w):''}
function videoNote(){if(!res.v)return K.t('e_novideo');return res.v.stopped===null?'':K.t('e_seek',{t:V.time(res.v.stopped)})}
function sampledText(){return K.t('sampled',{n:res.v.samples.length,s:res.v.step})}
function paint(){if(!res)return;
 $('#lufs').textContent=db(res.a.lufs==null?null:res.a.lufs);$('#peak').textContent=db(res.a.peak==null?null:res.a.peak);
 $('#res').textContent=res.w?res.w+'×'+res.h:'–';$('#asp').textContent=V.aspect(res.w,res.h)||'–';$('#dur').textContent=res.dur?V.time(res.dur):'–';
 $('#vst').textContent=versus();var n=[audioNote(),videoNote()].filter(Boolean).join(' ');$('#aud').textContent=n;$('#aud').hidden=!n;
 if(res.v){var s=segs();[['#black',s.black],['#frozen',s.frozen]].forEach(function(p){var u=$(p[0]);u.textContent='';
   if(!p[1].length)u.appendChild(el('li',K.t('none_found')));p[1].forEach(function(g){u.appendChild(el('li',segText(g)))})});
  $('#sampled').textContent=sampledText()}
 K.snap&&res.a.lufs!=null&&K.snap(db(res.a.lufs)+' LUFS')}

function report(){var L=[K.t('rep_title'),K.t('rep_file')+': '+res.name,''];
 function row(k,v){L.push(K.t(k)+': '+v)}
 row('k_lufs',db(res.a.lufs==null?null:res.a.lufs));row('k_peak',db(res.a.peak==null?null:res.a.peak));
 if(versus())L.push(versus());if(audioNote())L.push(audioNote());
 row('k_res',res.w?res.w+'x'+res.h:'–');row('k_aspect',V.aspect(res.w,res.h)||'–');row('k_dur',res.dur?V.time(res.dur):'–');
 if(videoNote())L.push(videoNote());
 if(res.v){var s=segs();[['h_black',s.black],['h_frozen',s.frozen]].forEach(function(p){L.push('',K.t(p[0]));if(!p[1].length)L.push('- '+K.t('none_found'));p[1].forEach(function(g){L.push('- '+segText(g))})});L.push('',sampledText())}
 L.push('',K.t('privacy'));return L.join('\n')+'\n'}

var drawing=false,again=false;
function draw(){if(!video)return;if(drawing){again=true;return}drawing=true;var v=video,t=+at.value;$('#atv').textContent=V.time(t);
 seek(v,t).then(function(){if(v!==video)return;var nine=guide.value==='9',W=nine?360:640,H=nine?640:360;prev.width=W;prev.height=H;prev.style.maxHeight=nine?'480px':'';prev.style.width=nine?'auto':'100%';
  var x=prev.getContext('2d'),s=Math.min(W/v.videoWidth,H/v.videoHeight),w=v.videoWidth*s,h=v.videoHeight*s;
  x.fillStyle='#000';x.fillRect(0,0,W,H);x.drawImage(v,(W-w)/2,(H-h)/2,w,h);
  V.guides(guide.value).forEach(function(g,i){x.setLineDash(i?[3,5]:[10,6]);x.lineWidth=4;x.strokeStyle='#000';x.strokeRect(g.x*W,g.y*H,g.w*W,g.h*H);x.lineWidth=2;x.strokeStyle=i?'#facc15':'#22d3ee';x.strokeRect(g.x*W,g.y*H,g.w*W,g.h*H)})})
 .catch(function(){}).then(function(){drawing=false;if(again){again=false;draw()}})}

file.addEventListener('change',function(){if(file.files&&file.files[0]){cur=file.files[0];file.value='';analyze()}});
go.addEventListener('click',analyze);
cancel.addEventListener('click',function(){run++;busy(false);say('cancelled')});
dl.addEventListener('click',function(){if(res)K.download(res.name.replace(/\.[^.]+$/,'')+'-check.txt',report())});
target.addEventListener('input',function(){save();paint()});
stepSel.addEventListener('change',save);
minSel.addEventListener('change',function(){save();paint()});
guide.addEventListener('change',draw);at.addEventListener('input',draw);

/* ---- one-click example: record a 7 s canvas + tone clip (moving, black, frozen, moving) ---- */
var AC=window.AudioContext||window.webkitAudioContext,canDemo=typeof MediaRecorder==='function'&&!!HTMLCanvasElement.prototype.captureStream&&!!AC;
function demo(){
 run++;busy(false);say('making');
 var c=document.createElement('canvas');c.width=640;c.height=360;var x=c.getContext('2d');
 function frame(s){if(s>=2&&s<3.8){x.fillStyle='#000';x.fillRect(0,0,640,360);return}
  var p=s>=3.8&&s<5.8?1.5:s;x.fillStyle='#1d4ed8';x.fillRect(0,0,640,360);x.fillStyle='#facc15';x.fillRect(20+(p*170)%520,120,100,100);x.fillStyle='#fff';x.fillRect(20,300,40+(p*90)%560,20)}
 frame(0);
 var ac=new AC(),osc=ac.createOscillator(),gain=ac.createGain(),dest=ac.createMediaStreamDestination();
 osc.frequency.value=997;gain.gain.value=0.1;osc.connect(gain);gain.connect(dest);ac.resume&&ac.resume();
 var stream=c.captureStream(30);dest.stream.getAudioTracks().forEach(function(t){stream.addTrack(t)});
 var type=['video/webm;codecs=vp8,opus','video/webm','video/mp4'].filter(function(m){return !MediaRecorder.isTypeSupported||MediaRecorder.isTypeSupported(m)})[0];
 return new Promise(function(ok,no){
  var rec,timer,chunks=[];
  function end(){clearInterval(timer);stream.getTracks().forEach(function(t){t.stop()});try{ac.close()}catch(e){}}
  try{rec=new MediaRecorder(stream,type?{mimeType:type}:{})}catch(e){end();say('e_fail');no(e);return}
  rec.ondataavailable=function(e){if(e.data&&e.data.size)chunks.push(e.data)};
  rec.onerror=function(){end();say('e_fail');no(new Error('recorder'))};
  rec.onstop=function(){end();var mime=(rec.mimeType||type||'video/webm').split(';')[0];
   if(!chunks.length){say('e_fail');no(new Error('empty'));return}
   ok(new File(chunks,'example.'+(/mp4/.test(mime)?'mp4':'webm'),{type:mime}))};
  osc.start();rec.start(250);var t0=performance.now();
  timer=setInterval(function(){var s=(performance.now()-t0)/1000;if(s>=7){clearInterval(timer);rec.stop()}else frame(s)},33)})}
if(canDemo)K.sample('file',demo);else $('#nodemo').hidden=false;
})();
