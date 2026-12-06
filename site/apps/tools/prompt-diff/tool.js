/* pure diff core (unit-tested in site/apps/tests/test_promptdiff.cjs). Own Myers O(ND) diff over tokens; no dependency, no network. */
/*DIFFCORE*/
(function(g){
var MAX=400000,MAXTOK=60000,MAXD=1500;
function tokens(s,mode){
 if(mode==='line'){var o=[],i=0,j;while(i<s.length){j=s.indexOf('\n',i);if(j<0){o.push(s.slice(i));break}o.push(s.slice(i,j+1));i=j+1}return o}
 if(mode==='char')return Array.from(s);
 return s.match(/\s+|[\p{L}\p{N}_'’-]+|[^\s]/gu)||[]}
function norm(t,o){if(o.ws&&/^\s+$/.test(t))return ' ';return o.ci?t.toLowerCase():t}
/* Myers: returns ops [{t:'=','+','-',s:string}] ; falls back to a whole-block replace when the edit distance is huge */
function myers(a,b){
 var n=a.length,m=b.length,max=Math.min(n+m,MAXD),off=max,v=new Int32Array(2*max+2),tr=[],d,k,x,y,i;
 for(d=0;d<=max;d++){tr.push(v.slice());
  for(k=-d;k<=d;k+=2){
   if(k===-d||(k!==d&&v[off+k-1]<v[off+k+1]))x=v[off+k+1];else x=v[off+k-1]+1;
   y=x-k;while(x<n&&y<m&&a[x]===b[y]){x++;y++}
   v[off+k]=x;
   if(x>=n&&y>=m){return back(tr,a,b,d,off)}}}
 return null}
function back(tr,a,b,D,off){var x=a.length,y=b.length,ops=[],d,k,px,py,pk,v;
 for(d=D;d>0;d--){v=tr[d];k=x-y;
  if(k===-d||(k!==d&&v[off+k-1]<v[off+k+1]))pk=k+1;else pk=k-1;
  px=v[off+pk];py=px-pk;
  while(x>px&&y>py){ops.push(['=',a[x-1]]);x--;y--}
  if(x===px)ops.push(['+',b[y-1]]),y--;else ops.push(['-',a[x-1]]),x--}
 while(x>0&&y>0){ops.push(['=',a[x-1]]);x--;y--}
 return ops.reverse()}
function diff(A,B,o){o=o||{};var mode=o.mode||'word';
 if(A.length>MAX||B.length>MAX)return {error:'big'};
 var ta=tokens(A,mode),tb=tokens(B,mode);
 if(ta.length>MAXTOK||tb.length>MAXTOK)return {error:'big'};
 /* trim common prefix/suffix first: keeps the search tiny for small edits */
 var na=ta.map(function(t){return norm(t,o)}),nb=tb.map(function(t){return norm(t,o)}),p=0,s=0;
 while(p<na.length&&p<nb.length&&na[p]===nb[p])p++;
 while(s<na.length-p&&s<nb.length-p&&na[na.length-1-s]===nb[nb.length-1-s])s++;
 var mid=myers(na.slice(p,na.length-s),nb.slice(p,nb.length-s)),ops=[],i;
 for(i=0;i<p;i++)ops.push({t:'=',s:tb[i]});
 if(mid){var ia=p,ib=p;mid.forEach(function(op){if(op[0]==='=')ops.push({t:'=',s:tb[ib]}),ia++,ib++;else if(op[0]==='+')ops.push({t:'+',s:tb[ib++]});else ops.push({t:'-',s:ta[ia++]})})}
 else{for(i=p;i<ta.length-s;i++)ops.push({t:'-',s:ta[i]});for(i=p;i<tb.length-s;i++)ops.push({t:'+',s:tb[i]})}
 for(i=0;i<s;i++)ops.push({t:'=',s:tb[tb.length-s+i]});
 /* merge neighbours of the same kind; put removals before additions inside a change */
 var out=[],cur=null;ops.forEach(function(x){if(cur&&cur.t===x.t)cur.s+=x.s;else out.push(cur=({t:x.t,s:x.s}))});
 for(i=0;i+2<out.length;i++)if(out[i].t==='+'&&out[i+1].t==='-'){var tmp=out[i];out[i]=out[i+1];out[i+1]=tmp}
 var m2=[];out.forEach(function(x){var l=m2[m2.length-1];if(l&&l.t===x.t)l.s+=x.s;else m2.push(x)});
 var st={add:0,del:0,same:0};m2.forEach(function(x){var n=mode==='char'?Array.from(x.s).length:(x.s.match(/[\p{L}\p{N}_'’-]+/gu)||[]).length;if(mode==='line')n=x.s.split('\n').length-(x.s.slice(-1)==='\n'?1:0);
  if(x.t==='+')st.add+=n;else if(x.t==='-')st.del+=n;else st.same+=n});
 st.ratio=(st.same+st.add+st.del)?st.same/(st.same+Math.max(st.add,st.del)):1;
 st.changed=m2.some(function(x){return x.t!=='='});
 return {ok:true,ops:m2,stat:st}}
/* unified-style text (line mode ops expected) for copying */
function unified(ops,la,lb){var out=['--- '+la,'+++ '+lb];
 ops.forEach(function(x){var pre=x.t==='+'?'+':x.t==='-'?'-':' ';x.s.replace(/\n$/,'').split('\n').forEach(function(l){out.push(pre+l)})});
 return out.join('\n')+'\n'}
g.PromptDiff={diff:diff,unified:unified,tokens:tokens,MAX:MAX};
})(typeof window!=='undefined'?window:this);
/*/DIFFCORE*/

(function(){if(typeof window==='undefined'||!window.AppKit)return;var K=window.AppKit,$=K.$,D=window.PromptDiff,last=null;
var A=$('#a'),B=$('#b'),view=$('#dv'),mode=$('#mode'),ci=$('#ci'),ws=$('#ws');
function render(){
 var a=A.value,b=B.value;view.textContent='';last=null;
 var st=$('#st'),er=$('#err');er.hidden=true;
 if(!a&&!b){st.hidden=true;$('#cpy').disabled=$('#dl').disabled=true;$('#sumbox').hidden=true;return}
 var r=D.diff(a,b,{mode:mode.value,ci:ci.checked,ws:ws.checked});
 if(r.error){er.hidden=false;er.textContent=K.t('er_big');st.hidden=true;$('#cpy').disabled=$('#dl').disabled=true;return}
 last=r;
 r.ops.forEach(function(x){var e=document.createElement(x.t==='+'?'ins':x.t==='-'?'del':'span');e.textContent=x.s;view.appendChild(e)});
 st.hidden=false;st.textContent=r.stat.changed?K.t('st_diff'):K.t('st_same');
 var ea=K.estimate(a),eb=K.estimate(b),dt=eb-ea;
 $('#sumbox').hidden=false;
 $('#k_add').textContent='+'+K.num(r.stat.add);$('#k_del').textContent='−'+K.num(r.stat.del);
 $('#k_tok').textContent=(dt>0?'+':dt<0?'−':'')+K.num(Math.abs(dt));
 $('#k_len').textContent=K.num(Array.from(a).length)+' → '+K.num(Array.from(b).length);
 $('#cpy').disabled=$('#dl').disabled=!r.stat.changed}
function unifiedText(){var r=D.diff(A.value,B.value,{mode:'line',ci:ci.checked,ws:ws.checked});return r.ok?D.unified(r.ops,K.t('lbl_a'),K.t('lbl_b')):''}
var rd=K.debounce(render,200);[A,B].forEach(function(e){e.addEventListener('input',rd)});[mode,ci,ws].forEach(function(e){e.addEventListener('change',function(){render();save()})});
function save(){K.state.set({m:mode.value==='word'?'':mode.value,i:ci.checked?'1':'',w:ws.checked?'1':''})}
$('#swap').addEventListener('click',function(){var t=A.value;A.value=B.value;B.value=t;render()});
$('#clr').addEventListener('click',function(){A.value=B.value='';render();A.focus()});
$('#ex').addEventListener('click',function(){A.value=K.t('ex_a');B.value=K.t('ex_b');render()});
$('#cpy').addEventListener('click',function(){var t=unifiedText();if(t)K.copy(t,this)});
$('#dl').addEventListener('click',function(){var t=unifiedText();if(t)K.download('prompt.diff',t)});
var s0=K.state.get();if(s0.m&&/^(word|line|char)$/.test(s0.m))mode.value=s0.m;ci.checked=s0.i==='1';ws.checked=s0.w==='1';
render();
})();
