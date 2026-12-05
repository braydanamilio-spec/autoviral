(function(){
/* ---- pure part: model, document layout, DOCX (OOXML in a stored zip). Tested by tests/test_worksheet-maker.cjs ---- */
var TYPES=['short','mc','tf','match','blank'];
function str(v,max){return typeof v==='string'?v.slice(0,max||5000):typeof v==='number'&&isFinite(v)?String(v):''}
function int(v,lo,hi,d){var n=parseInt(v,10);return isNaN(n)?d:Math.min(hi,Math.max(lo,n))}
function blank(){return {v:1,tool:'worksheet-maker',title:'',subject:'',grade:'',teacher:'',date:'',instructions:'',paper:'a4',key:'',tab:'lesson',
 lesson:{objectives:'',materials:'',steps:[],assessment:'',homework:''},blocks:[]}}
function block(b){b=b||{};var t=TYPES.indexOf(b.type)>-1?b.type:'short';return {type:t,q:str(b.q),lines:int(b.lines,1,12,3),options:str(b.options),correct:int(b.correct,0,26,0),
 tf:b.tf==='true'||b.tf==='false'?b.tf:'',pairs:str(b.pairs),answer:str(b.answer)}}
function step(s){s=s||{};return {min:s.min===''||s.min==null?'':int(s.min,0,999,0),text:str(s.text)}}
/* accepts anything parsed from JSON; throws when it is not a draft of this tool */
function normalize(o){
 if(!o||typeof o!=='object'||o.tool!=='worksheet-maker'||o.v!==1)throw new Error('format');
 var s=blank(),l=o.lesson||{};['title','subject','grade','teacher','date','instructions'].forEach(function(k){s[k]=str(o[k])});
 s.paper=o.paper==='letter'?'letter':'a4';s.key=o.key==='page'?'page':'';s.tab=o.tab==='sheet'?'sheet':'lesson';
 ['objectives','materials','assessment','homework'].forEach(function(k){s.lesson[k]=str(l[k])});
 s.lesson.steps=(Array.isArray(l.steps)?l.steps:[]).slice(0,50).map(step);
 s.blocks=(Array.isArray(o.blocks)?o.blocks:[]).slice(0,100).map(block);
 return s}
function isEmpty(s){var l=s.lesson;return !(s.title||s.subject||s.grade||s.teacher||s.date||s.instructions||l.objectives||l.materials||l.assessment||l.homework||l.steps.length||s.blocks.length)}
function move(a,i,d){var j=i+d;if(j<0||j>=a.length)return a;var x=a[i];a[i]=a[j];a[j]=x;return a}
function dup(a,i){a.splice(i+1,0,JSON.parse(JSON.stringify(a[i])));return a}
function lines(t){return String(t||'').split(/\r?\n/).map(function(x){return x.trim()}).filter(Boolean)}
function letter(i){return i<26?String.fromCharCode(65+i):letter(Math.floor(i/26)-1)+letter(i%26)}
function pairs(t){return lines(t).map(function(l){var m=l.match(/^(.*?)[=＝](.*)$/);return m?[m[1].trim(),m[2].trim()]:[l,'']})}
/* stable order for the right-hand column: same input gives the same sheet and key; never the original order when it can differ */
function order(list){var h=2166136261,s=list.join('\u0001'),i;for(i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619)>>>0;
 var o=list.map(function(_,k){return k});for(i=o.length-1;i>0;i--){h=(Math.imul(h,1664525)+1013904223)>>>0;var j=(h>>>16)%(i+1),x=o[i];o[i]=o[j];o[j]=x}
 if(o.length>1&&o.every(function(v,k){return v===k}))o.push(o.shift());return o}
var GAP=/\[([^\[\]\n]+)\]|［([^［］\n]+)］/g;
function gaps(q){var a=[];String(q).replace(GAP,function(m,x,y){a.push((x||y).trim());return m});return {text:String(q).replace(GAP,'__________'),answers:a}}
function total(steps){return steps.reduce(function(a,s){return a+(+s.min||0)},0)}

/* layout: one list of items used by the preview, the print view and the DOCX file.
   what: 'lesson' | 'sheet' | 'key'. L: labels in the page language. */
function build(s,what,L){
 var out=[],P=function(t,o){out.push(Object.assign({t:'p',text:t},o))},H=function(t){out.push({t:'h',text:t})};
 function meta(names){var m=names.filter(function(k){return s[k]}).map(function(k){return L[k]+': '+s[k]});if(m.length)P(m.join('   '))}
 function answers(brk){
  out.push({t:'title',text:(s.title?s.title+' – ':'')+L.key,brk:brk});
  s.blocks.forEach(function(b,i){var n=(i+1)+'. ',a='';
   if(b.type==='short')a=b.answer;
   else if(b.type==='mc'){var o=lines(b.options)[b.correct-1];a=o?letter(b.correct-1)+'. '+o:''}
   else if(b.type==='tf')a=b.tf?L[b.tf]:'';
   else if(b.type==='match'){var p=pairs(b.pairs),r=order(p.map(function(x){return x[1]}));a=p.map(function(_,k){return (k+1)+' → '+letter(r.indexOf(k))}).join(',  ')}
   else a=gaps(b.q).answers.join(', ');
   P(n+(a||'—'))})}
 if(what==='key'){answers(false);return out}
 out.push({t:'title',text:s.title||L[what==='lesson'?'plan':'sheet']});
 if(what==='lesson'){
  var l=s.lesson;meta(['subject','grade','teacher','date']);
  var sec=function(h,text,bul){if(!text.trim())return;H(h);if(bul)lines(text).forEach(function(x){P('• '+x,{ind:1})});else P(text.trim())};
  sec(L.objectives,l.objectives,true);sec(L.materials,l.materials,true);
  if(l.steps.length){H(L.steps);var at=0;
   var rows=l.steps.map(function(x){var from=at;at+=+x.min||0;return [x.min===''?'':from+'–'+at,x.min===''?'':String(x.min),x.text]});
   out.push({t:'table',head:[L.time,L.min,L.activity],w:[18,14,68],rows:rows});P(L.total+': '+at)}
  sec(L.assessment,l.assessment);sec(L.homework,l.homework);
  return out}
 P(L.name+': ______________________     '+L.date+': '+(s.date||'______________'));
 meta(['subject','grade','teacher']);
 if(s.instructions.trim())P(s.instructions.trim());
 s.blocks.forEach(function(b,i){var n=(i+1)+'. ';
  if(b.type==='blank'){P(n+gaps(b.q).text,{keep:1,gap:1});return}
  P(n+b.q,{keep:1,gap:1});
  if(b.type==='short')for(var k=0;k<b.lines;k++)out.push({t:'line'});
  else if(b.type==='mc')lines(b.options).forEach(function(o,k){P('☐ '+letter(k)+'. '+o,{ind:1})});
  else if(b.type==='tf')P('☐ '+L['true']+'        ☐ '+L['false'],{ind:1});
  else{var p=pairs(b.pairs),r=order(p.map(function(x){return x[1]}));
   if(p.length)out.push({t:'table',w:[50,50],rows:p.map(function(x,k){return [(k+1)+'. '+x[0]+'   ____',letter(k)+'. '+p[r[k]][1]]})})}});
 if(s.key==='page'&&s.blocks.length)answers(true);
 return out}

function clean(s){return String(s).replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F￾￿]/g,'').replace(/[\uD800-\uDBFF][\uDC00-\uDFFF]|[\uD800-\uDFFF]/g,function(m){return m.length===2?m:''})}
function esc(s){return clean(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;')}
var RTLCH=/[֐-ࣿיִ-﷿ﹰ-ﻼ]/,LTRCH=/[A-Za-zÀ-ɏͰ-ԯऀ-๿぀-ヿ㐀-鿿가-힯]/;
/* direction of the document: first strong character of what the user typed, else the page's */
function dirOf(s,page){var t=[s.title,s.subject,s.instructions,s.lesson.objectives,s.blocks.map(function(b){return b.q}).join(' ')].join(' ');
 for(var i=0;i<t.length;i++){if(RTLCH.test(t[i]))return 'rtl';if(LTRCH.test(t[i]))return 'ltr'}return page==='rtl'?'rtl':'ltr'}

function html(items,rtl){var d=rtl?'rtl':'ltr';return items.map(function(x){
 if(x.t==='title')return '<h2 dir="'+d+'"'+(x.brk?' class="brk"':'')+'>'+esc(x.text)+'</h2>';
 if(x.t==='h')return '<h3 dir="'+d+'">'+esc(x.text)+'</h3>';
 if(x.t==='line')return '<div class="wl"></div>';
 if(x.t==='p')return '<p dir="'+d+'"'+(x.ind?' class="in"':'')+'>'+esc(x.text)+'</p>';
 var tr=function(r,tag){return '<tr>'+r.map(function(c){return '<'+tag+'>'+esc(c)+'</'+tag+'>'}).join('')+'</tr>'};
 return '<table dir="'+d+'"><colgroup>'+x.w.map(function(w){return '<col style="width:'+w+'%">'}).join('')+'</colgroup>'+(x.head?'<thead>'+tr(x.head,'th')+'</thead>':'')+'<tbody>'+x.rows.map(function(r){return tr(r,'td')}).join('')+'</tbody></table>'}).join('')}

var NS='xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"',XML='<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n';
var PAPER={a4:[11906,16838],letter:[12240,15840]};
function run(text,rtl,bold){
 var r=rtl&&(RTLCH.test(text)||!LTRCH.test(text)),pr=(bold?'<w:b/><w:bCs/>':'')+(r?'<w:rtl/>':''),body=clean(text).split(/\r\n|\r|\n/).map(function(l){
  return l.split('\t').map(function(c){return '<w:t xml:space="preserve">'+esc(c)+'</w:t>'}).join('<w:tab/>')}).join('<w:br/>');
 return '<w:r>'+(pr?'<w:rPr>'+pr+'</w:rPr>':'')+body+'</w:r>'}
function para(text,rtl,o){o=o||{};var pr=(o.style?'<w:pStyle w:val="'+o.style+'"/>':'')+(o.keep?'<w:keepNext/>':'')+(o.brk?'<w:pageBreakBefore/>':'')+
 (o.line?'<w:pBdr><w:bottom w:val="single" w:sz="6" w:space="1" w:color="555555"/><w:between w:val="single" w:sz="6" w:space="1" w:color="555555"/></w:pBdr>':'')+
 (rtl?'<w:bidi/>':'')+(o.line?'<w:spacing w:before="240" w:after="0"/>':o.gap?'<w:spacing w:before="200"/>':'')+(o.ind?'<w:ind w:start="480"/>':'');
 return '<w:p>'+(pr?'<w:pPr>'+pr+'</w:pPr>':'')+(text?run(text,rtl,o.bold):'')+'</w:p>'}
function table(x,rtl,width){
 var cols=x.w.map(function(w){return Math.floor(width*w/100)}),b=['top','left','bottom','right','insideH','insideV'].map(function(n){return '<w:'+n+' w:val="single" w:sz="4" w:space="0" w:color="555555"/>'}).join('');
 var row=function(r,head){return '<w:tr><w:trPr><w:cantSplit/>'+(head?'<w:tblHeader/>':'')+'</w:trPr>'+r.map(function(c,i){return '<w:tc><w:tcPr><w:tcW w:w="'+cols[i]+'" w:type="dxa"/></w:tcPr>'+para(c,rtl,{bold:head})+'</w:tc>'}).join('')+'</w:tr>'};
 return '<w:tbl><w:tblPr>'+(rtl?'<w:bidiVisual/>':'')+'<w:tblW w:w="'+width+'" w:type="dxa"/><w:tblBorders>'+b+'</w:tblBorders><w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>'+
  cols.map(function(c){return '<w:gridCol w:w="'+c+'"/>'}).join('')+'</w:tblGrid>'+(x.head?row(x.head,true):'')+x.rows.map(function(r){return row(r)}).join('')+'</w:tbl>'}
var EA={ja:'Yu Gothic',ko:'Malgun Gothic'},CS={th:'Tahoma',hi:'Nirmala UI'};
/* parts of the .docx package */
function parts(items,o){
 var rtl=!!o.rtl,sz=PAPER[o.paper]||PAPER.a4,m=1134,width=sz[0]-2*m,lang=String(o.lang||'en').replace(/[^A-Za-z-]/g,'')||'en';
 var body=items.map(function(x){
  if(x.t==='title')return para(x.text,rtl,{style:'Title',brk:x.brk});
  if(x.t==='h')return para(x.text,rtl,{style:'Heading1'});
  if(x.t==='line')return para('',rtl,{line:1});
  if(x.t==='p')return para(x.text,rtl,x);
  return table(x,rtl,width)+para('',rtl)}).join('');
 var style=function(id,name,size){return '<w:style w:type="paragraph" w:styleId="'+id+'"><w:name w:val="'+name+'"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="200" w:after="120"/></w:pPr><w:rPr><w:b/><w:bCs/><w:sz w:val="'+size+'"/><w:szCs w:val="'+size+'"/></w:rPr></w:style>'};
 var ct='application/vnd.openxmlformats-officedocument.wordprocessingml.',rel='http://schemas.openxmlformats.org/officeDocument/2006/relationships/';
 return [
  ['[Content_Types].xml',XML+'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="'+ct+'document.main+xml"/><Override PartName="/word/styles.xml" ContentType="'+ct+'styles+xml"/></Types>'],
  ['_rels/.rels',XML+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="'+rel+'officeDocument" Target="word/document.xml"/></Relationships>'],
  ['word/_rels/document.xml.rels',XML+'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="'+rel+'styles" Target="styles.xml"/></Relationships>'],
  ['word/styles.xml',XML+'<w:styles '+NS+'><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri" w:eastAsia="'+(EA[lang]||'Calibri')+'" w:cs="'+(CS[lang]||'Arial')+'"/><w:sz w:val="22"/><w:szCs w:val="22"/><w:lang w:val="'+lang+'" w:eastAsia="'+(EA[lang]?lang:'en-US')+'" w:bidi="'+(lang==='ar'||lang==='hi'||lang==='th'?lang:'ar-SA')+'"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="100" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'+style('Title','Title',36)+style('Heading1','heading 1',28)+'</w:styles>'],
  ['word/document.xml',XML+'<w:document '+NS+'><w:body>'+body+'<w:sectPr><w:pgSz w:w="'+sz[0]+'" w:h="'+sz[1]+'"/><w:pgMar w:top="'+m+'" w:right="'+m+'" w:bottom="'+m+'" w:left="'+m+'" w:header="567" w:footer="567" w:gutter="0"/>'+(rtl?'<w:bidi/>':'')+'</w:sectPr></w:body></w:document>']]}
var CRC=(function(){var t=[],n,c,k;for(n=0;n<256;n++){c=n;for(k=0;k<8;k++)c=c&1?0xEDB88320^(c>>>1):c>>>1;t[n]=c>>>0}return t})();
function crc32(b){var c=0xFFFFFFFF,i;for(i=0;i<b.length;i++)c=CRC[(c^b[i])&255]^(c>>>8);return (c^0xFFFFFFFF)>>>0}
/* zip without compression (method 0), UTF-8 names, fixed date 1980-01-01 */
function zip(files){
 var enc=new TextEncoder(),chunks=[],dir=[],off=0;
 function rec(n,fields){var a=new Uint8Array(n),v=new DataView(a.buffer),p=0;fields.forEach(function(f){if(f[0]===4)v.setUint32(p,f[1],true);else v.setUint16(p,f[1],true);p+=f[0]});return a}
 files.forEach(function(f){var name=enc.encode(f[0]),data=enc.encode(f[1]),c=crc32(data),common=[[2,20],[2,0x800],[2,0],[2,0],[2,33],[4,c],[4,data.length],[4,data.length],[2,name.length],[2,0]];
  var h=rec(30,[[4,0x04034b50]].concat(common));chunks.push(h,name,data);
  dir.push(rec(46,[[4,0x02014b50],[2,20]].concat(common,[[2,0],[2,0],[2,0],[4,0],[4,off]])),name);off+=30+name.length+data.length});
 var size=dir.reduce(function(a,x){return a+x.length},0);
 var all=chunks.concat(dir,[rec(22,[[4,0x06054b50],[2,0],[2,0],[2,files.length],[2,files.length],[4,size],[4,off],[2,0]])]);
 var out=new Uint8Array(all.reduce(function(a,x){return a+x.length},0)),p=0;all.forEach(function(x){out.set(x,p);p+=x.length});return out}
function docx(items,o){return zip(parts(items,o))}
function fileName(title,fallback){var n=clean(title).replace(/[\\\/:*?"<>|\u0000-\u001F]+/g,' ').replace(/\s+/g,' ').trim().replace(/^\.+/,'');return Array.from(n).slice(0,60).join('')||fallback}

var Core={blank:blank,block:block,normalize:normalize,isEmpty:isEmpty,move:move,dup:dup,pairs:pairs,order:order,gaps:gaps,letter:letter,total:total,build:build,html:html,dirOf:dirOf,parts:parts,zip:zip,crc32:crc32,docx:docx,fileName:fileName};
if(typeof document==='undefined'){if(typeof module!=='undefined')module.exports.Worksheet=Core;return}

/* ---- page ---- */
var K=AppKit,$=K.$,KEY='worksheet-maker:draft',PKEY='worksheet-maker:paper',msg=$('#msg'),S=blank();
var L={};['plan','sheet','subject','grade','teacher','date','name','objectives','materials','steps','time','min','activity','total','assessment','homework','key','true','false'].forEach(function(k){L[k]=K.t('d_'+k)});
function defaultPaper(){try{var p=localStorage.getItem(PKEY);if(p==='a4'||p==='letter')return p}catch(e){}return /^en-(US|CA)$/i.test(navigator.language||'')?'letter':'a4'}
function fresh(){var s=blank();s.paper=defaultPaper();return s}
S=fresh();
var restored=false;try{var raw=localStorage.getItem(KEY);if(raw){S=normalize(JSON.parse(raw));restored=true}}catch(e){}
var timer=0;
function save(){clearTimeout(timer);timer=0;try{if(isEmpty(S))localStorage.removeItem(KEY);else localStorage.setItem(KEY,JSON.stringify(S));$('#saved').textContent=isEmpty(S)?'':K.t('saved')}catch(e){$('#saved').textContent=K.t('nosave')}}
function changed(){preview();clearTimeout(timer);timer=setTimeout(save,300)}
window.addEventListener('pagehide',function(){if(timer)save()});
function what(){return S.tab}
function hasContent(){var l=S.lesson;return S.tab==='sheet'?S.blocks.length>0:!!(l.objectives||l.materials||l.assessment||l.homework||l.steps.length)}
function docDir(){return dirOf(S,document.documentElement.dir)}
function preview(){
 var ok=hasContent();$('#empty').hidden=ok;$('#prev').hidden=!ok;$('#prev').innerHTML=ok?html(build(S,what(),L),docDir()==='rtl'):'';
 $('#docx').disabled=$('#pdf').disabled=!ok;$('#keyDocx').disabled=!S.blocks.length;$('#json').disabled=isEmpty(S);
 if(typeof window.print!=='function')$('#pdf').disabled=true;
 $('#total').textContent=K.t('d_total')+': '+total(S.lesson.steps)}
function el(tag,attrs,text){var e=document.createElement(tag);for(var k in attrs)e.setAttribute(k,attrs[k]);if(text!=null)e.textContent=text;return e}
function field(box,id,label,tag,obj,prop,attrs){
 box.appendChild(el('label',{'for':id},label));var i=el(tag,Object.assign({id:id,dir:'auto'},attrs||{}));
 if(tag==='select')(attrs.opts||[]).forEach(function(o){i.appendChild(el('option',{value:o[0]},o[1]))});
 i.removeAttribute('opts');i.value=String(obj[prop]);i.addEventListener(tag==='select'?'change':'input',function(){obj[prop]=prop==='lines'||prop==='correct'?int(i.value,prop==='lines'?1:0,prop==='lines'?12:26,prop==='lines'?3:0):prop==='min'?(i.value===''?'':int(i.value,0,999,0)):i.value;changed()});
 box.appendChild(i);return i}
function tools(box,list,i,kind){
 var r=el('div',{'class':'row'});[['up','↑',i===0],['down','↓',i===list.length-1],['dup','⧉',list.length>=(kind==='block'?100:50)],['del','×',false]].forEach(function(a){
  var b=el('button',{type:'button','class':'btn sm','data-a':a[0],'data-i':i,'data-k':kind,'aria-label':K.t('a_'+a[0])+' '+(i+1),title:K.t('a_'+a[0])},a[1]);b.disabled=a[2];r.appendChild(b)});box.appendChild(r)}
function item(host,legend){var f=el('fieldset',{'class':'wsi'});f.appendChild(el('legend',{},legend));host.appendChild(f);return f}
function paintSteps(){var h=$('#steps');h.textContent='';S.lesson.steps.forEach(function(s,i){var f=item(h,K.t('step_n',{n:i+1}));
 field(f,'sm'+i,K.t('d_min'),'input',s,'min',{type:'number',min:0,max:999,inputmode:'numeric'});field(f,'st'+i,K.t('d_activity'),'textarea',s,'text');tools(f,S.lesson.steps,i,'step')});
 $('#addStep').disabled=S.lesson.steps.length>=50}
function paintBlocks(){var h=$('#blocks');h.textContent='';S.blocks.forEach(function(b,i){var f=item(h,(i+1)+'. '+K.t('t_'+b.type));
 field(f,'q'+i,K.t(b.type==='blank'?'f_blankq':'f_q'),'textarea',b,'q');
 if(b.type==='short'){field(f,'n'+i,K.t('f_lines'),'input',b,'lines',{type:'number',min:1,max:12});field(f,'a'+i,K.t('f_answer'),'textarea',b,'answer')}
 if(b.type==='mc'){field(f,'o'+i,K.t('f_options'),'textarea',b,'options');field(f,'c'+i,K.t('f_correct'),'input',b,'correct',{type:'number',min:0,max:26})}
 if(b.type==='tf')field(f,'v'+i,K.t('f_answer'),'select',b,'tf',{opts:[['','—'],['true',K.t('d_true')],['false',K.t('d_false')]]});
 if(b.type==='match')field(f,'m'+i,K.t('f_pairs'),'textarea',b,'pairs');
 tools(f,S.blocks,i,'block')});
 $('#addBlock').disabled=S.blocks.length>=100}
function paintTab(){var sheet=S.tab==='sheet';$('#pLesson').hidden=sheet;$('#pSheet').hidden=!sheet;$('#keyWrap').hidden=!sheet;$('#keyDocx').hidden=!sheet;
 K.$$('#tabs [data-tab]').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-tab')===S.tab))})}
function paint(){
 K.$$('#ws [data-f]').forEach(function(i){i.value=S[i.getAttribute('data-f')]});K.$$('#ws [data-l]').forEach(function(i){i.value=S.lesson[i.getAttribute('data-l')]});
 $('#paper').value=S.paper;$('#key').value=S.key;paintTab();paintSteps();paintBlocks();preview()}
K.$$('#ws [data-f]').forEach(function(i){i.addEventListener('input',function(){S[i.getAttribute('data-f')]=i.value;changed()})});
K.$$('#ws [data-l]').forEach(function(i){i.addEventListener('input',function(){S.lesson[i.getAttribute('data-l')]=i.value;changed()})});
$('#tabs').addEventListener('click',function(e){var b=e.target.closest('[data-tab]');if(!b)return;S.tab=b.getAttribute('data-tab');paintTab();changed()});
$('#paper').addEventListener('change',function(){S.paper=this.value;try{localStorage.setItem(PKEY,S.paper)}catch(e){}changed()});
$('#key').addEventListener('change',function(){S.key=this.value;changed()});
$('#addStep').addEventListener('click',function(){S.lesson.steps.push(step({min:5}));paintSteps();changed();$('#st'+(S.lesson.steps.length-1)).focus()});
$('#addBlock').addEventListener('click',function(){S.blocks.push(block({type:$('#btype').value}));paintBlocks();changed();$('#q'+(S.blocks.length-1)).focus()});
$('#ws').addEventListener('click',function(e){var b=e.target.closest('[data-a]');if(!b)return;
 var kind=b.getAttribute('data-k'),list=kind==='step'?S.lesson.steps:S.blocks,i=+b.getAttribute('data-i'),a=b.getAttribute('data-a'),to=i;
 if(a==='up'){move(list,i,-1);to=i-1}else if(a==='down'){move(list,i,1);to=i+1}else if(a==='dup'){dup(list,i);to=i+1}else{list.splice(i,1);to=Math.min(i,list.length-1)}
 (kind==='step'?paintSteps:paintBlocks)();changed();
 var n=$('[data-k="'+kind+'"][data-a="'+a+'"][data-i="'+to+'"]');if(!n||n.disabled)n=$('[data-k="'+kind+'"][data-i="'+to+'"]:not(:disabled)');(n||$(kind==='step'?'#addStep':'#addBlock')).focus()});
function replace(next){if(!isEmpty(S)&&!window.confirm(K.t('confirm_replace')))return false;S=next;paint();save();return true}
$('#tpl').addEventListener('change',function(){var v=this.value;this.value='';if(!v)return;var s=fresh();
 var st=function(a){return a.map(function(x){return {min:x[1],text:K.t(x[0])}})};
 if(v==='direct')s.lesson.steps=st([['s_warm',5],['s_explain',15],['s_guided',15],['s_solo',10],['s_wrap',5]]);
 else if(v==='inquiry')s.lesson.steps=st([['s_ask',5],['s_explore',20],['s_share',15],['s_reflect',5]]);
 else{s.tab='sheet';s.blocks=TYPES.map(function(t){return block({type:t})})}
 msg.textContent='';replace(s)});
$('#file').addEventListener('change',function(){var f=this.files&&this.files[0],input=this;if(!f)return;msg.textContent=K.t('busy');
 var fail=function(){msg.textContent=K.t('bad_file');input.value=''};
 if(f.size>1e6)return fail();
 var r=new FileReader();r.onerror=fail;r.onload=function(){var s;try{s=normalize(JSON.parse(String(r.result).replace(/^﻿/,'')))}catch(e){return fail()}
  input.value='';msg.textContent=replace(s)?K.t('loaded'):''};r.readAsText(f)});
function download(w){
 try{var bytes=docx(build(S,w,L),{rtl:docDir()==='rtl',paper:S.paper,lang:K.lang});
  var suffix=w==='key'?' - '+L.key:'';
  K.download(fileName(S.title,w==='lesson'?'lesson-plan':'worksheet')+suffix+'.docx',bytes,'application/vnd.openxmlformats-officedocument.wordprocessingml.document');
  msg.textContent=K.t('done');if(K.snap&&S.title)K.snap(S.title)}
 catch(e){msg.textContent=K.t('no_docx')}}
$('#docx').addEventListener('click',function(){download(what())});
$('#keyDocx').addEventListener('click',function(){download('key')});
$('#json').addEventListener('click',function(){K.download(fileName(S.title,'worksheet')+'.json',JSON.stringify(S,null,1),'application/json')});
$('#clear').addEventListener('click',function(){if(!isEmpty(S)&&!window.confirm(K.t('confirm_clear')))return;var tab=S.tab;S=fresh();S.tab=tab;msg.textContent='';paint();save()});
/* print view: a copy of the document placed directly under <body>; the print stylesheet hides everything else */
var pr=el('div',{id:'wsprint','class':'wspage'}),pg=el('style',{});document.body.appendChild(pr);document.head.appendChild(pg);
function toPrint(){if(!hasContent())return;pr.innerHTML=html(build(S,what(),L),docDir()==='rtl');pg.textContent='@media print{@page{size:'+(S.paper==='letter'?'letter':'A4')+';margin:18mm}}';document.body.classList.add('wsp')}
function offPrint(){document.body.classList.remove('wsp');pr.textContent='';pg.textContent=''}
window.addEventListener('beforeprint',toPrint);window.addEventListener('afterprint',offPrint);
$('#pdf').addEventListener('click',function(){toPrint();try{window.print()}catch(e){msg.textContent=K.t('no_print')}});
K.sample('file',function(){
 var s=fresh();s.tab='sheet';s.key='page';s.title=K.t('ex_title');s.subject=K.t('ex_subject');s.grade=K.t('ex_grade');s.instructions=K.t('ex_instr');
 s.lesson={objectives:K.t('ex_obj'),materials:K.t('ex_mat'),assessment:K.t('ex_assess'),homework:K.t('ex_hw'),steps:[{min:5,text:K.t('s_warm')},{min:15,text:K.t('s_explain')},{min:15,text:K.t('s_guided')},{min:10,text:K.t('s_solo')}]};
 s.blocks=[block({type:'short',q:K.t('ex_short'),answer:K.t('ex_short_a'),lines:3}),block({type:'mc',q:K.t('ex_mc'),options:K.t('ex_mc_o'),correct:2}),block({type:'tf',q:K.t('ex_tf'),tf:'true'}),
  block({type:'match',q:K.t('ex_match'),pairs:K.t('ex_pairs')}),block({type:'blank',q:K.t('ex_blank')})];
 return new File([JSON.stringify(s)],'example.json',{type:'application/json'})});
paint();if(restored)msg.textContent=K.t('restored');
})();
