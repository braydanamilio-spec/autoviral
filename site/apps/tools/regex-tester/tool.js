(function(){if(typeof window==='undefined'||!window.AppKit)return;var K=window.AppKit,$=K.$,W=null,seq=0,tmo=null,last=null;
var LIB=[['email','[\\w.+-]+@[\\w-]+(?:\\.[\\w-]+)+','g'],['url','https?:\\/\\/[^\\s<>"\']+','gi'],['date','\\b(\\d{4})-(\\d{2})-(\\d{2})\\b','g'],['ipv4','\\b(?:(?:25[0-5]|2[0-4]\\d|1?\\d?\\d)\\.){3}(?:25[0-5]|2[0-4]\\d|1?\\d?\\d)\\b','g'],['hex','#(?:[0-9a-fA-F]{3}){1,2}\\b','g'],['uuid','\\b[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}\\b','gi'],['words','\\b(\\p{L}+)\\b','gu'],['num','-?\\d+(?:[.,]\\d+)?','g']];
var pat=$('#pat'),txt=$('#txt'),rep=$('#rep'),lib=$('#lib'),FL=['g','i','m','s','u','d'];
function flags(){return FL.filter(function(f){return $('#f_'+f).checked}).join('')}
LIB.forEach(function(p){var o=document.createElement('option');o.value=p[0];o.textContent=K.t('p_'+p[0]);lib.appendChild(o)});
function worker(){if(!W){try{W=new Worker('/apps/assets/re-worker.js?v='+((document.querySelector('script[data-rv]')||{getAttribute:function(){return '1'}}).getAttribute('data-rv')));W.onmessage=done;W.onerror=function(){W=null;show({error:'worker'})}}catch(e){W=null}}return W}
function done(e){var d=e.data||{};if(d.id!==seq)return;clearTimeout(tmo);show(d)}
function say(msg,bad){var st=$('#st'),er=$('#err');st.hidden=!!bad||!msg;er.hidden=!bad;(bad?er:st).textContent=msg||''}
function clearOut(){$('#hl').textContent='';$('#ml').textContent='';$('#mbox').hidden=true;$('#rbox').hidden=true;$('#cpy').disabled=true;last=null}
function show(d){clearOut();
 if(d.error){say(d.error==='syntax'?K.t('er_syntax',{m:d.msg}):d.error==='big'?K.t('er_big'):d.error==='slow'?K.t('er_slow'):K.t('er_worker'),true);return}
 var n=d.matches.length;last=d;
 say(n?K.t('st_n',{n:K.num(n)})+(d.more?' '+K.t('st_more',{n:K.num(d.matches.length)}):''):K.t('st_none'));
 /* highlighted text */
 var t=txt.value,hl=$('#hl'),pos=0,k=0;
 d.matches.forEach(function(m){if(m.len===0||m.i<pos)return;if(m.i>pos)hl.appendChild(document.createTextNode(t.slice(pos,m.i)));
  var e=document.createElement('mark');e.className='m'+(k++%2);e.textContent=t.slice(m.i,m.i+m.len);hl.appendChild(e);pos=m.i+m.len});
 hl.appendChild(document.createTextNode(t.slice(pos)));
 /* table */
 if(n){$('#mbox').hidden=false;var tb=$('#ml');
  d.matches.slice(0,200).forEach(function(m,i){var tr=document.createElement('tr');
   [String(i+1),String(m.i),m.s||'∅',m.g.map(function(x,j){return (j+1)+': '+(x===null?'—':x)}).concat(m.n?Object.keys(m.n).map(function(k){return k+': '+(m.n[k]===null?'—':m.n[k])}):[]).join('\n')].forEach(function(c,j){var td=document.createElement('td');td.textContent=c;if(j>1)td.className='mono';tr.appendChild(td)});tb.appendChild(tr)})}
 if(d.replaced!=null){$('#rbox').hidden=false;$('#rv').textContent=d.replaced;$('#cpy').disabled=false}
 else if(d.rerr){$('#rbox').hidden=false;$('#rv').textContent=K.t('er_rep',{m:d.rerr})}
}
function go(){var src=pat.value,txtv=txt.value;K.state.set({p:src,f:flags()==='g'?'':flags()});
 if(!src&&!txtv){clearOut();say('');return}
 var w=worker();if(!w){say(K.t('er_worker'),true);return}
 var id=++seq;w.postMessage({id:id,src:src,flags:flags(),text:txtv,repl:rep.value||null,limit:1000});
 clearTimeout(tmo);tmo=setTimeout(function(){if(id!==seq)return;try{w.terminate()}catch(e){}W=null;clearOut();say(K.t('er_slow'),true)},1500)}
var rd=K.debounce(go,180);[pat,txt,rep].forEach(function(e){e.addEventListener('input',rd)});FL.forEach(function(f){$('#f_'+f).addEventListener('change',go)});
lib.addEventListener('change',function(){var p=LIB.filter(function(x){return x[0]===lib.value})[0];if(!p)return;pat.value=p[1];FL.forEach(function(f){$('#f_'+f).checked=p[2].indexOf(f)>-1});go()});
$('#ex').addEventListener('click',function(){pat.value='(?<user>[\\w.+-]+)@(?<host>[\\w-]+(?:\\.[\\w-]+)+)';FL.forEach(function(f){$('#f_'+f).checked=f==='g'});txt.value=K.t('ex_text');rep.value='$<user> at $<host>';go()});
$('#clr').addEventListener('click',function(){pat.value=txt.value=rep.value='';lib.value='';go();pat.focus()});
$('#cpy').addEventListener('click',function(){if(last&&last.replaced!=null)K.copy(last.replaced,this)});
var s0=K.state.get();if(typeof s0.p==='string')pat.value=s0.p;FL.forEach(function(f){$('#f_'+f).checked=s0.f!=null&&s0.f!==''?s0.f.indexOf(f)>-1:f==='g'});
go();
})();
