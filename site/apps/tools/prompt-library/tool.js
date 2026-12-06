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

/* pure store core (unit-tested in site/apps/tests/test_promptlibrary.cjs): plain objects in, plain objects out; the page only reads and writes localStorage. */
(function(g){
var LIM={prompts:300,versions:60,text:200000,title:120,tags:8,tag:30,note:200,file:8000000};
function clean(s,n){return String(s==null?'':s).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g,'').slice(0,n)}
function tagList(x){var a=Array.isArray(x)?x:String(x||'').split(/[,;\n]/),seen={},o=[];a.forEach(function(t){t=clean(t,LIM.tag).trim().toLowerCase();if(t&&!seen[t]&&o.length<LIM.tags){seen[t]=1;o.push(t)}});return o}
function uid(db){var id;do{id=Math.random().toString(36).slice(2,10)}while(db.items.some(function(x){return x.id===id}));return id}
function empty(){return {v:1,items:[]}}
/* save text as a new version of item id (or a new item). Same text as the latest version only updates title/tags. */
function save(db,id,f,now){
 var text=clean(f.text,LIM.text),title=clean(f.title,LIM.title).trim(),it=id&&db.items.filter(function(x){return x.id===id})[0];
 if(!text.trim())return {error:'empty'};
 if(!it){if(db.items.length>=LIM.prompts)return {error:'full'};
  it={id:uid(db),title:title||text.trim().split('\n')[0].slice(0,60),tags:[],created:now,updated:now,versions:[]};db.items.unshift(it)}
 else if(title)it.title=title;
 it.tags=tagList(f.tags);
 var last=it.versions[it.versions.length-1],changed=!last||last.text!==text;
 if(changed){it.versions.push({t:now,text:text,note:clean(f.note,LIM.note).trim()});while(it.versions.length>LIM.versions)it.versions.shift()}
 it.updated=now;
 return {ok:true,id:it.id,changed:changed,n:it.versions.length}}
function remove(db,id){var n=db.items.length;db.items=db.items.filter(function(x){return x.id!==id});return db.items.length<n}
function norm(s){return String(s).toLowerCase()}
function search(db,q,tag){q=norm(q||'').trim();var w=q?q.split(/\s+/):[];
 return db.items.filter(function(it){if(tag&&it.tags.indexOf(tag)<0)return false;
  var last=it.versions[it.versions.length-1],hay=norm(it.title+' '+it.tags.join(' ')+' '+(last?last.text:''));
  return w.every(function(x){return hay.indexOf(x)>-1})}).sort(function(a,b){return b.updated-a.updated})}
function allTags(db){var c={};db.items.forEach(function(it){it.tags.forEach(function(t){c[t]=(c[t]||0)+1})});return Object.keys(c).sort(function(a,b){return c[b]-c[a]||(a<b?-1:1)}).slice(0,30)}
/* anything read from storage or from a file is validated; unknown fields are dropped */
function sane(x){
 if(!x||typeof x!=='object'||!Array.isArray(x.items))return null;
 var out=empty();
 x.items.slice(0,LIM.prompts).forEach(function(it){
  if(!it||typeof it!=='object'||!Array.isArray(it.versions))return;
  var vs=it.versions.slice(-LIM.versions).map(function(v){return v&&typeof v==='object'&&typeof v.text==='string'&&v.text.trim()?{t:isFinite(+v.t)?+v.t:0,text:clean(v.text,LIM.text),note:clean(v.note,LIM.note)}:null}).filter(Boolean);
  if(!vs.length)return;
  var id=clean(it.id,16).replace(/[^a-z0-9]/gi,'')||uid(out);
  if(out.items.some(function(o){return o.id===id}))id=uid(out);
  out.items.push({id:id,title:clean(it.title,LIM.title).trim()||'—',tags:tagList(it.tags),created:isFinite(+it.created)?+it.created:vs[0].t,updated:isFinite(+it.updated)?+it.updated:vs[vs.length-1].t,versions:vs})});
 return out}
function parse(text){if(typeof text!=='string'||text.length>LIM.file)return null;try{return sane(JSON.parse(text))}catch(e){return null}}
/* merge an imported library: same id + same latest text = skip, same id + other text = add as a version, new id = new item */
function merge(db,inc){var added=0,vers=0;
 inc.items.forEach(function(it){var mine=db.items.filter(function(x){return x.id===it.id})[0];
  if(!mine){if(db.items.length<LIM.prompts){db.items.push(it);added++}return}
  var have={};mine.versions.forEach(function(v){have[v.text]=1});
  it.versions.forEach(function(v){if(!have[v.text]){mine.versions.push(v);vers++}});
  mine.versions.sort(function(a,b){return a.t-b.t});while(mine.versions.length>LIM.versions)mine.versions.shift();
  mine.updated=Math.max(mine.updated,it.updated)});
 return {added:added,versions:vers}}
function exportText(db){return JSON.stringify({v:1,app:'aistepguide-prompt-library',items:db.items},null,1)}
g.PromptStore={LIM:LIM,empty:empty,save:save,remove:remove,search:search,allTags:allTags,sane:sane,parse:parse,merge:merge,exportText:exportText};
})(typeof window!=='undefined'?window:this);

