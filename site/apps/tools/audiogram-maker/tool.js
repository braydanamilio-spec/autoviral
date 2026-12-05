/* Audiogram Maker: a local audio file becomes a video with moving bars or waveform, title and captions.
   The pure part (module.exports.Audiogram in Node) is unit-tested in site/apps/tests/test_audiogram-maker.cjs */
(function(root){
var G=root.Audiogram={};
G.sec=function(s){var m=/^(?:(\d+):)?(\d{1,2}):(\d{1,2})(?:[.,](\d{1,3}))?$/.exec(String(s).trim());
 return m?(+(m[1]||0))*3600+(+m[2])*60+(+m[3])+(m[4]?+('0.'+m[4]):0):NaN};
/* SRT and WebVTT: any block with a "-->" line is a cue */
G.parse=function(text){var out=[];String(text).replace(/^﻿/,'').replace(/\r\n?/g,'\n').split(/\n[ \t]*\n/).forEach(function(b){
  var L=b.split('\n'),i=0;if(/^(NOTE|STYLE|REGION)\b/.test(L[0]))return;while(i<L.length&&L[i].indexOf('-->')<0)i++;if(i>=L.length)return;
  var p=L[i].split('-->'),s=G.sec(p[0]),e=G.sec(String(p[1]).trim().split(/\s+/)[0]);
  var t=L.slice(i+1).join(' ').replace(/<[^>]*>/g,'').replace(/\{\\[^}]*\}/g,'').replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&').replace(/\s+/g,' ').trim();
  if(t&&e>s)out.push({s:s,e:e,t:t})});
 return out.sort(function(a,b){return a.s-b.s})};
G.srt=function(cues){function ts(t){var ms=Math.round(t*1000),p=function(n,l){return String(n).padStart(l||2,'0')};return p(Math.floor(ms/3600000))+':'+p(Math.floor(ms/60000)%60)+':'+p(Math.floor(ms/1000)%60)+','+p(ms%1000,3)}
 return cues.map(function(c,i){return (i+1)+'\n'+ts(c.s)+' --> '+ts(c.e)+'\n'+c.t+'\n'}).join('\n')};
/* words with a "space before" flag; scripts written without spaces are cut with Intl.Segmenter (or per character) */
var NOSP=/[฀-໿က-႟ក-៿぀-ヿ㐀-鿿豈-﫿]/;
G.tokens=function(text){var out=[];String(text).split(/\s+/).filter(Boolean).forEach(function(w){
  var parts=[w];if(NOSP.test(w)){if(typeof Intl!=='undefined'&&Intl.Segmenter){parts=[];Array.from(new Intl.Segmenter(undefined,{granularity:'word'}).segment(w)).forEach(function(g){if(!g.isWordLike&&parts.length)parts[parts.length-1]+=g.segment;else parts.push(g.segment)})}else parts=Array.from(w)}
  parts.forEach(function(p,i){out.push({t:p,sp:i===0&&out.length>0})})});return out};
/* ESTIMATED word timing: the cue duration is shared in proportion to word length. Not measured from audio. */
G.timing=function(cue){var tk=G.tokens(cue.t),sum=tk.reduce(function(a,w){return a+Array.from(w.t).length+1},0),t=cue.s,d=cue.e-cue.s;
 return tk.map(function(w,i){var s=t;t=i===tk.length-1?cue.e:t+d*(Array.from(w.t).length+1)/sum;return {t:w.t,sp:w.sp,s:s,e:t}})};
/* positive offset = captions later */
G.cueAt=function(cues,time,offset){var t=time-(offset||0);for(var i=0;i<cues.length;i++)if(t>=cues[i].s&&t<cues[i].e)return {cue:cues[i],t:t};return null};
G.wrap=function(words,measure,max){var lines=[],line=[],s='';words.forEach(function(w,i){var n=line.length?s+(w.sp?' ':'')+w.t:w.t;
  if(line.length&&measure(n)>max){lines.push(line);line=[];n=w.t}line.push(i);s=n});if(line.length)lines.push(line);return lines};
G.size=function(aspect,res){var s=res===1080?1080:720,l=s===1080?1920:1280;return aspect==='1:1'?{w:s,h:s}:aspect==='16:9'?{w:l,h:s}:{w:s,h:l}};
G.mono=function(chs){if(chs.length===1)return chs[0];var n=chs[0].length,o=new Float32Array(n);for(var c=0;c<chs.length;c++)for(var i=0;i<n;i++)o[i]+=chs[c][i]/chs.length;return o};
/* largest absolute sample in each of n equal slices, scaled so the loudest slice is 1 */
G.peaks=function(d,n){var o=[],max=0,i,j;for(i=0;i<n;i++){var a=Math.floor(i*d.length/n),b=Math.max(a+1,Math.floor((i+1)*d.length/n)),p=0;for(j=a;j<b&&j<d.length;j++){var v=Math.abs(d[j]);if(v>p)p=v}o.push(p);if(p>max)max=p}
 return max?o.map(function(v){return v/max}):o};
/* radix-2 FFT in place */
G.fft=function(re,im){var n=re.length,i,j=0,k,t;for(i=1;i<n;i++){for(k=n>>1;j&k;k>>=1)j^=k;j^=k;if(i<j){t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
 for(var len=2;len<=n;len<<=1){var an=-2*Math.PI/len,wr=Math.cos(an),wi=Math.sin(an);for(i=0;i<n;i+=len){var cr=1,ci=0;for(k=0;k<len/2;k++){var a=i+k,b=a+len/2,xr=re[b]*cr-im[b]*ci,xi=re[b]*ci+im[b]*cr;re[b]=re[a]-xr;im[b]=im[a]-xi;re[a]+=xr;im[a]+=xi;t=cr*wr-ci*wi;ci=cr*wi+ci*wr;cr=t}}}};
/* n bar heights 0..1 (log-spaced 60 Hz - 8 kHz, -60..0 dB) from 1024 samples around time t */
G.bands=function(d,rate,t,n){var N=1024,re=new Float64Array(N),im=new Float64Array(N),at=Math.round(t*rate)-N/2,i,k;
 for(i=0;i<N;i++){var s=at+i;re[i]=(s>=0&&s<d.length?d[s]:0)*(.5-.5*Math.cos(2*Math.PI*i/(N-1)))}
 G.fft(re,im);var lo=60,hi=Math.min(8000,rate/2),o=[];
 for(i=0;i<n;i++){var a=Math.min(N/2-1,Math.max(1,Math.floor(lo*Math.pow(hi/lo,i/n)*N/rate))),b=Math.min(N/2,Math.max(a+1,Math.floor(lo*Math.pow(hi/lo,(i+1)/n)*N/rate))),m=0;
  for(k=a;k<b;k++)m=Math.max(m,Math.hypot(re[k],im[k])/(N/4));o.push(Math.min(1,Math.max(0,(20*Math.log10(m+1e-9)+60)/60)))}
 return o};
/* 16-bit mono PCM WAV */
G.wav=function(d,rate){var b=new ArrayBuffer(44+d.length*2),v=new DataView(b),str=function(o,s){for(var i=0;i<s.length;i++)v.setUint8(o+i,s.charCodeAt(i))};
 str(0,'RIFF');v.setUint32(4,36+d.length*2,true);str(8,'WAVEfmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,rate,true);v.setUint32(28,rate*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);str(36,'data');v.setUint32(40,d.length*2,true);
 for(var i=0;i<d.length;i++)v.setInt16(44+i*2,Math.round(Math.max(-1,Math.min(1,d[i]))*32767),true);return new Uint8Array(b)};
/* synthetic example sound: soft notes with a little overtone, no recording of anyone */
G.demo=function(rate,sec){var d=new Float32Array(Math.round(rate*sec)),notes=[262,330,392,523,440,349,392,262],step=.375;
 for(var i=0;i<d.length;i++){var t=i/rate,k=Math.floor(t/step),f=notes[k%notes.length],u=(t-k*step)/step,env=Math.min(1,u*12)*Math.pow(1-u,1.4);
  d[i]=.45*env*(Math.sin(2*Math.PI*f*t)+.4*Math.sin(2*Math.PI*f*3*t)+.2*Math.sin(2*Math.PI*f*7*t))/1.6}
 return d};
G.fmt=function(t){t=Math.max(0,t||0);var d=Math.round(t*10),m=Math.floor(d/600),s=(d%600)/10;return m+':'+(s<10?'0':'')+s.toFixed(1)};
G.name=function(base,aspect){return (String(base).replace(/\.[^.]+$/,'').toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu,'-').replace(/^-|-$/g,'').slice(0,40)||'audio')+'-audiogram-'+aspect.replace(':','x')};
/* black or white, whichever reads better on a #rrggbb colour */
G.ink=function(hex){var n=parseInt(String(hex).slice(1),16);return (.299*(n>>16&255)+.587*(n>>8&255)+.114*(n&255))>150?'#000000':'#ffffff'};
})(typeof module!=='undefined'&&module.exports?module.exports:window);

if(typeof document!=='undefined'&&typeof window!=='undefined'&&window.AppKit)(function(){
var K=AppKit,G=window.Audiogram,W=window,T=K.t,el={};
['file','msg','work','cv','play','seek','now','ed','aspect','style','bg','fg','img','imgDel','dim','title','sub','subMsg','subDel','off','size','kar','bar','res','eta','exp','rbox','prog','cancel','rmsg','out','unsup','fmtL'].forEach(function(i){el[i]=document.getElementById(i)});
var cv=el.cv,x=cv.getContext&&cv.getContext('2d'),Ctx=W.AudioContext||W.webkitAudioContext,AC=null,buf=null,data=null,peaks=[],dur=0,fname='',cues=[],subName='',img=null,pos=0,play=null,raf=0,job=null,demo=false,gen=0,outUrl=null,pgen=0;
function mime(){if(!W.MediaRecorder||!cv.captureStream)return null;var c=['video/mp4;codecs=avc1.42E01E,mp4a.40.2','video/mp4','video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm'];
 for(var i=0;i<c.length;i++)if(MediaRecorder.isTypeSupported&&MediaRecorder.isTypeSupported(c[i]))return c[i];return ''}
var MIME=mime(),CAN=!!Ctx&&MIME!==null&&!!(Ctx.prototype&&Ctx.prototype.createMediaStreamDestination);
if(!Ctx){el.unsup.textContent=T('no_webaudio');el.unsup.hidden=false}else if(!CAN)el.unsup.hidden=false;else if(MIME)el.fmtL.textContent=T('fmt_here',{f:MIME.indexOf('mp4')>0?'MP4':'WebM'});

/* ---- settings (no file contents or text are stored) ---- */
var LS='apps:audiogram-maker',KEYS=['aspect','style','bg','fg','size','res','dim'];
try{var st=JSON.parse(localStorage.getItem(LS)||'{}');KEYS.forEach(function(k){if(typeof st[k]==='string'){var old=el[k].value;el[k].value=st[k];if(el[k].tagName==='SELECT'&&el[k].selectedIndex<0)el[k].value=old}});
 if(typeof st.kar==='boolean')el.kar.checked=st.kar;if(typeof st.bar==='boolean')el.bar.checked=st.bar}catch(e){}
function save(){var o={kar:el.kar.checked,bar:el.bar.checked};KEYS.forEach(function(k){o[k]=el[k].value});try{localStorage.setItem(LS,JSON.stringify(o))}catch(e){}}
function say(k,v){el.msg.textContent=k?T(k,v):''}

/* ---- drawing ---- */
var RTL=/[֐-ࣿיִ-ﻼ]/;
function setSize(){var s=G.size(el.aspect.value,+el.res.value);cv.width=s.w;cv.height=s.h;cv.parentNode.style.aspectRatio=s.w+'/'+s.h;cv.parentNode.style.maxWidth=(s.w>s.h?560:s.w===s.h?400:300)+'px';draw()}
function font(px,w){x.font=w+' '+px+'px system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif'}
function block(text,y,px,weight,maxLines,words,act){var Wd=cv.width,rtl=RTL.test(text),ink=img?'#ffffff':G.ink(el.bg.value),lh=px*1.3;
 x.save();x.direction=rtl?'rtl':'ltr';font(px,weight);x.textBaseline='middle';x.lineJoin='round';x.lineWidth=px*.16;x.strokeStyle=ink==='#ffffff'?'rgba(0,0,0,.8)':'rgba(255,255,255,.8)';
 var tk=words||G.tokens(text),lines=G.wrap(tk,function(s){return x.measureText(s).width},Wd*.86),li=0;
 if(words)lines.forEach(function(l,i){if(l.indexOf(act)>-1)li=i});var from=Math.floor(li/maxLines)*maxLines,show=lines.slice(from,from+maxLines);y-=(show.length-1)*lh/2;
 show.forEach(function(l){var line=l.map(function(i,n){return (n&&tk[i].sp?' ':'')+tk[i].t}).join('');
  if(act==null||act<0){x.textAlign='center';x.strokeText(line,Wd/2,y);x.fillStyle=ink;x.fillText(line,Wd/2,y)}
  else{var total=x.measureText(line).width,p=rtl?(Wd+total)/2:(Wd-total)/2;x.textAlign=rtl?'right':'left';
   l.forEach(function(i,n){var w=tk[i],gap=n&&w.sp?x.measureText(' ').width:0,wd=x.measureText(w.t).width;p+=rtl?-gap:gap;x.strokeText(w.t,p,y);
    if(i===act){x.save();x.fillStyle=el.fg.value;var pad=px*.12;x.fillRect((rtl?p-wd:p)-pad,y-px*.62,wd+2*pad,px*1.24);x.fillStyle=G.ink(el.fg.value);x.fillText(w.t,p,y);x.restore()}else{x.fillStyle=ink;x.fillText(w.t,p,y)}
    p+=rtl?-wd:wd})}
  y+=lh});x.restore()}
function visual(t){var Wd=cv.width,H=cv.height,L=Wd*.08,w=Wd-2*L,mid=H*.46,amp=Math.min(H*.13,Wd*.24),i,s=el.style.value;x.fillStyle=x.strokeStyle=el.fg.value;
 if(!data)return;
 if(s==='bars'){var n=40,a=G.bands(data,buf.sampleRate,t,n),b=G.bands(data,buf.sampleRate,Math.max(0,t-.05),n),bw=w/n;for(i=0;i<n;i++){var h=Math.max(bw*.5,(a[i]*.7+b[i]*.3)*amp*2);x.fillRect(L+i*bw+bw*.18,mid-h/2,bw*.64,h)}}
 else if(s==='wave'){var span=Math.round(buf.sampleRate*.03),at=Math.round(t*buf.sampleRate)-span/2;x.lineWidth=Math.max(2,Wd/240);x.lineJoin='round';x.beginPath();
  for(i=0;i<=240;i++){var v=data[Math.round(at+span*i/240)]||0,px=L+w*i/240,py=mid-Math.max(-1,Math.min(1,v*1.5))*amp;if(i)x.lineTo(px,py);else x.moveTo(px,py)}x.stroke()}
 else{var step=w/peaks.length;for(i=0;i<peaks.length;i++){var hh=Math.max(2,peaks[i]*amp*2);x.globalAlpha=(i+.5)/peaks.length<=t/dur?1:.35;x.fillRect(L+i*step,mid-hh/2,step*.65,hh)}x.globalAlpha=1}}
function draw(t){if(!x)return;if(t==null)t=pos;var Wd=cv.width,H=cv.height,m=Math.min(Wd,H);x.fillStyle=el.bg.value;x.fillRect(0,0,Wd,H);
 if(img){var k=Math.max(Wd/img.width,H/img.height),iw=img.width*k,ih=img.height*k;x.drawImage(img,(Wd-iw)/2,(H-ih)/2,iw,ih);x.fillStyle='rgba(0,0,0,'+(+el.dim.value/100)+')';x.fillRect(0,0,Wd,H)}
 var title=el.title.value.trim();if(title)block(title,H*.16,Math.round(m*.065),'800',3);
 visual(t);
 var hit=G.cueAt(cues,t,+el.off.value||0);
 if(hit){var words=null,act=null;if(el.kar.checked){words=G.timing(hit.cue);act=0;words.forEach(function(w,i){if(hit.t>=w.s)act=i})}block(hit.cue.t,H*.74,Math.round(m*+el.size.value/100),'700',3,words,act)}
 if(el.bar.checked&&dur){var L=Wd*.08,w=Wd-2*L,y=H*.91,th=Math.max(4,m*.012);x.fillStyle=el.fg.value;x.globalAlpha=.3;x.fillRect(L,y,w,th);x.globalAlpha=1;x.fillRect(L,y,w*Math.min(1,t/dur),th)}}
function clock(t){el.seek.value=t;el.now.textContent=G.fmt(t)}

/* ---- audio ---- */
function ac(){if(!AC)AC=new Ctx();return AC}
/* resolves only when the audio clock can really run (some browsers keep it suspended) */
function running(){var c=ac();return new Promise(function(res,rej){var to=setTimeout(function(){rej(new Error('e_play'))},4000);
  Promise.resolve(c.resume()).then(function(){clearTimeout(to);if(c.state==='running')res(c);else rej(new Error('e_play'))},function(){clearTimeout(to);rej(new Error('e_play'))})})}
function source(c,at,from){var s=c.createBufferSource();s.buffer=buf;s.connect(c.destination);s.start(at,from);return s}
function stopPlay(){pgen++;cancelAnimationFrame(raf);if(play){try{play.src.stop()}catch(e){}play=null}el.play.textContent=T('b_play');el.play.setAttribute('aria-pressed','false')}
function loop(){if(!play)return;pos=Math.min(dur,Math.max(play.from,play.from+AC.currentTime-play.at));draw();clock(pos);if(pos>=dur){stopPlay();return}raf=requestAnimationFrame(loop)}
el.play.addEventListener('click',function(){if(play){stopPlay();return}if(!buf||job)return;var my=++pgen;
 running().then(function(c){if(my!==pgen||job)return;if(pos>=dur-.05)pos=0;var at=c.currentTime+.05;play={src:source(c,at,pos),at:at,from:pos};el.play.textContent=T('b_pause');el.play.setAttribute('aria-pressed','true');loop()},function(){say('e_play')})});
el.seek.addEventListener('input',function(){if(job)return;stopPlay();pos=+el.seek.value;el.now.textContent=G.fmt(pos);draw()});

/* ---- controls ---- */
['aspect','style','bg','fg','dim','title','off','size','kar','bar','res'].forEach(function(k){el[k].addEventListener('input',change);el[k].addEventListener('change',change)});
function change(e){var id=e.target.id;if(id==='aspect'||id==='res')setSize();else draw();if(id!=='title'&&id!=='off')save()}
var igen=0;
function noImg(){igen++;img=null;el.imgDel.hidden=true;draw()}
el.img.addEventListener('change',function(){var f=el.img.files[0];if(!f)return;el.img.value='';var my=++igen;
 if(f.size>2e7){say('e_img');return}
 var r=new FileReader();r.onload=function(){var i=new Image();i.onload=function(){if(my!==igen)return;img=i;el.imgDel.hidden=false;draw()};i.onerror=function(){say('e_img')};i.src=r.result};r.onerror=function(){say('e_img')};r.readAsDataURL(f)});
el.imgDel.addEventListener('click',noImg);
function subs(){el.subDel.hidden=!cues.length;el.subMsg.textContent=cues.length?T('sub_ok',{f:subName,n:cues.length}):T('sub_none');draw()}
el.sub.addEventListener('change',function(){var f=el.sub.files[0];if(!f)return;el.sub.value='';
 if(f.size>2e6){el.subMsg.textContent=T('e_sub');return}
 var r=new FileReader();r.onload=function(){var q=G.parse(r.result);if(!q.length){el.subMsg.textContent=T('e_sub');return}cues=q;subName=f.name;subs()};r.onerror=function(){el.subMsg.textContent=T('e_sub')};r.readAsText(f)});
el.subDel.addEventListener('click',function(){cues=[];subName='';subs()});

/* ---- load audio ---- */
function clearOut(){if(outUrl)URL.revokeObjectURL(outUrl);outUrl=null;el.out.textContent='';el.rmsg.textContent=''}
el.file.addEventListener('change',function(){var f=el.file.files[0];if(!f||job)return;var my=++gen,isDemo=demo;demo=false;el.file.value='';
 if(!Ctx){say('no_webaudio');return}
 stopPlay();clearOut();el.work.hidden=true;buf=data=null;cues=[];subName='';
 if(f.size>1e8){say('e_big');return}
 say('loading');
 function bad(){if(my===gen)say('e_load')}
 var r=new FileReader();r.onerror=bad;r.onload=function(){if(my!==gen)return;var done=false;
  function ok(b){if(done||my!==gen)return;done=true;if(!b||b.duration<.5){say('e_short');return}if(b.duration>1200){say('e_long');return}
   buf=b;dur=b.duration;fname=f.name;var chs=[];for(var i=0;i<b.numberOfChannels;i++)chs.push(b.getChannelData(i));data=G.mono(chs);peaks=G.peaks(data,96);pos=0;el.seek.max=dur;el.work.hidden=false;
   el.eta.textContent=T('eta',{a:K.num(dur,1)});
   if(isDemo){el.title.value=T('demo_title');el.off.value=0;el.kar.checked=true;pos=.8}
   else el.title.value='';
   subs();setSize();clock(pos);say(isDemo?'demo_ready':'ready',{a:G.fmt(dur)});
   if(isDemo){var q=[{s:0,e:2,t:T('demo_c1')},{s:2,e:4,t:T('demo_c2')}];K.setFiles(el.sub,new File([G.srt(q)],'example.srt',{type:'text/plain'}))}}
  function no(){if(!done){done=true;bad()}}
  try{var p=ac().decodeAudioData(r.result,ok,no);if(p&&p.then)p.then(ok,no)}catch(e){no()}};
 r.readAsArrayBuffer(f)});
K.sample('file',function(){if(!Ctx){say('no_webaudio');return Promise.reject(new Error('no_webaudio'))}demo=true;return new File([G.wav(G.demo(22050,4),22050)],'example.wav',{type:'audio/wav'})});

/* ---- export: the canvas and the decoded audio are recorded together, in real time ---- */
function lock(on){el.ed.disabled=on;el.file.disabled=on;el.play.disabled=on;el.seek.disabled=on;el.rbox.hidden=!on;var ex=document.querySelector('[data-sample="file"]');if(ex)ex.disabled=on}
function record(c){return new Promise(function(res,rej){
  var d=c.createMediaStreamDestination(),stream=cv.captureStream(30),mr,chunks=[],src=null,t0=0,frame=0,iv=0,why='',over=false,last=-1,stuck=Date.now();
  d.stream.getAudioTracks().forEach(function(t){stream.addTrack(t)});
  function clean(){over=true;cancelAnimationFrame(frame);clearInterval(iv);if(src){try{src.stop()}catch(e){}src.disconnect()}stream.getTracks().forEach(function(t){t.stop()});job.end=null}
  try{mr=new MediaRecorder(stream,MIME?{mimeType:MIME,videoBitsPerSecond:el.res.value==='1080'?6e6:3e6}:{})}catch(e){clean();rej(new Error('e_rec'));return}
  function end(k){if(over)return;why=k||'';over=true;if(mr.state!=='inactive')mr.stop();else{clean();rej(new Error(why||'e_rec'))}}
  job.end=end;
  mr.ondataavailable=function(e){if(e.data&&e.data.size)chunks.push(e.data)};
  mr.onerror=function(){end('e_rec')};
  mr.onstop=function(){clean();if(why){rej(new Error(why));return}if(!chunks.length){rej(new Error('e_rec'));return}
   var type=(mr.mimeType||MIME||'video/webm').split(';')[0];res({blob:new Blob(chunks,{type:type}),ext:type.indexOf('mp4')>0?'mp4':'webm'})};
  function now(){return Math.max(0,c.currentTime-t0)}
  function tick(){if(over)return;var t=now();draw(Math.min(t,dur));clock(Math.min(t,dur));el.prog.value=Math.min(1,t/dur);if(t>=dur+.15){end();return}frame=requestAnimationFrame(tick)}
  try{draw(0);mr.start(500);t0=c.currentTime+.1;src=c.createBufferSource();src.buffer=buf;src.connect(d);src.start(t0)}catch(e){end('e_rec');return}
  tick();iv=setInterval(function(){if(c.currentTime!==last){last=c.currentTime;stuck=Date.now()}else if(Date.now()-stuck>6000)end('e_stall')},500)})}
el.exp.addEventListener('click',function(){if(job||!buf)return;if(!CAN){el.rmsg.textContent=T('unsupported');return}if(document.hidden){el.rmsg.textContent=T('e_hidden');return}
 stopPlay();clearOut();var back=pos,my=job={stop:'',end:null},aspect=el.aspect.value;lock(true);el.prog.value=0;el.rmsg.textContent=T('recording');
 running().then(function(c){if(my.stop)throw new Error(my.stop);return record(c)}).then(function(o){
   outUrl=URL.createObjectURL(o.blob);var name=G.name(fname,aspect)+'.'+o.ext,pv=document.createElement('video'),a=document.createElement('a'),s=document.createElement('p');
   pv.controls=true;pv.playsInline=true;pv.preload='metadata';pv.src=outUrl;pv.setAttribute('aria-label',T('result_l'));a.className='btn primary';a.href=outUrl;a.download=name;a.textContent=T('download')+' · '+name;s.className='small';s.textContent=K.num(o.blob.size/1048576,2)+' MB · '+o.ext.toUpperCase();
   el.out.appendChild(pv);el.out.appendChild(a);el.out.appendChild(s);el.rmsg.textContent=T('done')
 }).catch(function(e){el.rmsg.textContent=T(/^(e_hidden|e_stall|e_play|e_rec|cancelled)$/.test(e.message)?e.message:'e_rec')}).then(function(){job=null;lock(false);pos=back;clock(pos);draw()})});
function abort(k){if(!job)return;job.stop=k;if(job.end)job.end(k)}
el.cancel.addEventListener('click',function(){abort('cancelled')});
document.addEventListener('visibilitychange',function(){if(!document.hidden)return;if(job)abort('e_hidden');else stopPlay()});
if(!CAN)el.exp.disabled=true;
if(!Ctx){var chip=document.querySelector('[data-sample="file"]');if(chip)chip.disabled=true}
})();
