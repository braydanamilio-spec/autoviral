/* pure repair core (unit-tested in site/apps/tests/test_jsonfix.cjs). Own parser, no eval; numbers and valid strings are copied as written. */
(function(g){
var MAX=2e6,DEPTH=500,PREVIEW=2e5;
function Fail(code,at){this.code=code;this.at=at}
function locate(s){var nl=[-1],i=-1;while((i=s.indexOf('\n',i+1))>-1)nl.push(i);
 return function(at){var a=0,b=nl.length-1;while(a<b){var m=(a+b+1)>>1;if(nl[m]<at)a=m;else b=m-1}return {line:a+1,col:at-nl[a]}}}
var NUM=/^-?(0|[1-9]\d*)(\.\d+)?([eE][+-]?\d+)?$/,WORD=/[^\s,:{}\[\]"'\/#]/;
var LIT={'true':'true','false':'false','null':'null',True:'true',False:'false',None:'null',undefined:'null',NaN:'null',Infinity:'null','-Infinity':'null'};
/* parse one value of s[start,end) -> {node,end,fixes}; node = raw token string | {a:[]} | {o:[[rawKey,node]]} */
function parse(s,start,end){var i=start,fixes=[],depth=0,EOF={};
 function fix(code,at,x){fixes.push({code:code,at:at,x:x})}
 function ws(){for(;;){while(i<end&&/[\s\u00a0\ufeff]/.test(s[i])){if(!/[ \t\r\n]/.test(s[i]))fix('space',i);i++}
   var c=i<end?s[i]:'',d=i+1<end?s[i+1]:'',j;
   if(c==='#'||c==='/'&&d==='/'){fix('comment',i);j=s.indexOf('\n',i);i=j<0||j>end?end:j}
   else if(c==='/'&&d==='*'){fix('comment',i);j=s.indexOf('*/',i+2);i=j<0||j+2>end?end:j+2}
   else return}}
 function str(){var q=s[i],at=i,out='"';i++;if(q==="'")fix('squote',at);
  while(i<end){var c=s[i];
   if(c===q){i++;return {raw:out+'"',closed:true}}
   if(c==='\\'){var e=i+1<end?s[i+1]:'';
    if(e===''){i++;break}
    if(e==='u'){var h=s.slice(i+2,Math.min(i+6,end));
     if(/^[0-9a-fA-F]{4}$/.test(h)){out+='\\u'+h;i+=6;continue}
     if(i+2+h.length>=end&&/^[0-9a-fA-F]*$/.test(h)){i=end;break}
     fix('escape',i);out+='\\\\';i++;continue}
    if('"\\/bfnrt'.indexOf(e)>-1){out+=c+e;i+=2;continue}
    if(e==="'"){if(q!=="'")fix('escape',i);out+="'";i+=2;continue}
    fix('escape',i);out+='\\\\';i++;continue}
   if(c==='"'){out+='\\"';i++;continue}
   if(c<' '){fix('control',i);out+=JSON.stringify(c).slice(1,-1);i++;continue}
   out+=c;i++}
  fix('cut_string',at);return {raw:out+'"',closed:false}}
 function word(){var a=i;while(i<end&&WORD.test(s[i]))i++;return s.slice(a,i)}
 function number(w,at){if(NUM.test(w))return w;
  var t=w.replace(/^\+/,'').replace(/^(-?)\./,'$10.').replace(/\.(?=$|[eE])/,'');
  if(NUM.test(t)){fix('number',at,w);return t}return null}
 function value(){var c=s[i],at=i;
  if(c==='{'||c==='['){if(++depth>DEPTH)throw new Fail('deep',i);var r=c==='{'?obj():arr();depth--;return r}
  if(c==='"'||c==="'")return str().raw;
  var w=word();if(!w)throw new Fail('char',at);
  if(Object.prototype.hasOwnProperty.call(LIT,w)){if(LIT[w]!==w)fix(w==='True'||w==='False'||w==='None'?'python':'nonjson',at,w);
   else if(i>=end&&depth===0&&at!==start)fix('cut_check',at);return LIT[w]}
  var n=number(w,at);
  if(i>=end){ /* the input stops inside this token */
   if(n!==null){if(depth)fix('cut_check',at,w);return n}
   var full=['true','false','null','True','False','None'].filter(function(l){return l.indexOf(w)===0})[0];
   if(full){fix('cut_literal',at,w);return LIT[full]}
   var t=w.replace(/([eE][+-]?|\.|[+-])$/,'');if(t!==w&&NUM.test(t)){fix('cut_number',at,w);return t}
   if(/^[+-]$/.test(w))return EOF}
  if(n===null)throw new Fail('word',at);return n}
 /* shared list loop: commas and closers */
 function list(close,item){var at=i,need=false,comma=-1;i++;
  for(;;){var before=i;ws();var spaced=i>before;
   if(i>=end){if(comma>-1)fix('trailing',comma);fix(close==='}'?'cut_object':'cut_array',at);return}
   var c=s[i];
   if(c===close){if(comma>-1)fix('trailing',comma);i++;return}
   if(c===','){if(need){need=false;comma=i}else fix('extra_comma',i);i++;continue}
   if(c==='}'||c===']')throw new Fail('mismatch',i);
   if(need){if(!spaced&&!/[}\]]/.test(s[before-1])&&c!=='{'&&c!=='[')throw new Fail('comma',i);fix('missing_comma',before)}
   comma=-1;item();need=true}}
 function arr(){var a=[];list(']',function(){var v=value();if(v===EOF)fix('cut_drop',i-1);else a.push(v)});return {a:a}}
 function obj(){var o=[],seen=Object.create(null);list('}',function(){var at=i,k,c=s[i],name;
   if(c==='"'||c==="'"){var r=str();if(!r.closed){fix('cut_drop',at);return}k=r.raw}
   else{var w=word();if(!w)throw new Fail('key',at);if(i>=end){fix('cut_drop',at);return}fix('unquoted',at,w);k=JSON.stringify(w)}
   ws();if(i>=end){fix('cut_drop',at);return}
   if(s[i]!==':')throw new Fail('colon',i);i++;ws();
   if(i>=end){fix('cut_drop',at);return}
   var v=value();if(v===EOF){fix('cut_drop',at);return}
   try{name=JSON.parse(k)}catch(e){name=k}
   if(seen[name])fix('duplicate',at,name);seen[name]=1;o.push([k,v])});return {o:o}}
 ws();if(i>=end)throw new Fail('nojson',i);
 var node=value();if(node===EOF)throw new Fail('nojson',i);
 return {node:node,end:i,fixes:fixes,ws:function(){ws();return i}}}
function format(node,indent){var out=[],pad=indent||'';
 (function w(n,cur){if(typeof n==='string'){out.push(n);return}
  var isA=!!n.a,list=isA?n.a:n.o,nx=cur+pad,nl=pad?'\n':'';
  if(!list.length){out.push(isA?'[]':'{}');return}
  out.push(isA?'[':'{');
  list.forEach(function(x,k){out.push((k?',':'')+nl+nx);if(isA)w(x,nx);else{out.push(x[0]+(pad?': ':':'));w(x[1],nx)}});
  out.push(nl+cur+(isA?']':'}'))})(node,'');
 return out.join('')}
/* where the JSON probably is: inside a markdown fence if the reply has one, else the whole text */
function region(s){var t=s.replace(/^\s+/,'');
 if(/^[{\["]/.test(t))return {a:0,b:s.length};
 var re=/^[ \t]*(```+|~~~+)[^\n]*(\n|$)/gm,m;
 while((m=re.exec(s))){var a=re.lastIndex,close=new RegExp('^[ \\t]*'+m[1]+'[ \\t]*\\r?$','gm');close.lastIndex=a;var c=close.exec(s),b=c?c.index:s.length;
  if(/[{\[]/.test(s.slice(a,b)))return {a:a,b:b,fence:m.index,after:c?close.lastIndex:s.length};
  if(!c)break;re.lastIndex=close.lastIndex}
 return {a:0,b:s.length}}
/* index just after the bracket matching s[p], or -1 */
function matching(s,p,b){var d=0,q=false;for(var i=p;i<b;i++){var c=s[i];
  if(q){if(c==='\\')i++;else if(c==='"'||c==='\n')q=false}
  else if(c==='"')q=true;else if(c==='{'||c==='[')d++;else if(c==='}'||c===']'){if(!--d)return i+1}}return -1}
function repair(input){var s=String(input),lc;
 if(s.length>MAX)return {ok:false,error:{code:'big',line:1,col:1}};
 if(s.charCodeAt(0)===0xfeff)s=s.slice(1);
 lc=locate(s);
 function err(e){if(!(e instanceof Fail))throw e;var p=lc(e.at);return {ok:false,error:{code:e.code,line:p.line,col:p.col,near:s.slice(e.at,e.at+30).split('\n')[0]}}}
 var r=region(s),best=null,bad=null,pos=r.a,tries=0,p,x;
 var first=s.slice(r.a,r.b).search(/\S/);
 if(first<0)return err(new Fail('nojson',0));
 if(!/[{\[]/.test(s.slice(r.a,r.b))){ /* a lone scalar must be the whole text */
  try{x=parse(s,r.a,r.b);if(x.ws()<r.b)throw new Fail('nojson',r.a+first);best={x:x,from:r.a+first,len:1}}catch(e){if(!(e instanceof Fail))throw e;return err(new Fail('nojson',r.a+first))}}
 else while(pos<r.b&&tries++<50){
  var rel=s.slice(pos,r.b).search(/[{\[]/);if(rel<0)break;p=pos+rel;
  try{x=parse(s,p,r.b);if(!best||x.end-p>best.len)best={x:x,from:p,len:x.end-p};pos=x.end}
  catch(e){if(!(e instanceof Fail))throw e;var m=matching(s,p,r.b),len=(m<0?r.b:m)-p;
   if(!bad||len>bad.len)bad={e:e,len:len};if(m<0)break;pos=m}}
 /* never swap a broken document for a smaller piece that happens to parse */
 if(bad&&(!best||bad.len>best.len))return err(bad.e);
 if(!best)return err(new Fail('nojson',r.a));
 x=best.x;var tail=x.ws(),fixes=x.fixes.slice();
 if(r.fence!==undefined){fixes.push({code:'fence',at:r.fence});if(s.slice(0,r.fence).trim()||s.slice(r.after).trim())fixes.push({code:'prose',at:s.slice(0,r.fence).trim()?0:r.after})}
 if(s.slice(r.a,best.from).trim())fixes.push({code:'prose',at:r.a});
 if(tail<r.b)fixes.push({code:'after',at:tail,x:s.slice(tail,tail+40).split('\n')[0]});
 fixes.sort(function(a,b){return a.at-b.at});
 var pretty=format(x.node,'  ');
 return {ok:true,node:x.node,pretty:pretty,min:format(x.node,''),fixes:fixes.map(function(f){var q=lc(f.at);return {code:f.code,line:q.line,col:q.col,x:f.x}})}}
g.JsonFix={repair:repair,format:format,MAX:MAX,DEPTH:DEPTH,PREVIEW:PREVIEW};
})(typeof window!=='undefined'?window:this);

(function(){if(typeof window==='undefined'||!window.AppKit)return;var K=window.AppKit,$=K.$,J=window.JsonFix,out='';
var inp=$('#in'),res=$('#res'),min=$('#min');
function at(o){return K.t('pos',{l:o.line,c:o.col})}
function run(){var s=inp.value,st=$('#st'),er=$('#err'),ul=$('#fx'),r=null;out='';ul.textContent='';
 if(s.trim()){try{r=J.repair(s)}catch(e){r={ok:false,error:{code:'deep',line:1,col:1}}}}
 var good=!!(r&&r.ok);
 if(good){try{out=min.checked?r.min:r.pretty}catch(e){good=false}}
 st.hidden=!good;er.hidden=!r||good;
 if(good){st.textContent=r.fixes.length?K.t('st_fixed',{n:r.fixes.length}):K.t('st_valid');
  r.fixes.slice(0,200).forEach(function(f){var li=document.createElement('li');li.textContent=at(f)+': '+K.t('fx_'+f.code)+(f.x?' ('+String(f.x).slice(0,40)+')':'');ul.appendChild(li)});
  if(r.fixes.length>200){var li=document.createElement('li');li.textContent=K.t('fx_more',{n:r.fixes.length-200});ul.appendChild(li)}}
 else if(r)er.textContent=at(r.error)+': '+K.t('er_'+r.error.code)+(r.error.near?' ['+r.error.near+']':'');
 $('#fxBox').hidden=!(good&&r.fixes.length);
 res.textContent=out.slice(0,J.PREVIEW);$('#cut').hidden=out.length<=J.PREVIEW;
 $('#cpy').disabled=$('#dl').disabled=!out}
var rd=K.debounce(run,250);
inp.addEventListener('input',rd);min.addEventListener('change',run);$('#go').addEventListener('click',function(){run();if(!inp.value.trim()){var er=$('#err');er.hidden=false;er.textContent=K.t('er_nojson');inp.focus()}});
$('#ex').addEventListener('click',function(){inp.value="Here is the data you asked for:\n```json\n{\n  name: 'Ada', // lead\n  \"id\": 9007199254740993,\n  \"active\": True,\n  \"tags\": [\"a\" \"b\",],\n  \"note\": \"the reply stopped he";run()});
$('#clr').addEventListener('click',function(){inp.value='';run();inp.focus()});
$('#cpy').addEventListener('click',function(){if(out)K.copy(out,this)});
$('#dl').addEventListener('click',function(){if(out)K.download('fixed.json',out+'\n','application/json')});
run();
})();
