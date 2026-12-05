/* Name Picker: pick names, make groups (with keep-apart pairs), shuffle an order, fill a seating grid. Randomness from
   crypto.getRandomValues with rejection sampling. Nothing is uploaded; names are stored only when Save list is pressed.
   Pure part first (Node unit tests). */
(function(G){
var N={};N.MAX=2000;
/* uniform integer in [0,n): values above the last full multiple of n are thrown away, so there is no modulo bias */
N.randInt=function(n,fill){if(!(n>=1&&n<=4294967296&&Math.floor(n)===n))throw new RangeError('n');
 var a=new Uint32Array(1),lim=4294967296-4294967296%n;do{fill(a)}while(a[0]>=lim);return a[0]%n};
N.shuffle=function(list,fill){var a=list.slice(),i,j,t;for(i=a.length-1;i>0;i--){j=N.randInt(i+1,fill);t=a[i];a[i]=a[j];a[j]=t}return a};
function range(n){for(var a=[],i=0;i<n;i++)a.push(i);return a}
function clean(s){return String(s).replace(/[\u0000-\u001f\u007f﻿]+/g,' ').trim()}
N.names=function(text){return String(text).split(/\r\n|\r|\n/).map(clean).filter(Boolean)};
N.delimiter=function(text){var first=String(text).split(/\r|\n/)[0].replace(/"[^"]*"/g,''),best=',',n=0;[',',';','\t'].forEach(function(d){var c=first.split(d).length-1;if(c>n){n=c;best=d}});return best};
/* RFC 4180 style: quoted fields, doubled quotes, line breaks inside quotes */
N.parseCsv=function(text,d){text=String(text).replace(/^﻿/,'');d=d||N.delimiter(text);var rows=[],row=[],f='',q=false,i,c;
 for(i=0;i<text.length;i++){c=text[i];
  if(q){if(c==='"'){if(text[i+1]==='"'){f+='"';i++}else q=false}else f+=c}
  else if(c==='"'&&f==='')q=true;
  else if(c===d){row.push(f);f=''}
  else if(c==='\n'||c==='\r'){if(c==='\r'&&text[i+1]==='\n')i++;row.push(f);rows.push(row);row=[];f=''}
  else f+=c}
 if(f!==''||row.length){row.push(f);rows.push(row)}
 return rows.filter(function(r){return r.some(function(x){return x.trim()!==''})})};
N.column=function(rows,col,header){return rows.slice(header?1:0).map(function(r){return clean(r[col]==null?'':r[col])}).filter(Boolean)};
N.looksHeader=function(row){return row.some(function(x){return /^(full ?name|name|student|first ?name|họ và tên|họ tên|tên|nombre|nom|nome|имя|名前|氏名|이름)$/i.test(x.trim())})};
function key(s){return String(s).normalize('NFC').trim().toLowerCase()}
/* one pair per line: "A | B", or "A; B", or "A, B". A name written twice in the list means every entry with that name. */
N.parsePairs=function(text,names){var by=new Map(),edges=[],seen={},unknown=[],bad=[];
 names.forEach(function(n,i){var k=key(n);if(!by.has(k))by.set(k,[]);by.get(k).push(i)});
 N.names(text).forEach(function(line){var d=['|',';',','].filter(function(x){return line.indexOf(x)>-1})[0],p=d?line.split(d).map(function(x){return x.trim()}).filter(Boolean):[];
  if(p.length!==2||key(p[0])===key(p[1])){bad.push(line);return}
  var a=by.get(key(p[0])),b=by.get(key(p[1]));if(!a)unknown.push(p[0]);if(!b)unknown.push(p[1]);if(!a||!b)return;
  a.forEach(function(i){b.forEach(function(j){var k=Math.min(i,j)+':'+Math.max(i,j);if(!seen[k]){seen[k]=1;edges.push([i,j])}})})});
 return {edges:edges,unknown:unknown,bad:bad}};
/* balanced sizes: by number of groups, or by largest group size; sizes never differ by more than one */
N.sizes=function(n,mode,v){v=Math.floor(v);if(!(n>0&&v>0))return null;var g=mode==='size'?Math.ceil(n/v):v;if(g>n)return null;
 var base=Math.floor(n/g),extra=n%g;return range(g).map(function(i){return base+(i<extra?1:0)})};
/* {status:'ok',groups} | {status:'impossible',clique?} (proved) | {status:'unknown'} (search limit reached, nothing proved) */
N.group=function(n,sizes,edges,fill,limit){
 var g=sizes.length,adj=range(n).map(function(){return new Set()}),t,order,at,groups,ok,where;
 edges.forEach(function(e){adj[e[0]].add(e[1]);adj[e[1]].add(e[0])});
 function cut(o){var p=0;return sizes.map(function(s){var r=o.slice(p,p+s);p+=s;return r})}
 function done(gr){return {status:'ok',groups:N.shuffle(gr.map(function(x){return N.shuffle(x,fill)}),fill)}}
 /* first: plain shuffles, keeping the first that respects every pair (each valid arrangement equally likely) */
 for(t=0;t<300;t++){order=N.shuffle(range(n),fill);where=[];cut(order).forEach(function(x,i){x.forEach(function(v){where[v]=i})});
  ok=edges.every(function(e){return where[e[0]]!==where[e[1]]});if(ok)return done(cut(order))}
 var V=N.shuffle(range(n).filter(function(i){return adj[i].size}),fill).sort(function(a,b){return adj[b].size-adj[a].size});
 /* people who must all be apart, more of them than there are groups: impossible, and we can name them */
 for(t=0;t<V.length;t++){var cl=[V[t]];V.forEach(function(v){if(cl.every(function(c){return adj[c].has(v)}))cl.push(v)});if(cl.length>g)return {status:'impossible',clique:cl}}
 var count=sizes.map(function(){return 0}),nodes=0,max=limit||200000,stop=false;at=new Array(n).fill(-1);
 function options(v){var used=new Set();adj[v].forEach(function(u){if(at[u]>-1)used.add(at[u])});var emptySizes={},o=[];
  N.shuffle(range(g),fill).forEach(function(i){if(used.has(i)||count[i]>=sizes[i])return;if(!count[i]){if(emptySizes[sizes[i]])return;emptySizes[sizes[i]]=1}o.push(i)});return o}
 function solve(left){if(!left)return true;if(++nodes>max){stop=true;return false}
  var best=-1,bo=null,i,v,o;for(i=0;i<V.length;i++){v=V[i];if(at[v]>-1)continue;o=options(v);if(!bo||o.length<bo.length){best=v;bo=o;if(o.length<2)break}}
  for(i=0;i<bo.length&&!stop;i++){at[best]=bo[i];count[bo[i]]++;if(solve(left-1))return true;at[best]=-1;count[bo[i]]--}
  return false}
 if(!solve(V.length))return {status:stop?'unknown':'impossible'};
 groups=sizes.map(function(){return []});V.forEach(function(v){groups[at[v]].push(v)});
 var rest=N.shuffle(range(n).filter(function(i){return !adj[i].size}),fill);
 groups.forEach(function(x,i){while(x.length<sizes[i])x.push(rest.pop())});
 return done(groups)};
/* pool: entry numbers that may be drawn. Without repeats the result is never longer than the pool. */
N.pick=function(pool,k,repeats,fill){if(!pool.length)return [];if(repeats){return range(k).map(function(){return pool[N.randInt(pool.length,fill)]})}return N.shuffle(pool,fill).slice(0,k)};
N.seats=function(list,cols){var rows=[],i;for(i=0;i<list.length;i+=cols){var r=list.slice(i,i+cols);while(r.length<cols)r.push('');rows.push(r)}return rows};
/* spreadsheet formula guard: a leading apostrophe makes the cell plain text */
N.cell=function(v){var s=String(v);if(/^\s*[=+\-@＝＋－＠]/.test(s)||/^[\t\r\n]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
N.toCsv=function(rows){return '﻿'+rows.map(function(r){return r.map(N.cell).join(',')}).join('\r\n')+'\r\n'};
/* result: {type:'pick'|'order'|'groups'|'seats', title, items:[names] | groups:[{title,names}] | rows:[[names]]} ; h = column headings */
N.table=function(r,h){var t;
 if(r.type==='groups'){t=[[h.group,h.name]];r.groups.forEach(function(g){g.names.forEach(function(n){t.push([g.title,n])})})}
 else if(r.type==='seats'){t=[[h.row,h.seat,h.name]];r.rows.forEach(function(row,i){row.forEach(function(n,j){if(n!=='')t.push([i+1,j+1,n])})})}
 else{t=[[h.num,h.name]];r.items.forEach(function(n,i){t.push([i+1,n])})}
 return t};
N.toTxt=function(r){var L=[r.title,''];
 if(r.type==='groups')r.groups.forEach(function(g){L.push(g.title);g.names.forEach(function(n){L.push('- '+n)});L.push('')});
 else if(r.type==='seats')r.rows.forEach(function(row,i){L.push((i+1)+': '+row.map(function(n){return n===''?'—':n}).join(' | '))});
 else r.items.forEach(function(n,i){L.push((i+1)+'. '+n)});
 return L.join('\n').replace(/\n+$/,'')+'\n'};
if(typeof module!=='undefined'&&module.exports){module.exports.NamePicker=N;return}
G.NamePicker=N;

var K=AppKit,$=K.$,names=$('#names'),file=$('#file'),mode=$('#mode'),msg=$('#msg'),out=$('#out'),count=$('#count'),pairs=$('#pairs'),
 go=$('#go'),reset=$('#reset'),stage=$('#stage'),stageBody=$('#stageBody'),csvRows=null,sample=false,picked=new Set(),result=null,timer=0,
 LS='apps:np:lists',SET='apps:np:set',EX=K.t('ex_names').split(',');
var C=G.crypto||G.msCrypto,rnd=C&&C.getRandomValues?function(a){C.getRandomValues(a)}:null;
function say(t,bad){msg.textContent=t||'';msg.setAttribute('data-bad',bad?'1':'0')}
if(!rnd){$('#unsup').hidden=false;$('#unsup').textContent=K.t('no_crypto');go.disabled=true}
function load(k){try{var o=JSON.parse(localStorage.getItem(k)||'{}');return o&&typeof o==='object'&&!Array.isArray(o)?o:{}}catch(e){return {}}}
function el(tag,text,cls){var e=document.createElement(tag);if(text!=null)e.textContent=text;if(cls)e.className=cls;return e}
/* --- settings (never names) --- */
var FIELDS=['mode','howmany','repeats','gby','gval','cols'];
(function(){var s=load(SET);FIELDS.forEach(function(id){var e=$('#'+id);if(s[id]==null)return;if(e.type==='checkbox')e.checked=!!s[id];else{var old=e.value;e.value=s[id];if(e.value==='')e.value=old}})})();
function saveSettings(){var s={};FIELDS.forEach(function(id){var e=$('#'+id);s[id]=e.type==='checkbox'?e.checked:e.value});try{localStorage.setItem(SET,JSON.stringify(s))}catch(e){}}
function panels(){['pick','groups','order','seats'].forEach(function(m){$('#o_'+m).hidden=mode.value!==m});reset.hidden=mode.value!=='pick'||$('#repeats').checked;var t=K.t('go_'+mode.value);if(go.textContent!==t)go.textContent=t}
function clearResult(){clearTimeout(timer);result=null;out.textContent='';out.removeAttribute('data-done');go.disabled=!rnd;['#txtb','#csvb','#pngb','#full'].forEach(function(s){$(s).disabled=true})}
function listChanged(){var l=N.names(names.value),u=new Set(l.map(function(x){return x.normalize('NFC').toLowerCase()}));picked.clear();clearResult();say('');
 count.textContent=l.length?K.t('n_names',{n:l.length})+(u.size<l.length?' · '+K.t('dupes',{n:l.length-u.size}):''):K.t('empty')}
names.addEventListener('input',function(){csvRows=null;$('#csvopt').hidden=true;listChanged()});
pairs.addEventListener('input',function(){clearResult();say('')});
FIELDS.forEach(function(id){$('#'+id).addEventListener('change',function(){saveSettings();panels();clearResult();say('')})});
/* --- import --- */
function applyColumn(){var l=N.column(csvRows,+$('#col').value,$('#head').checked);names.value=l.slice(0,N.MAX).join('\n');listChanged();if(l.length>N.MAX)say(K.t('too_many',{n:N.MAX}),true)}
$('#col').addEventListener('change',applyColumn);$('#head').addEventListener('change',applyColumn);
function decode(buf){var b=new Uint8Array(buf);if(b[0]===0x50&&b[1]===0x4b)throw new Error('zip');
 var enc=b[0]===0xff&&b[1]===0xfe?'utf-16le':b[0]===0xfe&&b[1]===0xff?'utf-16be':'utf-8';var t=new TextDecoder(enc,{fatal:true}).decode(b);if(t.indexOf('\u0000')>-1)throw new Error('binary');return t}
function importFile(f){say(K.t('reading'));if(f.size>1e6){say(K.t('too_big'),true);return}
 var r=new FileReader();r.onerror=function(){say(K.t('bad_file'),true)};
 r.onload=function(){var t;try{t=decode(r.result)}catch(e){say(K.t('bad_file'),true);return}
  var isCsv=/\.(csv|tsv)$/i.test(f.name)||/csv|tab-separated/.test(f.type),rows=isCsv?N.parseCsv(t):null,l=isCsv?[]:N.names(t);
  if(!(isCsv?rows.length:l.length)){say(K.t('file_empty'),true);return}
  if(isCsv){csvRows=rows;var head=N.looksHeader(rows[0]),width=Math.max.apply(null,rows.slice(0,50).map(function(x){return x.length})),sel=$('#col');sel.textContent='';
   for(var i=0;i<width;i++){var o=el('option',(i+1)+(rows[0][i]?' · '+rows[0][i].trim().slice(0,30):''));o.value=i;sel.appendChild(o)}
   var named=head?rows[0].map(function(x){return N.looksHeader([x])}).indexOf(true):0;sel.value=Math.max(0,named);$('#head').checked=head;$('#csvopt').hidden=false;applyColumn()}
  else{csvRows=null;$('#csvopt').hidden=true;names.value=l.slice(0,N.MAX).join('\n');listChanged();if(l.length>N.MAX)say(K.t('too_many',{n:N.MAX}),true)}
  if(sample){sample=false;pairs.value=EX[0]+' | '+EX[1]+'\n'+EX[2]+' | '+EX[3];$('#pairbox').open=true;mode.value='groups';$('#gby').value='count';$('#gval').value=3;panels();run()}};
 r.readAsArrayBuffer(f)}
file.addEventListener('change',function(){var f=file.files[0];if(f)importFile(f);file.value=''});
K.sample('file',function(){sample=true;return new File(['name\r\n'+EX.join('\r\n')+'\r\n'],'example-names.csv',{type:'text/csv'})});
/* --- run --- */
function show(r){result=r;out.textContent='';out.appendChild(el('h3',r.title));
 if(r.type==='groups'){var w=el('div',null,'npg');r.groups.forEach(function(g){var c=el('section',null,'npc'),u=el('ul');c.appendChild(el('h4',g.title));g.names.forEach(function(n){u.appendChild(el('li',n))});c.appendChild(u);w.appendChild(c)});out.appendChild(w)}
 else if(r.type==='seats'){out.appendChild(el('p',K.t('front'),'npfront'));var s=el('div',null,'scroll'),t=el('table',null,'npseats'),b=el('tbody');r.rows.forEach(function(row){var tr=el('tr');row.forEach(function(n){tr.appendChild(el('td',n===''?'—':n))});b.appendChild(tr)});t.appendChild(b);s.appendChild(t);out.appendChild(s)}
 else{var l=el(r.type==='pick'?'ul':'ol',null,r.type==='pick'?'nppick':'nporder');r.items.forEach(function(n){l.appendChild(el('li',n))});out.appendChild(l)}
 out.setAttribute('data-done',r.type);['#txtb','#csvb','#pngb','#full'].forEach(function(s){$(s).disabled=false})}
function reduced(){return !!(G.matchMedia&&G.matchMedia('(prefers-reduced-motion: reduce)').matches)}
/* the draw is already decided; the short roll is only decoration and is skipped with reduced motion */
function reveal(r,list){if(reduced()){show(r);return}clearResult();go.disabled=true;var i=0,p=el('p',null,'nproll');p.setAttribute('aria-hidden','true');out.appendChild(p);
 (function step(){if(i++<10){p.textContent=list[Math.floor(Math.random()*list.length)];timer=setTimeout(step,70)}else{go.disabled=false;show(r)}})()}
function num(id){var v=Number($('#'+id).value);return v>=1&&Math.floor(v)===v?v:0}
function run(){if(!rnd)return;var list=N.names(names.value),n=list.length,m=mode.value;clearResult();say('');
 if(!n){say(K.t('empty'),true);names.focus();return}if(n>N.MAX){say(K.t('too_many',{n:N.MAX}),true);return}
 var at=function(i){return list[i]},all=list.map(function(x,i){return i});
 if(m==='pick'){var k=num('howmany'),rep=$('#repeats').checked;if(!k||k>N.MAX){say(K.t('bad_num'),true);return}
  var pool=rep?all:all.filter(function(i){return !picked.has(i)});if(!pool.length){say(K.t('all_picked'),true);return}
  var got=N.pick(pool,k,rep,rnd);if(!rep){got.forEach(function(i){picked.add(i)});say(K.t('left',{n:n-picked.size}))}
  reveal({type:'pick',title:K.t('t_pick'),items:got.map(at)},list)}
 else if(m==='order')show({type:'order',title:K.t('t_order'),items:N.shuffle(list,rnd)});
 else if(m==='seats'){var cols=num('cols');if(!cols||cols>12){say(K.t('bad_num'),true);return}show({type:'seats',title:K.t('t_seats'),rows:N.seats(N.shuffle(list,rnd),cols)})}
 else{var by=$('#gby').value,val=num('gval'),sizes=N.sizes(n,by,val);if(!sizes){say(K.t(val?'too_many_groups':'bad_num'),true);return}
  var P=N.parsePairs(pairs.value,list);
  if(P.bad.length){say(K.t('bad_pair',{s:P.bad[0]}),true);return}if(P.unknown.length){say(K.t('unknown_name',{s:P.unknown.slice(0,5).join(', ')}),true);return}
  var g=N.group(n,sizes,P.edges,rnd);
  if(g.status==='impossible'){say(g.clique?K.t('impossible_clique',{s:g.clique.map(at).join(', '),n:sizes.length}):K.t('impossible'),true);return}
  if(g.status!=='ok'){say(K.t('gave_up'),true);return}
  show({type:'groups',title:K.t('t_groups'),groups:g.groups.map(function(x,i){return {title:K.t('group_n',{n:i+1}),names:x.map(at)}})});
  if(P.edges.length)say(K.t('pairs_ok'))}}
go.addEventListener('click',run);
reset.addEventListener('click',function(){picked.clear();clearResult();say(K.t('reset_done'))});
$('#clear').addEventListener('click',function(){names.value='';pairs.value='';csvRows=null;$('#csvopt').hidden=true;listChanged();names.focus()});
/* --- export --- */
function head(){return {group:K.t('h_group'),name:K.t('h_name'),row:K.t('h_row'),seat:K.t('h_seat'),num:'#'}}
function fname(ext){return 'names-'+result.type+'.'+ext}
$('#txtb').addEventListener('click',function(){if(result)K.download(fname('txt'),N.toTxt(result))});
$('#csvb').addEventListener('click',function(){if(result)K.download(fname('csv'),N.toCsv(N.table(result,head())),'text/csv;charset=utf-8')});
/* PNG: a plain white sheet. Long results flow into more columns; the scale drops to stay under about 16 million pixels. */
function draw(r){var lines=[];
 if(r.type==='groups')r.groups.forEach(function(g){lines.push([g.title,1]);g.names.forEach(function(n){lines.push([n,0])});lines.push(['',0])});
 else if(r.type!=='seats')r.items.forEach(function(n,i){lines.push([(i+1)+'. '+n,0])});
 var cw,rh,cols,rows;if(r.type==='seats'){cols=r.rows[0].length;rows=r.rows.length;cw=220;rh=64}else{cw=360;rh=34;cols=Math.max(1,Math.min(10,Math.ceil(lines.length/30)));rows=Math.ceil(lines.length/cols)}
 var W=Math.max(720,cols*cw+80),H=rows*rh+(r.type==='seats'?180:140),k=Math.min(2,Math.sqrt(16e6/(W*H)),8000/W,8000/H),c=document.createElement('canvas');c.width=Math.floor(W*k);c.height=Math.floor(H*k);
 var x=c.getContext('2d'),rtl=document.documentElement.dir==='rtl',F='system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif';x.scale(k,k);x.fillStyle='#fff';x.fillRect(0,0,W,H);x.fillStyle='#0f172a';x.textBaseline='middle';x.direction=rtl?'rtl':'ltr';x.textAlign='center';
 x.font='700 30px '+F;x.fillText(r.title,W/2,48,W-60);
 if(r.type==='seats'){x.font='600 18px '+F;x.fillText(K.t('front'),W/2,96,W-60);var left=(W-cols*cw)/2;x.strokeStyle='#94a3b8';x.font='500 22px '+F;
  r.rows.forEach(function(row,i){row.forEach(function(n,j){var X=left+(rtl?cols-1-j:j)*cw,Y=124+i*rh;x.strokeRect(X+6,Y+6,cw-12,rh-12);x.fillText(n===''?'—':n,X+cw/2,Y+rh/2,cw-24)})})}
 else{x.textAlign=rtl?'right':'left';lines.forEach(function(l,i){var col=Math.floor(i/rows),X=40+(rtl?cols-1-col:col)*((W-80)/cols);x.font=(l[1]?'700 ':'400 ')+'22px '+F;x.fillText(l[0],rtl?X+(W-80)/cols-10:X,110+(i%rows)*rh,(W-80)/cols-20)})}
 return c}
$('#pngb').addEventListener('click',function(){if(!result)return;var name=fname('png');draw(result).toBlob(function(b){if(!b){say(K.t('png_fail'),true);return}K.download(name,b,'image/png')},'image/png')});
/* --- presentation: fills the window; asks for real full screen only where the browser offers it --- */
var back=null,fsReq=stage.requestFullscreen||stage.webkitRequestFullscreen;
function fsEl(){return document.fullscreenElement||document.webkitFullscreenElement}
function close(){if(stage.hidden)return;stage.hidden=true;document.documentElement.style.overflow='';if(fsEl()===stage){var x=document.exitFullscreen||document.webkitExitFullscreen;try{var p=x.call(document);if(p&&p.catch)p.catch(function(){})}catch(e){}}if(back)back.focus()}
$('#full').addEventListener('click',function(){if(!result)return;back=this;stageBody.textContent='';Array.prototype.forEach.call(out.childNodes,function(c){stageBody.appendChild(c.cloneNode(true))});
 stage.hidden=false;document.documentElement.style.overflow='hidden';$('#stageClose').focus();var note=$('#stageNote');note.textContent='';
 function no(){note.textContent=K.t('no_fs')}
 if(!fsReq){no();return}try{var p=fsReq.call(stage);if(p&&p.catch)p.catch(no)}catch(e){no()}});
$('#stageClose').addEventListener('click',close);
stage.addEventListener('keydown',function(e){e.stopPropagation();if(e.key==='Escape')close();else if(e.key==='Tab'){e.preventDefault();$('#stageClose').focus()}});
['fullscreenchange','webkitfullscreenchange'].forEach(function(t){var was=false;document.addEventListener(t,function(){if(fsEl()===stage){was=true;if(stage.hidden){var x=document.exitFullscreen||document.webkitExitFullscreen;try{var p=x.call(document);if(p&&p.catch)p.catch(function(){})}catch(e){}}}else if(was){was=false;close()}})});
/* --- saved lists (only on request) --- */
var saved=$('#saved'),lname=$('#lname');
function paintSaved(sel){var o=load(LS),k=Object.keys(o).sort();saved.textContent='';var f=el('option',K.t(k.length?'saved_pick':'saved_none'));f.value='';saved.appendChild(f);k.forEach(function(n){var op=el('option',n);op.value=n;saved.appendChild(op)});saved.value=sel||'';$('#del').disabled=!saved.value;$('#wipe').disabled=!k.length}
function store(o){try{if(Object.keys(o).length)localStorage.setItem(LS,JSON.stringify(o));else localStorage.removeItem(LS);return true}catch(e){say(K.t('no_store'),true);return false}}
$('#save').addEventListener('click',function(){var n=lname.value.trim();if(!n){say(K.t('need_lname'),true);lname.focus();return}if(!N.names(names.value).length){say(K.t('empty'),true);return}
 var o=load(LS);Object.defineProperty(o,n,{value:{names:names.value,pairs:pairs.value},enumerable:true,writable:true,configurable:true});if(store(o)){paintSaved(n);say(K.t('saved_ok'))}});
saved.addEventListener('change',function(){var o=load(LS),r=saved.value&&Object.prototype.hasOwnProperty.call(o,saved.value)?o[saved.value]:null;$('#del').disabled=!r;if(!r)return;names.value=String(r.names||'');pairs.value=String(r.pairs||'');lname.value=saved.value;csvRows=null;$('#csvopt').hidden=true;listChanged()});
$('#del').addEventListener('click',function(){var o=load(LS);delete o[saved.value];if(store(o)){paintSaved();say(K.t('deleted'))}});
$('#wipe').addEventListener('click',function(){if(G.confirm(K.t('wipe_ask'))&&store({})){paintSaved();say(K.t('deleted'))}});
paintSaved();panels();listChanged();
})(typeof window!=='undefined'?window:this);