(function(){if(typeof window==='undefined'||!window.AppKit)return;var K=window.AppKit,$=K.$,S=window.PromptStore,D=window.PromptDiff,KEY='apps:prompt-library:v1',db=S.empty(),cur=null,tag='',persist=true;
function load(){try{var t=localStorage.getItem(KEY);if(t){var d=S.parse(t);if(d)db=d}}catch(e){persist=false}}
function put(){try{localStorage.setItem(KEY,JSON.stringify({v:1,items:db.items}));persist=true;$('#nostore').hidden=true}catch(e){persist=false;$('#nostore').hidden=false}}
var ttl=$('#ttl'),tg=$('#tags'),txt=$('#txt'),note=$('#note'),st=$('#st'),er=$('#err');
function say(msg,bad){er.hidden=!bad;st.hidden=!!bad;(bad?er:st).textContent=msg}
function fmt(t){try{return new Intl.DateTimeFormat(K.lang==='ar'?'ar-u-nu-latn':K.lang,{dateStyle:'medium',timeStyle:'short'}).format(new Date(t))}catch(e){return new Date(t).toISOString().slice(0,16).replace('T',' ')}}
function item(id){return db.items.filter(function(x){return x.id===id})[0]||null}
function drawTags(){var box=$('#tagbox'),a=S.allTags(db);box.textContent='';box.hidden=!a.length;
 [''].concat(a).forEach(function(t){var b=document.createElement('button');b.type='button';b.className='chip';b.setAttribute('aria-pressed',String(t===tag));b.textContent=t||K.t('all');b.addEventListener('click',function(){tag=t;drawList();drawTags()});box.appendChild(b)})}
function drawList(){var ul=$('#lst'),r=S.search(db,$('#q').value,tag);ul.textContent='';
 $('#empty').hidden=!!db.items.length;$('#none').hidden=!(db.items.length&&!r.length);$('#cnt').textContent=K.t('count',{n:K.num(db.items.length)});
 r.forEach(function(it){var li=document.createElement('li'),b=document.createElement('button'),last=it.versions[it.versions.length-1];b.type='button';b.className='pl-i';if(it.id===cur)b.setAttribute('aria-current','true');
  var h=document.createElement('b');h.textContent=it.title;var m=document.createElement('span');m.textContent=K.t('meta',{v:it.versions.length,d:fmt(it.updated),t:K.num(K.estimate(last.text))});
  var p=document.createElement('span');p.className='pl-p';p.textContent=last.text.replace(/\s+/g,' ').slice(0,110);
  b.appendChild(h);b.appendChild(m);b.appendChild(p);b.addEventListener('click',function(){open(it.id)});li.appendChild(b);ul.appendChild(li)})}
function drawVers(){var box=$('#det'),it=cur&&item(cur),ol=$('#vl');ol.textContent='';$('#dv').textContent='';$('#dvbox').hidden=true;box.hidden=!it;if(!it)return;
 $('#dh').textContent=it.title;
 it.versions.slice().reverse().forEach(function(v,k){var n=it.versions.length-k,li=document.createElement('li'),sp=document.createElement('span');
  sp.textContent=K.t('ver',{n:n})+' · '+fmt(v.t)+(v.note?' · '+v.note:'');li.appendChild(sp);
  var r=document.createElement('button');r.type='button';r.className='chip';r.textContent=K.t('restore');r.addEventListener('click',function(){txt.value=v.text;say(K.t('restored',{n:n}));upd()});
  var c=document.createElement('button');c.type='button';c.className='chip';c.textContent=K.t('compare');c.addEventListener('click',function(){cmp(v,n)});
  li.appendChild(r);li.appendChild(c);ol.appendChild(li)})}
function cmp(v,n){var r=D.diff(v.text,txt.value,{mode:'word'}),dv=$('#dv');dv.textContent='';$('#dvbox').hidden=false;$('#dvl').textContent=K.t('cmp_l',{n:n});
 if(!r.ok){dv.textContent=K.t('er_big');return}
 if(!r.stat.changed){dv.textContent=K.t('same');return}
 r.ops.forEach(function(x){var e=document.createElement(x.t==='+'?'ins':x.t==='-'?'del':'span');e.textContent=x.s;dv.appendChild(e)})}
function open(id){var it=item(id);if(!it)return;cur=id;var last=it.versions[it.versions.length-1];ttl.value=it.title;tg.value=it.tags.join(', ');txt.value=last.text;note.value='';drawList();drawVers();upd();$('#savel').textContent=K.t('save_v');say('')}
function upd(){var n=K.estimate(txt.value);$('#tk').textContent=K.t('tk',{c:K.num(Array.from(txt.value).length),t:K.num(n)});$('#cpy').disabled=!txt.value}
function fresh(){cur=null;ttl.value=tg.value=txt.value=note.value='';$('#savel').textContent=K.t('save_new');drawList();drawVers();upd();say('')}
$('#sv').addEventListener('click',function(){var r=S.save(db,cur,{title:ttl.value,tags:tg.value,text:txt.value,note:note.value},Date.now());
 if(r.error){say(K.t(r.error==='full'?'er_full':'er_empty'),true);if(r.error==='empty')txt.focus();return}
 cur=r.id;put();drawTags();drawList();drawVers();$('#savel').textContent=K.t('save_v');note.value='';say(r.changed?K.t('saved',{n:r.n}):K.t('same_text'))});
$('#new').addEventListener('click',function(){fresh();txt.focus()});
$('#cpy').addEventListener('click',function(){if(txt.value)K.copy(txt.value,this)});
txt.addEventListener('input',K.debounce(upd,150));
$('#q').addEventListener('input',K.debounce(drawList,120));
var armed=null;
$('#del').addEventListener('click',function(){var b=this;if(!cur)return;if(armed!==cur){armed=cur;b.textContent=K.t('del_sure');setTimeout(function(){armed=null;b.textContent=K.t('del')},4000);return}
 S.remove(db,cur);armed=null;b.textContent=K.t('del');put();fresh();drawTags();drawList();say(K.t('deleted'))});
$('#exp').addEventListener('click',function(){if(!db.items.length){say(K.t('er_none'),true);return}K.download('prompt-library.json',S.exportText(db),'application/json')});
$('#imp').addEventListener('change',function(){var f=this.files&&this.files[0],inp=this;if(!f)return;
 if(f.size>S.LIM.file){say(K.t('er_import'),true);inp.value='';return}
 var rd=new FileReader();rd.onload=function(){var d=S.parse(String(rd.result));inp.value='';if(!d||!d.items.length){say(K.t('er_import'),true);return}
  var m=S.merge(db,d);put();drawTags();drawList();if(cur)drawVers();say(K.t('imported',{a:m.added,v:m.versions}))};rd.onerror=function(){say(K.t('er_import'),true)};rd.readAsText(f)});
load();if(!persist)$('#nostore').hidden=false;drawTags();drawList();upd();
})();
