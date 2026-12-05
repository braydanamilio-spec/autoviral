/* Subtitle Studio: our own small SRT / WebVTT / ASS parser + writer (no library), shift / stretch, line split,
   karaoke ASS, and auto subtitles from audio or video with Whisper word timestamps (K.ml worker). Pure part first:
   it also runs in Node for the unit tests (module.exports.Subs). */
(function(G){
var S={};
function pad(n,w){n=String(n);while(n.length<w)n='0'+n;return n}
/* seconds <-> text */
S.ts=function(s,kind){s=Math.max(0,s||0);var cs=kind==='ass',ms=Math.round(s*1000);if(cs)ms=Math.round(s*100)*10;
 var h=Math.floor(ms/3600000),m=Math.floor(ms%3600000/60000),x=Math.floor(ms%60000/1000),r=ms%1000;
 if(cs)return h+':'+pad(m,2)+':'+pad(x,2)+'.'+pad(Math.round(r/10),2);
 return pad(h,2)+':'+pad(m,2)+':'+pad(x,2)+(kind==='vtt'?'.':',')+pad(r,3)};
S.sec=function(t){var m=String(t).trim().match(/^(?:(\d+):)?(\d{1,2}):(\d{1,2})(?:[.,](\d{1,3}))?$/);if(!m)return NaN;
 var f=m[4]||'0';return (+(m[1]||0))*3600+(+m[2])*60+(+m[3])+(+f)/Math.pow(10,f.length)};
S.detect=function(txt){txt=String(txt).replace(/^﻿/,'');if(/^\s*WEBVTT/.test(txt))return 'vtt';if(/^\s*\[Script Info\]|^Dialogue:/m.test(txt))return 'ass';return 'srt'};
var ARROW=/^\s*((?:\d+:)?\d{1,2}:\d{1,2}(?:[.,]\d{1,3})?)\s*-->\s*((?:\d+:)?\d{1,2}:\d{1,2}(?:[.,]\d{1,3})?)/;
function blocks(txt){return String(txt).replace(/^﻿/,'').replace(/\r\n?/g,'\n').split(/\n[ \t]*\n+/)}
/* SRT and WebVTT share one reader: a block with a "-->" line is a cue; NOTE / STYLE / REGION / header blocks are skipped */
function readCues(txt,vtt){var out=[];blocks(txt).forEach(function(b){var L=b.split('\n'),i=0;while(i<L.length&&!ARROW.test(L[i]))i++;if(i>=L.length)return;
  if(vtt&&/^(NOTE|STYLE|REGION)\b/.test(L[0]))return;var m=L[i].match(ARROW),s=S.sec(m[1]),e=S.sec(m[2]);if(isNaN(s)||isNaN(e))return;
  var t=L.slice(i+1).join('\n').replace(/<\d{1,2}:\d{2}[:.\d]*>/g,'').replace(/<\/?(?:c|v|lang|ruby|rt)(?:[.\s][^>]*)?>/g,'').trim();out.push({s:s,e:e,t:t})});return out}
S.parseSRT=function(txt){return readCues(txt,false)};
S.parseVTT=function(txt){return readCues(txt,true)};
S.parseASS=function(txt){var fmt=null,out=[],inEv=false;String(txt).replace(/^﻿/,'').replace(/\r\n?/g,'\n').split('\n').forEach(function(l){
  if(/^\[/.test(l)){inEv=/^\[Events\]/i.test(l);return}if(!inEv)return;
  var m=l.match(/^Format:\s*(.*)$/i);if(m){fmt=m[1].split(',').map(function(x){return x.trim().toLowerCase()});return}
  m=l.match(/^Dialogue:\s*(.*)$/i);if(!m)return;var f=fmt||['layer','start','end','style','name','marginl','marginr','marginv','effect','text'],p=m[1].split(','),
  ti=f.indexOf('text'),v={};f.forEach(function(k,i){v[k]=i===ti?p.slice(i).join(','):(p[i]||'').trim()});
  var s=S.sec(v.start),e=S.sec(v.end),raw=v.text||'',words=null;if(isNaN(s)||isNaN(e))return;
  if(/\\[kK][fo]?\d/.test(raw)){words=[];var t0=s;raw.replace(/\{[^}]*\\[kK][fo]?(\d+)[^}]*\}([^{]*)/g,function(_,d,w){var d2=+d/100;if(w.replace(/\\[Nnh]/g,'').trim())words.push({s:t0,e:t0+d2,t:w.replace(/\\[Nn]/g,' ').replace(/\\h/g,' ').trim()});t0+=d2})}
  var t=raw.replace(/\{[^}]*\}/g,'').replace(/\\N/g,'\n').replace(/\\n/g,'\n').replace(/\\h/g,' ').trim();
  var c={s:s,e:e,t:t};if(words&&words.length)c.w=words;out.push(c)});
 return out.sort(function(a,b){return a.s-b.s})};
S.parse=function(txt,kind){txt=String(txt||'');if(txt.normalize)txt=txt.normalize('NFC');/* macOS/NFD text: count letters, not combining marks, when splitting */kind=kind||S.detect(txt);return kind==='vtt'?S.parseVTT(txt):kind==='ass'?S.parseASS(txt):S.parseSRT(txt)};
S.toSRT=function(c){return c.map(function(x,i){return (i+1)+'\n'+S.ts(x.s)+' --> '+S.ts(x.e)+'\n'+x.t}).join('\n\n')+'\n'};
S.toVTT=function(c){return 'WEBVTT\n\n'+c.map(function(x){return S.ts(x.s,'vtt')+' --> '+S.ts(x.e,'vtt')+'\n'+x.t.replace(/-->/g,'->')}).join('\n\n')+'\n'};
function assEsc(t){return String(t).replace(/[{}]/g,'').replace(/\n/g,'\\N')}
function hexAss(h,a){h=String(h||'#ffffff').replace('#','');if(h.length===3)h=h.replace(/./g,'$&$&');return '&H'+(a||'00')+h.slice(4,6)+h.slice(2,4)+h.slice(0,2)}
/* o: {karaoke, font, size, color, hi (karaoke colour), outline, w, h} */
S.toASS=function(c,o){o=o||{};var W=o.w||1920,H=o.h||1080,size=o.size||Math.round(H/16);
 var head='[Script Info]\nScriptType: v4.00+\nPlayResX: '+W+'\nPlayResY: '+H+'\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\n'+
 'Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n'+
 'Style: Default,'+(o.font||'Arial')+','+size+','+(o.karaoke?hexAss(o.hi||'#ffd400'):hexAss(o.color))+','+hexAss(o.color)+',&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,'+(o.outline==null?3:o.outline)+',1,2,60,60,'+Math.round(H/18)+',1\n\n'+
 '[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n';
 return head+c.map(function(x){var t;
  if(o.karaoke){var ws=x.w&&x.w.length?x.w:S.guessWords(x);var lines=x.t.split('\n'),brk={},n=0;lines.forEach(function(l,i){n+=l.split(/\s+/).filter(Boolean).length;if(i<lines.length-1)brk[n-1]=1});
   var prev=x.s;t=ws.map(function(w,i){var gap=Math.max(0,Math.round((w.s-prev)*100)),d=Math.max(1,Math.round((w.e-Math.max(w.s,prev))*100));prev=Math.max(prev,w.e);
    return (gap?'{\\k'+gap+'}':'')+'{\\kf'+d+'}'+assEsc(w.t)+(brk[i]?'\\N':i<ws.length-1?' ':'')}).join('')}
  else t=assEsc(x.t);
  return 'Dialogue: 0,'+S.ts(x.s,'ass')+','+S.ts(x.e,'ass')+',Default,,0,0,0,,'+t}).join('\n')+'\n'};
S.write=function(c,kind,o){return kind==='vtt'?S.toVTT(c):kind==='ass'?S.toASS(c,o):S.toSRT(c)};
/* no word timings: spread the cue time over its words by character count */
S.guessWords=function(x){var ws=x.t.split(/\s+/).filter(Boolean),tot=ws.reduce(function(a,w){return a+w.length+1},0)||1,t=x.s,d=x.e-x.s;
 return ws.map(function(w){var a=t;t+=d*(w.length+1)/tot;return {s:a,e:t,t:w}})};
/* shift by `by` seconds, then stretch around 0 by `k` (e.g. 25/23.976); never below 0 */
S.shift=function(c,by,k){k=k||1;by=by||0;function f(t){return Math.max(0,t*k+by)}return c.map(function(x){var y={s:f(x.s),e:f(x.e),t:x.t};if(x.w)y.w=x.w.map(function(w){return {s:f(w.s),e:f(w.e),t:w.t}});return y})};
/* wrap words into lines of <= max chars, balanced; returns array of lines */
S.wrap=function(text,max){var ws=String(text).replace(/\s+/g,' ').trim().split(' ').filter(Boolean),L=[],cur='';
 ws.forEach(function(w){if(!cur)cur=w;else if((cur+' '+w).length<=max)cur+=' '+w;else{L.push(cur);cur=w}});if(cur)L.push(cur);
 if(L.length===2){var all=L.join(' '),best=null;var parts=all.split(' ');for(var i=1;i<parts.length;i++){var a=parts.slice(0,i).join(' '),b=parts.slice(i).join(' ');
   if(a.length<=max&&b.length<=max){var sc=Math.abs(a.length-b.length);if(!best||sc<best[0])best=[sc,a,b]}}if(best)L=[best[1],best[2]]}
 return L};
/* every cue: <= lines x max chars; longer cues become several cues, time split by characters (or by word timings) */
S.split=function(c,max,lines){max=max||42;lines=lines||2;var out=[];c.forEach(function(x){var L=S.wrap(x.t,max);
 if(L.length<=lines){var y={s:x.s,e:x.e,t:L.join('\n')};if(x.w)y.w=x.w;out.push(y);return}
 var ws=x.w&&x.w.length?x.w:S.guessWords(x),i=0;
 while(i<ws.length){var take=[],n=0,cur=[];for(var j=i;j<ws.length;j++){take.push(ws[j]);var L2=S.wrap(take.map(function(w){return w.t}).join(' '),max);if(L2.length>lines){take.pop();break}}
  if(!take.length)take=[ws[i]];var seg={s:take[0].s,e:take[take.length-1].e,t:S.wrap(take.map(function(w){return w.t}).join(' '),max).join('\n')};if(x.w)seg.w=take;out.push(seg);i+=take.length}});
 return out};
/* Whisper word chunks -> cues: break on a pause, end punctuation, max duration or when the text no longer fits */
S.fromWords=function(words,o){o=o||{};var max=o.max||42,lines=o.lines||2,dur=o.dur||6,gap=o.gap||0.7,out=[],cur=[];
 function flush(){if(!cur.length)return;out.push({s:cur[0].s,e:cur[cur.length-1].e,t:S.wrap(cur.map(function(w){return w.t}).join(' '),max).join('\n'),w:cur});cur=[]}
 words.forEach(function(w){var t=String(w.t).trim();if(!t)return;var x={s:w.s,e:Math.max(w.e,w.s+0.05),t:t};
  if(cur.length){var last=cur[cur.length-1],txt=cur.map(function(q){return q.t}).concat(t).join(' ');
   if(x.s-last.e>gap||x.e-cur[0].s>dur||S.wrap(txt,max).length>lines||/[.!?…。！？]$/.test(last.t))flush()}
  cur.push(x)});flush();
 for(var i=0;i<out.length-1;i++)if(out[i].e>out[i+1].s)out[i].e=out[i+1].s;return out};
G.Subs=S;
})(typeof module!=='undefined'&&module.exports?module.exports:window);

