/* Regex tester engine for /apps. Runs a user's JavaScript RegExp over a text inside a Web Worker, so a catastrophic pattern can be stopped
   by the page (it terminates the worker after a time limit). Pure and unit-tested (site/apps/tests/test_regex.cjs). No network. */
(function(g){
var MAXTEXT=200000,MAXM=1000,CUT=200;
function cut(s){s=String(s);return s.length>CUT?s.slice(0,CUT):s}
function run(src,flags,text,repl,limit){
 limit=Math.min(limit||MAXM,MAXM);
 if(text.length>MAXTEXT)return {error:'big'};
 flags=String(flags||'').replace(/[^dgimsuvy]/g,'');
 var re;try{re=new RegExp(src,flags)}catch(e){return {error:'syntax',msg:String(e.message||e).replace(/^Invalid regular expression: /,'')}}
 var out=[],m,all=re.global||re.sticky,more=false;
 if(!src&&!all){/* empty pattern matches everywhere: still fine */}
 re.lastIndex=0;
 while((m=re.exec(text))!==null){
  if(out.length>=limit){more=true;break}
  var o={i:m.index,s:cut(m[0]),len:m[0].length,g:Array.prototype.slice.call(m,1).map(function(x){return x===undefined?null:cut(x)})};
  if(m.groups){o.n={};Object.keys(m.groups).forEach(function(k){o.n[k]=m.groups[k]===undefined?null:cut(m.groups[k])})}
  out.push(o);
  if(!all)break;
  if(m[0]==='')re.lastIndex++}
 var res={ok:true,matches:out,more:more};
 if(repl!=null&&repl!==''){re.lastIndex=0;try{var r=text.replace(re,repl);res.replaced=r.length>MAXTEXT?r.slice(0,MAXTEXT):r;res.rcut=r.length>MAXTEXT}catch(e){res.rerr=String(e.message||e)}}
 return res}
g.RegexRun={run:run,MAXTEXT:MAXTEXT,MAXM:MAXM};
if(typeof importScripts==='function'&&typeof g.postMessage==='function'){
 g.onmessage=function(e){var d=e.data||{},r;try{r=run(String(d.src||''),d.flags,String(d.text||''),d.repl==null?null:String(d.repl),d.limit)}catch(x){r={error:'syntax',msg:String(x&&x.message||x)}}r.id=d.id;g.postMessage(r)}}
})(typeof self!=='undefined'?self:this);
