(function(){var K=AppKit,$=K.$;
var mdl=$('#mdl'),lng=$('#lng'),file=$('#file'),go=$('#go'),rec=$('#rec'),out=$('#out'),bar=$('#bar'),msg=$('#msg'),note=$('#note'),src=$('#src'),audio=null,res=null,mr=null,parts=[];
if([].some.call(lng.options,function(o){return o.value===K.lang}))lng.value=K.lang;
var st=K.state.get();if(st.m&&[].some.call(mdl.options,function(o){return o.value===st.m}))mdl.value=st.m;if(st.l!=null&&st.l!==undefined&&[].some.call(lng.options,function(o){return o.value===st.l}))lng.value=st.l;
function mb(){return +mdl.selectedOptions[0].getAttribute('data-mb')}
function save(){K.state.set({m:mdl.value,l:lng.value})}
function paint(){if(K.ml)K.ml.note(note,mdl.value,mb());save()}paint();mdl.addEventListener('change',paint);lng.addEventListener('change',save);
if(!K.ml||!window.AudioContext&&!window.webkitAudioContext){msg.textContent=K.t('ml_err');go.disabled=true;rec.disabled=true}
function t2(s){s=Math.max(0,s||0);var h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return (h?h+':':'')+(h&&m<10?'0':'')+m+':'+(x<10?'0':'')+x.toFixed(0)}
function decode(buf){var AC=window.AudioContext||window.webkitAudioContext,ac=new AC({sampleRate:16000});
 return ac.decodeAudioData(buf).then(function(ab){var a=ab.getChannelData(0),o=a;if(ab.numberOfChannels>1){var b=ab.getChannelData(1);o=new Float32Array(a.length);for(var i=0;i<a.length;i++)o[i]=(a[i]+b[i])/2}try{ac.close()}catch(e){}return o})}
function take(name,blob){src.textContent=K.t('reading');go.disabled=true;audio=null;
 blob.arrayBuffer().then(decode).then(function(d){audio=d;src.textContent=name+' · '+t2(d.length/16000);go.disabled=false},function(){src.textContent=K.t('bad_file')})}
file.addEventListener('change',function(){var f=file.files[0];if(f)take(f.name,f)});
rec.addEventListener('click',function(){if(mr&&mr.state==='recording'){mr.stop();return}
 if(!navigator.mediaDevices||!window.MediaRecorder){src.textContent=K.t('no_mic');return}
 navigator.mediaDevices.getUserMedia({audio:true}).then(function(s){mr=new MediaRecorder(s);parts=[];mr.ondataavailable=function(e){if(e.data.size)parts.push(e.data)};
  mr.onstop=function(){s.getTracks().forEach(function(t){t.stop()});rec.setAttribute('aria-pressed','false');rec.textContent=K.t('rec');take(K.t('rec_name'),new Blob(parts,{type:mr.mimeType}))};
  mr.start();rec.setAttribute('aria-pressed','true');rec.textContent=K.t('stop');src.textContent=K.t('recording')},function(){src.textContent=K.t('no_mic')})});
go.addEventListener('click',function(){if(!audio)return;go.disabled=true;out.value='';count();var args={task:'transcribe',chunk_length_s:30,stride_length_s:5,return_timestamps:true};if(lng.value)args.language=lng.value;
 K.ml.run({task:'automatic-speech-recognition',model:mdl.value,opts:{dtype:'q8'},input:new Float32Array(audio),args:args,bar:bar,msg:msg,mb:mb()})
  .then(function(o){res=o||{};out.value=String(res.text||'').trim();count();if(K.snap)K.snap(out.value)},function(){}).then(function(){go.disabled=!audio})});
function srt(){var c=(res&&res.chunks)||[];if(!c.length)return out.value;function ts(s){s=Math.max(0,s||0);var ms=Math.round(s*1000),h=Math.floor(ms/3600000),m=Math.floor(ms%3600000/60000),x=Math.floor(ms%60000/1000),r=ms%1000;function p(n,w){n=String(n);while(n.length<w)n='0'+n;return n}return p(h,2)+':'+p(m,2)+':'+p(x,2)+','+p(r,3)}
 return c.map(function(k,i){var a=k.timestamp[0],b=k.timestamp[1]==null?a+2:k.timestamp[1];return (i+1)+'\n'+ts(a)+' --> '+ts(b)+'\n'+String(k.text).trim()+'\n'}).join('\n')}
function count(){var t=out.value.trim();$('#wc').textContent=t?K.t('words_n',{n:K.num(t.split(/\s+/).length)}):''}
out.addEventListener('input',count);
$('#vtt').addEventListener('click',function(){if(out.value)K.download('transcript.vtt','WEBVTT\n\n'+((res&&res.chunks||[]).length?srt().replace(/(\d\d:\d\d:\d\d),(\d{3})/g,'$1.$2'):'00:00:00.000 --> 00:00:10.000\n'+out.value+'\n'),'text/vtt')});
$('#cp').addEventListener('click',function(){K.copy(out.value,this)});
$('#txt').addEventListener('click',function(){if(out.value)K.download('transcript.txt',out.value)});
$('#srt').addEventListener('click',function(){if(out.value)K.download('transcript.srt',srt())});
})();
