/* pure chunking core (unit-tested in site/apps/tests/test_chunker.cjs). Splits text into pieces of at most `size` tokens, keeping
   paragraph / sentence / word boundaries, with optional overlap. Every chunk is a contiguous slice of the original text. No network. */
(function(g){
var MAXCHARS=2000000,MAXCHUNKS=20000;
function slices(text,off,re){var o=[],m;re.lastIndex=0;while((m=re.exec(text))!==null){if(m[0]==='')break;o.push({a:off+m.index,b:off+m.index+m[0].length})}return o}
var LEVELS={
 para:function(t,off){return slices(t,off,/[^\n]*(?:\n[ \t]*){2,}|[^\n]+(?:\n(?![ \t]*\n)[^\n]*)*/g)},
 sent:function(t,off){return slices(t,off,/[^.!?。！？]*[.!?。！？]+["'”’)\]]*\s*|[^.!?。！？]+$/g)},
 word:function(t,off){return slices(t,off,/\S+\s*/g)}};
function build(text,size,mode,est){
 var order=mode==='fixed'?['word']:mode==='sentence'?['sent','word']:['para','sent','word'],out=[];
 function put(a,b,li){var seg=text.slice(a,b);
  if(!seg)return;
  if(est(seg)<=size||seg.length<=1){out.push({a:a,b:b});return}
  if(li<order.length){var ps=LEVELS[order[li]](seg,a);
   if(ps.length>1||(ps.length===1&&(ps[0].a!==a||ps[0].b!==b))){ps.forEach(function(p){put(p.a,p.b,li+1)});return}
   put(a,b,li+1);return}
  /* one run with no usable break that is still too large: cut it by characters */
  var i=a;while(i<b){var j=Math.min(b,i+Math.max(1,size*3));while(j>i+1&&est(text.slice(i,j))>size)j=i+Math.max(1,Math.floor((j-i)/2));out.push({a:i,b:j});i=j}}
 put(0,text.length,0);return out}
function split(text,o,est){o=o||{};est=est||function(s){return Math.ceil(s.length/4)};
 if(text.length>MAXCHARS)return {error:'big'};
 var size=Math.max(10,Math.min(8000,Math.floor(+o.size||500))),ov=Math.max(0,Math.min(Math.floor(size/2),Math.floor(+o.overlap||0)));
 if(!text.trim())return {ok:true,chunks:[],size:size,overlap:ov};
 var units=build(text,size,o.mode||'paragraph',est),chunks=[],cur=[],tok=0;
 units.forEach(function(u){u.t=est(text.slice(u.a,u.b))});

 /* where the next chunk starts so it repeats at most `ov` tokens of this one: the earliest sentence (else word) start that fits */
 function tail(a,b,next){if(ov<=0)return null;var seg=text.slice(a,b),lv=['sent','word'];
  for(var l=0;l<lv.length;l++){var ps=LEVELS[lv[l]](seg,a);
   for(var q=0;q<ps.length;q++){var st=ps[q].a;if(st<=a)continue;var t=est(text.slice(st,b));if(t<=ov&&t+next<=size)return st}}
  return null}
 function emit(){if(!cur.length)return;var a=cur[0].a,b=cur[cur.length-1].b,s=text.slice(a,b);if(s.trim())chunks.push({text:s,start:a,end:b,tokens:est(s)})}
 for(var i=0;i<units.length;i++){var u=units[i];
  if(cur.length&&tok+u.t>size){emit();
   var carry=[],ct=0,a0=cur[0].a,b0=cur[cur.length-1].b,t0=tail(a0,b0,u.t);
   if(t0!==null){ct=est(text.slice(t0,b0));carry=[{a:t0,b:b0,t:ct}]}
   cur=carry;tok=ct}
  cur.push(u);tok+=u.t;
  if(chunks.length>MAXCHUNKS)return {error:'many'}}
 emit();
 return {ok:true,chunks:chunks,size:size,overlap:ov}}
function jsonl(chunks){return chunks.map(function(c,i){return JSON.stringify({id:i+1,text:c.text,tokens:c.tokens,start:c.start,end:c.end})}).join('\n')+'\n'}
function joined(chunks){return chunks.map(function(c){return c.text.replace(/\s+$/,'')}).join('\n\n---\n\n')+'\n'}
g.Chunker={split:split,jsonl:jsonl,joined:joined,MAXCHARS:MAXCHARS};
})(typeof window!=='undefined'?window:this);

(function(){if(typeof window==='undefined'||!window.AppKit)return;var K=window.AppKit,$=K.$,C=window.Chunker,last=null;
var txt=$('#txt'),size=$('#size'),ov=$('#ov'),mode=$('#mode'),LIST=300,BTN=['#cj','#dj','#dt'];
function say(m,bad){var st=$('#st'),er=$('#err');st.hidden=!!bad||!m;er.hidden=!bad;(bad?er:st).textContent=m||''}
function clearOut(){$('#cl').textContent='';$('#kp').hidden=true;$('#more').hidden=true;BTN.forEach(function(s){$(s).disabled=true});last=null}
function run(){var t=txt.value;clearOut();K.state.set({s:size.value==='500'?'':size.value,o:ov.value==='50'?'':ov.value,m:mode.value==='paragraph'?'':mode.value});
 if(!t.trim()){say('');return}
 var r=C.split(t,{size:size.value,overlap:ov.value,mode:mode.value},K.estimate);
 if(r.error){say(K.t(r.error==='big'?'er_big':'er_many'),true);return}
 last=r;var n=r.chunks.length,sum=0,mx=0;r.chunks.forEach(function(c){sum+=c.tokens;if(c.tokens>mx)mx=c.tokens});
 say(K.t('st_n',{n:K.num(n)}));$('#kp').hidden=false;
 $('#k_n').textContent=K.num(n);$('#k_avg').textContent=K.num(n?Math.round(sum/n):0);$('#k_max').textContent=K.num(mx);$('#k_all').textContent=K.num(sum);
 var ul=$('#cl');r.chunks.slice(0,LIST).forEach(function(c,i){var li=document.createElement('li'),h=document.createElement('div'),p=document.createElement('pre');h.className='ch-h';
  var s=document.createElement('b');s.textContent=K.t('chunk',{n:i+1});var m=document.createElement('span');m.textContent=K.t('ch_meta',{t:K.num(c.tokens),c:K.num(c.text.length)});
  var b=document.createElement('button');b.type='button';b.className='chip';b.textContent=K.t('copy');b.setAttribute('aria-label',K.t('copy')+' · '+K.t('chunk',{n:i+1}));b.addEventListener('click',function(){K.copy(c.text,b)});
  h.appendChild(s);h.appendChild(m);h.appendChild(b);p.className='out';p.dir='auto';p.textContent=c.text;li.appendChild(h);li.appendChild(p);ul.appendChild(li)});
 $('#more').hidden=n<=LIST;if(n>LIST)$('#more').textContent=K.t('more',{n:K.num(n-LIST)});
 BTN.forEach(function(s){$(s).disabled=!n})}
var rd=K.debounce(run,250);txt.addEventListener('input',rd);[size,ov,mode].forEach(function(e){e.addEventListener('input',rd);e.addEventListener('change',run)});
$('#ex').addEventListener('click',function(){txt.value=K.t('ex_text');run()});
$('#clr').addEventListener('click',function(){txt.value='';run();txt.focus()});
$('#cj').addEventListener('click',function(){if(last)K.copy(C.jsonl(last.chunks),this)});
$('#dj').addEventListener('click',function(){if(last)K.download('chunks.jsonl',C.jsonl(last.chunks),'application/x-ndjson')});
$('#dt').addEventListener('click',function(){if(last)K.download('chunks.txt',C.joined(last.chunks))});
var s0=K.state.get();if(/^\d+$/.test(s0.s||''))size.value=s0.s;if(/^\d+$/.test(s0.o||''))ov.value=s0.o;if(/^(sentence|fixed)$/.test(s0.m||''))mode.value=s0.m;
run();
})();