(function(){if(typeof document==='undefined'||!window.AppKit)return;var K=AppKit,$=K.$,S=window.Subs;
var inp=$('#inp'),file=$('#file'),fmt=$('#fmt'),shift=$('#shift'),fps=$('#fps'),mx=$('#mx'),ln=$('#ln'),kar=$('#kar'),out=$('#out'),info=$('#info'),
 av=$('#av'),mdl=$('#mdl'),lng=$('#lng'),go=$('#go'),bar=$('#bar'),msg=$('#msg'),note=$('#note'),src=$('#src'),words=null,audio=null,auto=null,base='subtitles';
var st=K.state.get();if(st.f)fmt.value=st.f;if(st.x)mx.value=st.x;if(st.k)kar.checked=true;
if([].some.call(lng.options,function(o){return o.value===K.lang}))lng.value=K.lang;
function mb(){return +mdl.selectedOptions[0].getAttribute('data-mb')}
function cues(){var c=auto&&!inp.value.trim()?auto:S.parse(inp.value);return c}
function run(){var c=cues(),k=+fps.value||1,by=parseFloat(String(shift.value).replace(',','.'))||0;
 if(!c.length){out.value='';info.textContent=inp.value.trim()?K.t('none_found'):'';K.state.set({f:fmt.value,x:mx.value,k:kar.checked?1:0});return}
 var lost=c.filter(function(x){return x.e*k+by<=0}).length;/* these end before 0:00, so they collapse to zero length */
 c=S.shift(c,by,k);if(+mx.value)c=S.split(c,+mx.value,+ln.value||2);
 out.value=S.write(c,fmt.value,{karaoke:fmt.value==='ass'&&kar.checked});kar.disabled=fmt.value!=='ass';
 info.textContent=K.t('count',{n:c.length,from:(auto&&!inp.value.trim()?'Whisper':S.detect(inp.value).toUpperCase()),to:fmt.value.toUpperCase()})+(lost?' ! '+K.t('w_collapsed',{n:lost}):'');
 K.state.set({f:fmt.value,x:mx.value,k:kar.checked?1:0});if(K.snap)K.snap(K.t('count_s',{n:c.length}))}
[inp,shift].forEach(function(e){e.addEventListener('input',K.debounce?K.debounce(run,150):run)});[fmt,fps,mx,ln,kar].forEach(function(e){e.addEventListener('change',run)});
file.addEventListener('change',function(){var f=file.files[0];if(!f)return;base=f.name.replace(/\.[^.]+$/,'')||base;f.text().then(function(t){inp.value=t;auto=null;run()})});
$('#cp').addEventListener('click',function(){K.copy(out.value,this)});
$('#dl').addEventListener('click',function(){if(out.value)K.download(base+'.'+fmt.value,out.value)});
$('#demo').addEventListener('click',function(){inp.value='1\n00:00:01,000 --> 00:00:04,200\n'+K.t('demo1')+'\n\n2\n00:00:04,400 --> 00:00:08,000\n'+K.t('demo2')+'\n';auto=null;run()});
/* auto subtitles: Whisper with word timestamps in the shared ML worker */
function paint(){if(K.ml)K.ml.note(note,mdl.value,mb())}paint();mdl.addEventListener('change',paint);
if(!K.ml||!window.AudioContext&&!window.webkitAudioContext){go.disabled=true;msg.textContent=K.t('ml_err')}
function decode(buf){var AC=window.AudioContext||window.webkitAudioContext,ac=new AC({sampleRate:16000});
 return ac.decodeAudioData(buf).then(function(ab){var a=ab.getChannelData(0),o=a;if(ab.numberOfChannels>1){var b=ab.getChannelData(1);o=new Float32Array(a.length);for(var i=0;i<a.length;i++)o[i]=(a[i]+b[i])/2}try{ac.close()}catch(e){}return o})}
av.addEventListener('change',function(){var f=av.files[0];if(!f)return;base=f.name.replace(/\.[^.]+$/,'')||base;src.textContent=K.t('reading');go.disabled=true;audio=null;
 f.arrayBuffer().then(decode).then(function(d){audio=d;src.textContent=f.name+' · '+K.num(d.length/16000,0)+' s';go.disabled=!K.ml},function(){src.textContent=K.t('bad_file')})});
go.addEventListener('click',function(){if(!audio)return;go.disabled=true;var args={task:'transcribe',chunk_length_s:30,stride_length_s:5,return_timestamps:'word'};if(lng.value)args.language=lng.value;
 K.ml.run({task:'automatic-speech-recognition',model:mdl.value,opts:{dtype:'q8'},input:new Float32Array(audio),args:args,bar:bar,msg:msg,mb:mb()})
  .then(function(o){var ch=(o&&o.chunks)||[];words=ch.map(function(k){var a=k.timestamp[0],b=k.timestamp[1]==null?a+0.3:k.timestamp[1];return {s:a,e:b,t:k.text}});
   auto=S.fromWords(words,{max:+mx.value||42,lines:+ln.value||2});inp.value=S.toSRT(auto);paint();run()},function(){}).then(function(){go.disabled=!audio})});
run();
})();
