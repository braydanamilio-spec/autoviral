/* AI Step Guide apps kit: no dependencies, no network calls except loading our own JSON files. */
(function(){
var K=window.AppKit={};
/* vendor libraries: same-origin, or our media host (versioned path) when the build sets data-vb */
K.vb=(function(){var s=document.querySelector('script[data-vb]');return (s&&s.getAttribute('data-vb'))||'/apps/assets/vendor/'})();
K.T=(function(){try{return JSON.parse(document.getElementById('i18n').textContent)}catch(e){return {}}})();
K.t=function(k,v){var s=K.T[k]||k;if(v)for(var n in v)s=s.split('{'+n+'}').join(v[n]);return s};
K.$=function(s,r){return (r||document).querySelector(s)};K.$$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
K.lang=document.documentElement.lang||'en';
K.num=function(n,d){if(!isFinite(n))return '–';return new Intl.NumberFormat(K.lang==='vi'?'vi-VN':K.lang==='ar'?'ar-u-nu-latn':K.lang,{maximumFractionDigits:d==null?0:d}).format(n)};
K.usd=function(n){if(!isFinite(n))return '–';var g=Math.abs(n),d=g>=100?0:g>=1?2:g>=0.01?3:5;return (n<0?'-$':'$')+new Intl.NumberFormat('en-US',{minimumFractionDigits:Math.min(d,2),maximumFractionDigits:d}).format(Math.abs(n))};
/* ---- state in URL hash (shareable, never sent to a server) ---- */
/* hash wins; otherwise the last state saved on this device (localStorage, optional: every access is guarded) */
K.LS='apps:'+location.pathname;
K.state={get:function(){var o={},n=0;try{new URLSearchParams(location.hash.slice(1)).forEach(function(v,k){o[k]=v;n++})}catch(e){}
  if(!n){try{var s=localStorage.getItem(K.LS);if(s){var j=JSON.parse(s);if(j&&typeof j==='object')o=j}}catch(e){}}return o},
 set:function(o){var p=new URLSearchParams();try{for(var k in o){if(o[k]!==''&&o[k]!=null)p.set(k,o[k])}var h=p.toString();history.replaceState(null,'',location.pathname+location.search+(h?'#'+h:''))}catch(e){}
  try{var c={};for(var k2 in o){if(o[k2]!==''&&o[k2]!=null&&String(o[k2]).length<4000)c[k2]=o[k2]}localStorage.setItem(K.LS,JSON.stringify(c))}catch(e){}}};
K.debounce=function(f,ms){var t;return function(){var a=arguments,s=this;clearTimeout(t);t=setTimeout(function(){f.apply(s,a)},ms||120)}};
/* ---- share card: 1200x630 PNG drawn on a canvas, nothing leaves the browser ---- */
K.card=function(o){var W=1200,H=630,c=document.createElement('canvas');c.width=W;c.height=H;var x=c.getContext('2d');
 var g=x.createLinearGradient(0,0,W,H);g.addColorStop(0,'#0a0e1a');g.addColorStop(1,'#16213a');x.fillStyle=g;x.fillRect(0,0,W,H);
 x.strokeStyle='rgba(34,211,238,.07)';x.lineWidth=1;for(var i=0;i<W;i+=48){x.beginPath();x.moveTo(i,0);x.lineTo(i,H);x.stroke()}for(var j=0;j<H;j+=48){x.beginPath();x.moveTo(0,j);x.lineTo(W,j);x.stroke()}
 var F='system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif';x.textBaseline='top';
 x.fillStyle='#22d3ee';x.font='700 30px '+F;x.fillText(o.kicker||'AI Step Guide',60,52);
 x.fillStyle='#e8edf8';x.font='800 44px '+F;K.wrapText(x,o.title||'',60,100,W-120,52,2);
 x.fillStyle='#facc15';x.font='800 118px '+F;x.fillText(o.big||'',60,210);
 x.fillStyle='#a3b0cb';x.font='500 32px '+F;K.wrapText(x,o.sub||'',60,350,W-120,44,2);
 var y=440;x.font='600 28px '+F;(o.rows||[]).slice(0,4).forEach(function(r){x.fillStyle='#a3b0cb';x.fillText(r[0],60,y);x.fillStyle='#e8edf8';x.textAlign='right';x.fillText(r[1],W-60,y);x.textAlign='left';y+=40});
 x.fillStyle='#7d8bab';x.font='500 24px '+F;x.fillText(o.foot||'aistepguide.com',60,H-52);
 return c};
K.wrapText=function(x,t,px,py,mw,lh,max){var w=String(t).split(/\s+/),l='',n=0;for(var i=0;i<w.length;i++){var tt=l?l+' '+w[i]:w[i];if(x.measureText(tt).width>mw&&l){if(++n>=max){l=l+'…';break}x.fillText(l,px,py);py+=lh;l=w[i]}else l=tt}x.fillText(l,px,py)};
K.cardPng=function(o,name){try{var c=K.card(o);c.toBlob(function(b){if(!b)return;var u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download=name||'card.png';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},1500)},'image/png')}catch(e){}};
K.cardCopy=function(o,btn){try{var c=K.card(o);if(navigator.clipboard&&window.ClipboardItem&&window.isSecureContext){c.toBlob(function(b){navigator.clipboard.write([new ClipboardItem({'image/png':b})]).then(function(){K.flash(btn)},function(){K.cardPng(o)})},'image/png')}else K.cardPng(o)}catch(e){}};
K.flash=function(btn){if(!btn)return;var o=btn.getAttribute('data-l')||btn.textContent;btn.setAttribute('data-l',o);btn.textContent=K.t('copied');setTimeout(function(){btn.textContent=o},1400)};
/* ---- copy / download / share ---- */
K.copy=function(text,btn){var done=function(){if(!btn)return;var o=btn.getAttribute('data-l')||btn.textContent;btn.setAttribute('data-l',o);btn.textContent=K.t('copied');setTimeout(function(){btn.textContent=o},1400)};
 if(navigator.clipboard&&window.isSecureContext)navigator.clipboard.writeText(text).then(done,function(){fb()});else fb();
 function fb(){var a=document.createElement('textarea');a.value=text;a.style.position='fixed';a.style.opacity=0;document.body.appendChild(a);a.select();try{document.execCommand('copy');done()}catch(e){}a.remove()}};
K.download=function(name,text,mime){var b=new Blob([text],{type:mime||'text/plain;charset=utf-8'}),u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download=name;document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},1000)};
K.share=function(btn){K.copy(location.href,btn)};
K.data=function(k){var e=document.getElementById('data-'+k);return e?Promise.resolve(JSON.parse(e.textContent)):Promise.reject(new Error('no data '+k))};
K.json=function(u){return fetch(u).then(function(r){if(!r.ok)throw new Error(r.status);return r.json()})};
/* ---- token estimate (heuristic, NOT a real tokenizer) ---- */
K.estimate=function(s){
 var t=0,m,re=/([A-Za-z]+)|(\d+)|([぀-ヿ㐀-鿿가-힯])|(\p{L}[\p{L}\p{M}]*)|(\p{Extended_Pictographic})|([^\s])/gu;
 while((m=re.exec(s))){
  if(m[1])t+=Math.max(1,Math.ceil(m[1].length/4));
  else if(m[2])t+=Math.ceil(m[2].length/3);
  else if(m[3])t+=1;
  else if(m[4])t+=Math.max(1,Math.ceil(m[4].length/2.5));
  else if(m[5])t+=2;
  else t+=1}
 return t};
K.words=function(s){var m=s.trim().match(/\S+/g);return m?m.length:0};
/* same rules as K.estimate, returned as pieces for the visualizer: [{t:text,n:tokens,k:kind}] (sum of n == estimate) */
K.pieces=function(s){var out=[],m,re=/([A-Za-z]+)|(\d+)|([぀-ヿ㐀-鿿가-힯])|(\p{L}[\p{L}\p{M}]*)|(\p{Extended_Pictographic})|([^\s])/gu,cut=function(w,n,k){var L=Array.from(w),sz=Math.ceil(L.length/n);for(var i=0;i<n;i++){var part=L.slice(i*sz,(i+1)*sz).join('');if(part)out.push({t:part,n:1,k:k});else out[out.length-1].n++}};
 while((m=re.exec(s))){
  if(m[1])cut(m[1],Math.max(1,Math.ceil(m[1].length/4)),'w');
  else if(m[2])cut(m[2],Math.ceil(m[2].length/3),'d');
  else if(m[3])out.push({t:m[3],n:1,k:'c'});
  else if(m[4])cut(m[4],Math.max(1,Math.ceil(Array.from(m[4]).length/2.5)),'l');
  else if(m[5])out.push({t:m[5],n:2,k:'e'});
  else out.push({t:m[6],n:1,k:'s'})}
 return out};
/* softmax with temperature (T<=0 -> greedy) */
K.softmax=function(logits,T){if(!(T>0)){var mx=Math.max.apply(null,logits);return logits.map(function(x){return x===mx?1:0})}var e=logits.map(function(x){return Math.exp(x/T)}),s=e.reduce(function(a,b){return a+b},0);return e.map(function(x){return x/s})};
/* ---- model data + effective price ---- */
K.models=function(){if(!K._m)K._m=K.data('models').then(function(d){K.ov.apply(d.models);return d});return K._m};
K.eff=function(m,promptTokens,today){
 var p={in:m.in,out:m.out,cr:m.cr,cw:m.cw,cw1:m.cw1,stor:m.stor};
 today=today||new Date().toISOString().slice(0,10);
 if(m.sched&&today>=m.sched.from)for(var k in m.sched)if(k!=='from')p[k]=m.sched[k];
 if(m.long&&promptTokens>m.long.over)for(var j in m.long)if(j!=='over')p[j]=m.long[j];
 return p};
K.fillModels=function(sel,models,provs,cur){
 sel.innerHTML='';var g={};
 models.forEach(function(m){(g[m.p]=g[m.p]||[]).push(m)});
 Object.keys(g).forEach(function(p){var og=document.createElement('optgroup');og.label=provs[p].name;g[p].forEach(function(m){var o=document.createElement('option');o.value=m.id;o.textContent=m.n+(m.dep?' ('+K.t('deprecated')+')':'');og.appendChild(o)});sel.appendChild(og)});
 if(cur)sel.value=cur};
K.badge=function(el,d){K.fresh(el,{date:d.updated,src:[]})};
/* ---- freshness: every dated fact shows its date, its source and, past STALE_DAYS, a warning computed in the browser ---- */
K.STALE_DAYS=90;
K.age=function(date,now){var t=Date.parse(date);return date&&isFinite(t)?Math.floor(((now==null?Date.now():now)-t)/864e5):null};
K.oldest=function(dates){var a=dates.filter(Boolean).sort();return a.length&&a.length===dates.length?a[0]:null};
function eh(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
function stale(date){var n=K.age(date);return n!=null&&n>K.STALE_DAYS?'<strong class="freshold">'+eh(K.t('fr_stale',{n:n}))+'</strong>':''}
/* o={date:'YYYY-MM-DD'|null, src:[[url,label]] , label} */
K.freshHtml=function(o){var l=[],seen={};(o.src||[]).forEach(function(s){if(s&&s[0]&&!seen[s[0]]){seen[s[0]]=1;l.push('<a href="'+eh(s[0])+'" rel="noopener">'+eh(s[1]||K.t('fr_src'))+'</a>')}});
 return '<span>'+(o.label?eh(o.label)+(/[:：]/.test(o.label)?' · ':': '):'')+eh(o.date?K.t('fr_checked',{d:o.date}):K.t('fr_nodate'))+'</span> · '+(l.length?l.join(' · '):'<span>'+eh(K.t('fr_nosrc'))+'</span>')+stale(o.date)};
K.fresh=function(el,o){if(!el)return;el.className='small fresh';el.innerHTML=K.freshHtml(o)};
/* models.json: oldest check date among the models shown + their providers' official pages */
K.freshModels=function(el,D,ids){var ms=D.models.filter(function(m){return !ids||ids.indexOf(m.id)>-1}),src=[];
 ms.forEach(function(m){var p=D.providers[m.p];src.push([p.price_src,p.name+' · '+K.t('fr_price')],[p.limits_src,p.name+' · '+K.t('fr_limits')])});
 K.fresh(el,{date:K.oldest(ms.map(function(m){return m.verified||D.providers[m.p].verified})),src:src})};
/* ---- your own prices / limits: saved only in this browser (localStorage "apps:ov" = {id:{field:number}}) ---- */
var OVK='apps:ov',OVF=['in','out','cr','cw','cw1','stor','ctx','k'],lists=[];
function ovAll(){try{var o=JSON.parse(localStorage.getItem(OVK)||'{}');return o&&typeof o==='object'&&!Array.isArray(o)?o:{}}catch(e){return {}}}
function ovPut(o){try{if(Object.keys(o).length)localStorage.setItem(OVK,JSON.stringify(o));else localStorage.removeItem(OVK)}catch(e){}}
function copy(o){var c={};for(var k in o)c[k]=o[k];return c}
function applyOne(m){var b=m._base;
 if(b){OVF.concat(['long','sched','ctxl']).forEach(function(f){if(f in b)m[f]=b[f];else delete m[f]})}else{b=copy(m);Object.defineProperty(m,'_base',{value:b,enumerable:false})}
 var v=ovAll()[m.id];m.ovr=false;if(!v)return;
 OVF.forEach(function(f){var x=v[f];if(typeof x!=='number'||!isFinite(x)||x<0||(f==='ctx'&&!x))return;m[f]=x;m.ovr=true;
  if(f==='ctx')delete m.ctxl;
  /* your price is flat: the published long-context / scheduled price for that field no longer applies */
  ['long','sched'].forEach(function(t){if(m[t]&&f in m[t]){m[t]=copy(m[t]);delete m[t][f]}})})}
K.ov={get:function(id){return ovAll()[id]||null},
 apply:function(list){if(lists.indexOf(list)<0)lists.push(list);list.forEach(applyOne);return list},
 set:function(id,f,val){var o=ovAll(),v=o[id]||{};if(val===''||val==null||!(+val>=0)||(f==='ctx'&&!+val))delete v[f];else v[f]=+val;if(Object.keys(v).length)o[id]=v;else delete o[id];ovPut(o);changed()},
 reset:function(id){var o=ovAll();if(id)delete o[id];else o={};ovPut(o);changed()},
 mark:function(ms){return [].concat(ms||[]).some(function(m){return m&&m.ovr})?' · '+K.t('ov_active'):''}};
function changed(){lists.forEach(function(l){l.forEach(applyOne)});try{window.dispatchEvent(new Event('apps:ov'))}catch(e){}}
/* one editor for every tool: placed before `anchor`; rows = array of {id,n,...numbers} already passed to K.ov.apply */
K.ovPanel=function(anchor,rows,fields){if(!anchor||!document.createElement||!anchor.parentNode)return;var d=document.createElement('details');d.className='ovp';
 d.innerHTML='<summary>'+eh(K.t('ov_h'))+' <span class="badge" data-ovon hidden>'+eh(K.t('ov_active'))+'</span></summary><p class="small">'+eh(K.t('ov_note'))+'</p><label>'+eh(K.t('ov_item'))+' <select data-ovid>'+rows.map(function(m){return '<option value="'+eh(m.id)+'">'+eh(m.n)+'</option>'}).join('')+'</select></label><div class="ovf"></div><div class="row"><button type="button" class="btn sm" data-ovr>'+eh(K.t('ov_reset'))+'</button><button type="button" class="btn sm" data-ova>'+eh(K.t('ov_all'))+'</button></div>';
 var sel=d.querySelector('select'),box=d.querySelector('.ovf');
 function cur(){return rows.filter(function(m){return m.id===sel.value})[0]||rows[0]}
 function on(){var o=ovAll();d.querySelector('[data-ovon]').hidden=!rows.some(function(m){return o[m.id]})}
 function paint(){var m=cur(),b=m._base||m,v=ovAll()[m.id]||{};box.innerHTML=(fields||OVF).filter(function(f){return b[f]!=null}).map(function(f){return '<label>'+eh(K.t('ov_'+f))+' <input type="number" min="0" step="any" inputmode="decimal" data-ovf="'+f+'" placeholder="'+b[f]+'" value="'+(v[f]!=null?v[f]:'')+'"></label>'}).join('');on()}
 sel.addEventListener('change',paint);
 box.addEventListener('input',function(e){var f=e.target.getAttribute('data-ovf');if(f){K.ov.set(cur().id,f,e.target.value);on()}});
 d.addEventListener('click',function(e){if(e.target.closest('[data-ovr]')){K.ov.reset(cur().id);paint()}else if(e.target.closest('[data-ova]')){K.ov.reset();paint()}});
 anchor.parentNode.insertBefore(d,anchor);paint();return d};
/* static pages (comparisons) already print date + sources; add only the age warning */
if(document.querySelectorAll)[].forEach.call(document.querySelectorAll('[data-fresh-date]'),function(el){el.innerHTML=stale(el.getAttribute('data-fresh-date'))});
/* ---- pure cost math (unit-tested in site/apps/tests/test_calc.cjs) ---- */
K.calc={
 /* plain request: tokens in/out, r requests */
 cost:function(m,inTok,outTok,r,today){var p=K.eff(m,inTok,today);r=r||1;return {p:p,cin:inTok/1e6*p.in*r,cout:outTok/1e6*p.out*r,total:(inTok/1e6*p.in+outTok/1e6*p.out)*r}},
 /* prompt caching: o={pre,dyn,out,N,h(0..1),ttl:'5'|'60',hrs} -> {no,yes,W,R,wr,p} */
 cache:function(m,o,today){var p=K.eff(m,o.pre+o.dyn,today),N=Math.max(1,o.N),h=Math.min(1,Math.max(0,o.h)),wr=(o.ttl==='60'&&p.cw1)?p.cw1:(p.cw||p.in);
  var no=N*((o.pre+o.dyn)/1e6*p.in+o.out/1e6*p.out),W=1+(N-1)*(1-h),R=(N-1)*h,stor=p.stor?o.pre/1e6*p.stor*(o.hrs||0):0;
  var cr=p.cr!=null?p.cr:p.in,yes=o.pre/1e6*(W*wr+R*cr)+N*(o.dyn/1e6*p.in+o.out/1e6*p.out)+stor;return {p:p,wr:wr,W:W,R:R,no:no,yes:yes,stor:stor}},
 /* agent loop: o={sys,task,steps,tool,out,cache(bool),h(0..1)}; step i input = sys+task+(i-1)*(out+tool) */
 agent:function(m,o,today){var S=o.sys+o.task,inc=o.out+o.tool,N=Math.max(1,Math.round(o.steps)),h=Math.min(1,Math.max(0,o.h==null?1:o.h)),steps=[],no=0,yes=0,tin=0,maxIn=0;
  for(var i=1;i<=N;i++){var inp=S+(i-1)*inc,p=K.eff(m,inp,today),wr=p.cw||p.in,cr=p.cr!=null?p.cr:p.in,oc=o.out/1e6*p.out;
   var c0=inp/1e6*p.in+oc,c1;
   if(i===1)c1=S/1e6*wr+oc;else{var prev=S+(i-2)*inc;c1=prev/1e6*(h*cr+(1-h)*wr)+inc/1e6*wr+oc}
   no+=c0;yes+=c1;tin+=inp;if(inp>maxIn)maxIn=inp;steps.push({i:i,inp:inp,c:o.cache?c1:c0})}
  return {steps:steps,no:no,yes:yes,total:o.cache?yes:no,tin:tin,tout:N*o.out,maxIn:maxIn,last:maxIn+o.out}}
};
/* remember visited tools for the hub's Continue row (local only) */
try{var rm=location.pathname.match(/\/apps\/([a-z0-9-]+)\/$/);if(rm&&rm[1]!=='assets'){var rr=JSON.parse(localStorage.getItem('apps:recent')||'[]');if(!Array.isArray(rr))rr=[];rr=[rm[1]].concat(rr.filter(function(x){return x!==rm[1]})).slice(0,8);localStorage.setItem('apps:recent',JSON.stringify(rr))}}catch(e){}
/* wire generic [data-copy] / [data-share] buttons */
document.addEventListener('click',function(e){var b=e.target.closest('[data-share]');if(b)K.share(b)});
})();
/* keyboard shortcuts (? help, / focus, Ctrl/Cmd+Enter main action) and a friendly error banner */
(function(){var K=window.AppKit,dlg,mac=/Mac|iP/.test(navigator.platform||'');
function help(){if(!dlg){dlg=document.createElement('dialog');dlg.className='kb';dlg.setAttribute('aria-labelledby','kbH');
 var rows=[['?','kb_help'],['/','kb_focus'],[(mac?'⌘':'Ctrl')+' + K','kb_palette'],[(mac?'⌘':'Ctrl')+' + Enter','kb_run'],['Esc','kb_close']];
 dlg.innerHTML='<h2 id="kbH">'+K.t('kb_title')+'</h2><table>'+rows.map(function(r){return '<tr><td><kbd>'+r[0]+'</kbd></td><td>'+K.t(r[1])+'</td></tr>'}).join('')+'</table><form method="dialog"><button class="btn">'+K.t('kb_close')+'</button></form>';
 document.body.appendChild(dlg)}
 if(dlg.showModal)dlg.showModal()}
K.help=help;
document.addEventListener('click',function(e){if(e.target.closest('[data-kb]'))help()});
document.addEventListener('keydown',function(e){var t=e.target,typing=/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName)||t.isContentEditable;
 if((e.metaKey||e.ctrlKey)&&e.key==='Enter'){var b=document.querySelector('main .tool .btn.primary');if(b&&!b.disabled){e.preventDefault();b.click()}return}
 if(typing||e.metaKey||e.ctrlKey||e.altKey)return;
 if(e.key==='?'){e.preventDefault();help()}
 else if(e.key==='/'){var i=document.querySelector('#hq,main .tool textarea,main .tool input:not([type=range]):not([type=checkbox]):not([type=radio]),main .tool select');if(i){e.preventDefault();i.focus()}}});
var shown=0;if(window.addEventListener)window.addEventListener('error',function(){if(shown++)return;var m=document.querySelector('main .tool')||document.querySelector('main');if(!m)return;
 var d=document.createElement('p');d.className='err';d.setAttribute('role','alert');d.textContent=K.t('err_js');m.parentNode.insertBefore(d,m)});
})();
/* embed mode (?embed=1 inside the dashboard drawer) + frame protection: only same-origin parents may frame these pages */
(function(){if(!window.top||window.top===window||!document.head)return;var same=false;try{same=window.top.location.origin===location.origin}catch(e){}
 if(!same){document.documentElement.style.display='none';try{window.top.location.href=location.href}catch(e){}return}
 if(document.documentElement.classList.contains('embed')){/* links leave the drawer: ask the dashboard to navigate (the sandbox blocks top navigation) */
  document.addEventListener('click',function(e){var a=e.target.closest('a[href]');if(!a||a.target==='_blank'||/^#/.test(a.getAttribute('href'))||a.hasAttribute('download'))return;e.preventDefault();try{window.parent.postMessage({type:'apps:nav',href:a.href},location.origin)}catch(x){}});
  try{window.parent.postMessage({type:'apps:ready',path:location.pathname},location.origin)}catch(e){}}})();
/* "continue where you left off": tools call K.snap('≈1,240 tokens · Claude Sonnet 5.5'); the dashboard shows it on the card */
(function(){var K=window.AppKit;K.snap=K.debounce(function(text){try{var m=location.pathname.match(/\/apps\/([a-z0-9-]+)\/$/);if(!m||!text)return;
 var o=JSON.parse(localStorage.getItem('apps:snap')||'{}');if(!o||typeof o!=='object')o={};o[m[1]]={t:String(text).slice(0,80),at:Date.now(),l:K.lang};localStorage.setItem('apps:snap',JSON.stringify(o))}catch(e){}},400)})();
/* command palette (Ctrl/Cmd+K): tools, categories, languages; arrow keys + Enter; on the dashboard Enter opens the quick drawer */
(function(){var K=window.AppKit,dlg,inp,ul,items=[],act=0,IDX;
try{IDX=JSON.parse(document.getElementById('apps-idx').textContent)}catch(e){return}
function norm(s){return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d')}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
function all(){var o=[];IDX.t.forEach(function(t){o.push({g:'d_p_tools',n:t[0],u:t[1],s:t[2],id:t[4]})});
 o.push({g:'d_p_actions',n:K.t('k_title'),act:'keys'});IDX.c.forEach(function(c){o.push({g:'d_p_cats',n:c[0],u:c[1]})});IDX.l.forEach(function(l){o.push({g:'d_p_langs',n:l[0],u:l[1]})});return o}
var ALL=all(),live,opener,prepped=false;
/* K.search is defined further down this file: prepare the search keys lazily, on first draw */
function prep(){if(prepped)return;prepped=true;ALL.forEach(function(x){if(x.g==='d_p_tools'){var t=IDX.t.filter(function(r){return r[4]===x.id})[0];x._p=K.search.prep(x.n,x.id,(t&&t[5]||'')+' '+x.s)}})}
function build(){dlg=document.createElement('dialog');dlg.className='pal';dlg.setAttribute('aria-label',K.t('d_palette'));
 dlg.innerHTML='<div class="palq"><input type="text" role="combobox" aria-expanded="true" aria-controls="palL" aria-autocomplete="list" autocomplete="off" spellcheck="false" placeholder="'+esc(K.t('d_palette'))+'" aria-label="'+esc(K.t('d_palette'))+'"></div><ul id="palL" role="listbox" aria-label="'+esc(K.t('d_palette'))+'"></ul><p class="palh small">'+esc(K.t('d_p_hint'))+'</p><p class="sr" role="status" aria-live="polite"></p>';
 document.body.appendChild(dlg);inp=dlg.querySelector('input');ul=dlg.querySelector('ul');live=dlg.querySelector('[role=status]');dlg.addEventListener('close',function(){if(opener&&opener.focus&&document.contains(opener))try{opener.focus()}catch(e){}});
 inp.addEventListener('input',draw);
 inp.addEventListener('keydown',function(e){if(e.key==='ArrowDown'){e.preventDefault();move(1)}else if(e.key==='ArrowUp'){e.preventDefault();move(-1)}else if(e.key==='Enter'){e.preventDefault();go(items[act])}});
 ul.addEventListener('click',function(e){if(e.target.closest('[data-palclr]')){inp.value='';draw();inp.focus();return}var li=e.target.closest('li[data-i]');if(li)go(items[+li.getAttribute('data-i')])});
 ul.addEventListener('mousemove',function(e){var li=e.target.closest('li[data-i]');if(li&&+li.getAttribute('data-i')!==act){act=+li.getAttribute('data-i');mark()}});
 dlg.addEventListener('click',function(e){if(e.target===dlg)dlg.close()})}
function rdl(k){try{var v=JSON.parse(localStorage.getItem(k)||'[]');return Array.isArray(v)?v:[]}catch(e){return []}}
function draw(){prep();var q=inp.value,ws=K.search.norm(q).split(' ').filter(Boolean),T=ALL.filter(function(x){return x.g==='d_p_tools'});
 if(ws.length){T.forEach(function(x){x._s=K.search.score(x._p,q)});
  items=T.filter(function(x){return x._s>0}).sort(function(a,b){return b._s-a._s}).map(function(x){return {g:'d_p_tools',n:x.n,u:x.u,s:x.s,id:x.id}})
   .concat(ALL.filter(function(x){if(x.g==='d_p_tools')return false;var h=K.search.norm(x.n+' '+(x.s||''));return ws.every(function(w){return h.indexOf(w)>-1})}))}
 else{var by={};T.forEach(function(x){by[x.id]=x});items=[];
  function add(g,list){list.forEach(function(x){if(x)items.push({g:g,n:x.n,u:x.u,s:x.s,id:x.id})})}
  add('hub_fav',rdl('apps:fav').map(function(id){return by[id]}).slice(0,5));
  add('d_recent',rdl('apps:recent').map(function(id){return by[id]}).filter(function(x){return x&&rdl('apps:fav').indexOf(x.id)<0}).slice(0,4));
  add('d_popular',T.slice(0,5));
  IDX.c.forEach(function(c){T.filter(function(x){return x.s===c[0]}).forEach(function(x){items.push({g:'@'+c[0],n:x.n,u:x.u,id:x.id})})});
  items=items.concat(ALL.filter(function(x){return x.g==='d_p_actions'||x.g==='d_p_langs'}))}
 if(ws.length)SRC.forEach(function(src){try{Promise.resolve(src.fn(q)).then(function(res){if(inp.value!==q||!res||!res.length)return;res.slice(0,src.max||6).forEach(function(r){if(r&&r.u)items.push({g:'@'+src.label,n:String(r.n||r.u),u:r.u,s:r.s||''})});paint(ws,T,true)},function(){})}catch(e){}});
 paint(ws,T)}
function paint(ws,T,keep){var a0=act;if(!keep)act=0;var g='',h='';items.forEach(function(x,i){if(x.g!==g){g=x.g;h+='<li class="palg" role="presentation">'+esc(g.charAt(0)==='@'?g.slice(1):K.t(g))+'</li>'}
  h+='<li role="option" id="palo'+i+'" data-i="'+i+'"><span>'+(x.g==='hub_fav'?'<span aria-hidden="true">★ </span>':'')+esc(x.n)+'</span>'+(x.s?'<small>'+esc(x.s)+'</small>':'')+'</li>'});
 ul.innerHTML=h||'<li class="palg pale" role="presentation">'+esc(K.t('d_p_empty'))+' <button type="button" class="btn sm" data-palclr>'+esc(K.t('d_clear'))+'</button></li>';mark();
 var n=ws.length?items.filter(function(x){return x.g==='d_p_tools'}).length:T.length;clearTimeout(draw._t);draw._t=setTimeout(function(){live.textContent=K.t('hub_count',{n:n})},350);if(keep){act=Math.min(a0,items.length-1);mark()}}
function mark(){[].forEach.call(ul.querySelectorAll('[role=option]'),function(li){var on=+li.getAttribute('data-i')===act;li.setAttribute('aria-selected',on);if(on)li.scrollIntoView&&li.scrollIntoView({block:'nearest'})});
 if(items.length)inp.setAttribute('aria-activedescendant','palo'+act);else inp.removeAttribute('aria-activedescendant')}
function move(d){if(!items.length)return;act=(act+d+items.length)%items.length;mark()}
function go(x){if(!x)return;dlg.close();if(x.act==='keys'){if(K.keys)K.keys.open();return}if(x.id&&K.quick&&K.quick(x.id))return;location.href=x.u}
var SRC=[];
K.palette=function(){opener=document.activeElement;if(!dlg)build();inp.value='';draw();if(dlg.showModal)dlg.showModal();inp.focus()};
document.addEventListener('keydown',function(e){if((e.metaKey||e.ctrlKey)&&!e.altKey&&(e.key==='k'||e.key==='K')){e.preventDefault();if(dlg&&dlg.open)dlg.close();else K.palette()}});
/* hook for other sources (e.g. Pagefind article search): K.palette.addSource(label, fn(query) -> Promise<[{n,u,s}]>, max) */
K.palette.addSource=function(label,fn,max){if(typeof fn==='function')SRC.push({label:String(label||''),fn:fn,max:max})};
document.addEventListener('click',function(e){if(e.target.closest('[data-pal]'))K.palette()});
window.addEventListener('keydown',function(e){var t=document.activeElement,n=t&&t.tagName;if(e.key!=='/'||e.ctrlKey||e.metaKey||e.altKey||/INPUT|TEXTAREA|SELECT/.test(n)||(t&&t.isContentEditable)||document.getElementById('q')||document.getElementById('hq')||(dlg&&dlg.open)||document.querySelector('dialog[open]'))return;e.preventDefault();e.stopImmediatePropagation();K.palette()},true);
if(/Mac|iP/.test(navigator.platform||''))[].forEach.call(document.querySelectorAll('[data-pal] kbd'),function(k){k.textContent='⌘K'});
})();
/* automatic snapshot for the dashboard: once the user has changed something, remember the first KPI (+ chosen model).
   Tools may also call K.snap(text) themselves for a better summary. */
(function(){var K=window.AppKit;if(!document.querySelector||!/\/apps\/[a-z0-9-]+\/$/.test(location.pathname))return;
 var box=document.querySelector('main .tool .kpis'),on=false;if(!box||!window.MutationObserver)return;
 function take(){if(!on)return;var v=box.querySelector('.kpi .v'),k=box.querySelector('.kpi .k'),t=v&&v.textContent.trim();if(!t||t==='–'||t==='0')return;
  var s=t+(k?' '+k.textContent.trim().toLowerCase():''),sel=document.querySelector('main .tool select');if(sel&&sel.selectedIndex>-1)s+=' · '+sel.options[sel.selectedIndex].text;K.snap(s)}
 function arm(e){if(e.target.closest&&e.target.closest('main .tool')){on=true;setTimeout(take,200)}}
 document.addEventListener('input',arm,true);document.addEventListener('change',arm,true);document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('main .tool button'))arm(e)},true);
 new MutationObserver(take).observe(box,{subtree:true,childList:true,characterData:true});})();
/* AI connections (optional BYOK). Keys live only in localStorage "apps:keys", are saved only after explicit consent,
   go straight from the browser to the provider, and are never put in a URL, the share hash, K.state or analytics.
   Tools: AppKit.keys.has(id) / .fetch(id, path, init) / .open(id); window event "apps:keys" on change. */
(function(){var K=window.AppKit,SK='apps:keys';if(!document.createElement)return;
var P=[
 {id:'gemini',n:'Gemini',base:'https://generativelanguage.googleapis.com',get:'https://aistudio.google.com/apikey',test:'/v1beta/models?pageSize=1',h:function(k){return {'x-goog-api-key':k}}},
 {id:'anthropic',n:'Anthropic',base:'https://api.anthropic.com',get:'https://platform.claude.com/settings/keys',test:'/v1/models?limit=1',h:function(k){return {'x-api-key':k,'anthropic-version':'2026-10-21','anthropic-dangerous-direct-browser-access':'true'}}},
 {id:'openai',n:'OpenAI-compatible',base:'https://api.openai.com/v1',bases:['https://api.openai.com/v1','https://openrouter.ai/api/v1'],get:'https://platform.openai.com/api-keys',test:function(b){return /openrouter\.ai/.test(b)?'/key':'/models'},h:function(k){return {'Authorization':'Bearer '+k}}},
 {id:'elevenlabs',n:'ElevenLabs',base:'https://api.elevenlabs.io',get:'https://elevenlabs.io/app/developers/api-keys',test:'/v1/models',h:function(k){return {'xi-api-key':k}}},
 {id:'pexels',n:'Pexels',base:'https://api.pexels.com',get:'https://www.pexels.com/api/',test:'/v1/search?query=nature&per_page=1',h:function(k){return {'Authorization':k}}}];
var BY={};P.forEach(function(p){BY[p.id]=p});
function all(){try{var o=JSON.parse(localStorage.getItem(SK)||'{}');return o&&typeof o==='object'?o:{}}catch(e){return {}}}
function put(o){try{if(Object.keys(o).length)localStorage.setItem(SK,JSON.stringify(o));else localStorage.removeItem(SK)}catch(e){}try{window.dispatchEvent(new Event('apps:keys'))}catch(e){}}
function rec(id){var r=all()[id];return r&&typeof r.k==='string'&&r.k?r:null}
function base(id){var p=BY[id],r=rec(id);return (r&&r.base&&p.bases&&p.bases.indexOf(r.base)>-1)?r.base:p.base}
function host(id){try{return new URL(base(id)).host}catch(e){return ''}}
K.keys={providers:P,
 has:function(id){return !!(BY[id]&&rec(id))},
 get:function(id){var r=rec(id);return r?r.k:''},
 fetch:function(id,path,init){var p=BY[id],r=rec(id);if(!p||!r)return Promise.reject(new Error('no key'));init=init||{};
  var h=p.h(r.k),x=init.headers||{};for(var k in x)h[k]=x[k];return fetch(base(id)+path,{method:init.method||'GET',headers:h,body:init.body,credentials:'omit',referrerPolicy:'no-referrer',cache:'no-store'})},
 test:function(id){var p=BY[id];if(!p)return Promise.resolve({ok:false,status:0});var t=typeof p.test==='function'?p.test(base(id)):p.test;
  return K.keys.fetch(id,t).then(function(r){if(r.ok){var o=all();if(o[id]){o[id].t=Date.now();put(o)}}return {ok:r.ok,status:r.status}},function(){return {ok:false,status:0}})},
 forget:function(id){var o=all();delete o[id];put(o)},
 open:function(id){build();paint();if(dlg.showModal&&!dlg.open)dlg.showModal();var f=id&&dlg.querySelector('[data-kp="'+id+'"] input[type=password]');(f||dlg.querySelector('input')).focus()}};
var dlg;
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
function build(){if(dlg)return;dlg=document.createElement('dialog');dlg.className='keys';dlg.setAttribute('aria-labelledby','kT');
 var h='<div class="drh"><h2 id="kT">'+esc(K.t('k_title'))+'</h2><button class="btn sm" type="button" data-kclose aria-label="'+esc(K.t('d_close'))+'">✕</button></div><div class="kb"><p class="small">'+esc(K.t('k_intro'))+'</p><ol class="ksteps"><li>'+esc(K.t('k_get'))+'</li><li>'+esc(K.t('k_paste'))+'</li><li>'+esc(K.t('k_test'))+'</li></ol>';
 P.forEach(function(p){h+='<section class="card kp" data-kp="'+p.id+'"><div class="kh"><h3><span class="dot" aria-hidden="true"></span>'+esc(p.n)+'</h3><span class="small kst" role="status"></span></div>'
  +(p.bases?'<label>'+esc(K.t('k_base'))+' <select data-kbase>'+p.bases.map(function(b){return '<option>'+esc(b)+'</option>'}).join('')+'</select></label>':'')
  +'<label>'+esc(K.t('k_key'))+' <input type="password" autocomplete="off" spellcheck="false" data-kkey></label>'
  +'<label class="kc"><input type="checkbox" data-kok> <span></span></label>'
  +'<div class="btns"><button class="btn sm primary" type="button" data-ktest>'+esc(K.t('k_test'))+'</button><button class="btn sm" type="button" data-kforget>'+esc(K.t('k_forget'))+'</button><a class="btn sm" target="_blank" rel="noopener noreferrer" href="'+esc(p.get)+'">'+esc(K.t('k_get'))+' ↗</a></div></section>'});
 dlg.innerHTML=h+'</div>';document.body.appendChild(dlg);
 dlg.addEventListener('click',function(e){if(e.target===dlg||e.target.closest('[data-kclose]')){dlg.close();return}
  var s=e.target.closest('[data-kp]');if(!s)return;var id=s.getAttribute('data-kp');
  if(e.target.closest('[data-kforget]')){K.keys.forget(id);s.querySelector('[data-kkey]').value='';s.querySelector('[data-kok]').checked=false;paint();return}
  if(e.target.closest('[data-ktest]'))save(s,id)});
 dlg.addEventListener('change',function(e){var s=e.target.closest('[data-kp]');if(s&&e.target.matches('[data-kbase]'))paintOne(s)})}
function save(s,id){var k=s.querySelector('[data-kkey]').value.trim(),ok=s.querySelector('[data-kok]').checked,st=s.querySelector('.kst'),b=s.querySelector('[data-kbase]');
 if(!k){if(!K.keys.has(id)){s.querySelector('[data-kkey]').focus();return}}
 else{if(!ok){s.querySelector('[data-kok]').focus();s.querySelector('.kc').classList.add('need');return}
  var o=all();o[id]={k:k};if(b)o[id].base=b.value;put(o);s.querySelector('[data-kkey]').value=''}
 st.textContent=K.t('k_busy');s.setAttribute('data-st','busy');
 K.keys.test(id).then(function(r){s.setAttribute('data-st',r.ok?'ok':r.status?'bad':'err');st.textContent=r.ok?'✓ '+K.t('k_ok'):'! '+(r.status?K.t('k_bad')+' ('+r.status+')':K.t('k_err',{host:host(id)}))})}
function paintOne(s){var id=s.getAttribute('data-kp'),b=s.querySelector('[data-kbase]'),r=rec(id),hs;
 if(b&&r&&r.base&&!b.dataset.touched){b.value=r.base}if(b)b.dataset.touched=1;
 try{hs=new URL(b?b.value:BY[id].base).host}catch(e){hs=''}
 s.querySelector('.kc span').textContent=K.t('k_consent',{host:hs});
 s.querySelector('[data-kkey]').placeholder=r?'•••• '+r.k.slice(-4):'';
 if(!s.getAttribute('data-st')||s.getAttribute('data-st')==='none'||s.getAttribute('data-st')==='saved'){s.setAttribute('data-st',r?'saved':'none');s.querySelector('.kst').textContent=r?'✓ '+K.t('k_saved'):K.t('k_none')}}
function paint(){[].forEach.call(dlg.querySelectorAll('[data-kp]'),function(s){s.removeAttribute('data-st');paintOne(s)})}
document.addEventListener('click',function(e){var b=e.target.closest('[data-keys]');if(b){e.preventDefault();K.keys.open(b.getAttribute('data-keys')||'')}});
/* another tab or the drawer iframe changed the keys */
window.addEventListener('storage',function(e){if(e.key===SK){try{window.dispatchEvent(new Event('apps:keys'))}catch(x){}if(dlg&&dlg.open)paint()}});
})();
/* "Continue with →": a tool registers K.next(fn) returning {toolId: {param: value}}; the chain links carry them in the hash */
(function(){var K=window.AppKit,fn=null;K.next=function(f){fn=f};if(!window.addEventListener)return;
function upd(e){var a=e.target&&e.target.closest&&e.target.closest('a[data-nx]');if(!a)return;var base=a.getAttribute('href').split('#')[0],p={};
 try{p=(fn&&fn()||{})[a.getAttribute('data-nx')]||{}}catch(x){}
 var q=new URLSearchParams();Object.keys(p).forEach(function(k){var v=p[k];if(v!==''&&v!=null&&String(v).length<1500)q.set(k,v)});
 a.setAttribute('href',base+(String(q)?'#'+q:''))}
['click','auxclick','pointerdown','focusin','contextmenu'].forEach(function(t){window.addEventListener(t,upd,true)});})();
/* AI mode ✦ shared runner: a models.json model + the user's own key (AppKit.keys). Never stores prompts or answers. */
(function(){var K=window.AppKit;if(!K.keys)return;
var PID={anthropic:'anthropic',google:'gemini',openai:'openai'},HOST={anthropic:'api.anthropic.com',gemini:'generativelanguage.googleapis.com',openai:'api.openai.com'};
function pid(m){var id=m&&PID[m.p];return id&&K.keys.has(id)?id:null}
function oid(m){var r=null;try{r=JSON.parse(localStorage.getItem('apps:keys')||'{}').openai}catch(e){}return r&&/openrouter\.ai/.test(r.base||'')?'openai/'+m.id:m.id}
function J(r){if(!r.ok)return Promise.reject(r.status||-1);return r.json()}
var LM=window.LanguageModel,LOCAL={id:'on-device',p:'local',in:0,out:0};
K.ai={cap:500,pid:pid,ok:function(m){return m&&m.p==='local'?!!K.ai.local:!!pid(m)},local:null,
 any:function(){return !!K.ai.local||['anthropic','gemini','openai'].some(function(i){return K.keys.has(i)})},
 /* models usable right now: on-device first (free), then every current model whose provider key is saved */
 models:function(D){var L=D?D.models.filter(function(m){return !m.dep&&pid(m)}):[];if(K.ai.local){LOCAL.n=K.t('ai_local');L.unshift(LOCAL)}return L},
 /* run(m,prompt,{sys,max}) -> {text,i,o,ms,cost,cut} */
 run:function(m,prompt,o){o=o||{};var id=pid(m),mx=o.max||K.ai.cap,t0=performance.now(),req;
  if(m&&m.p==='local'){if(!LM||!K.ai.local)return Promise.reject(-2);
   return LM.create(o.sys?{initialPrompts:[{role:'system',content:o.sys}]}:{}).then(function(ss){return ss.prompt(prompt).then(function(t){try{ss.destroy()}catch(e){}
    return {text:t,i:K.estimate(prompt),o:K.estimate(t),cut:false,ms:Math.round(performance.now()-t0),cost:0}})})}
  if(!id)return Promise.reject(0);
  if(id==='anthropic')req=K.keys.fetch(id,'/v1/messages',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({model:m.id,max_tokens:mx,system:o.sys||undefined,messages:[{role:'user',content:prompt}]})}).then(J).then(function(j){
    return {text:(j.content||[]).filter(function(c){return c.type==='text'}).map(function(c){return c.text}).join(''),i:j.usage.input_tokens,o:j.usage.output_tokens,cut:j.stop_reason==='max_tokens'}});
  else if(id==='gemini')req=K.keys.fetch(id,'/v1beta/models/'+encodeURIComponent(m.id)+':generateContent',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({contents:[{role:'user',parts:[{text:prompt}]}],systemInstruction:o.sys?{parts:[{text:o.sys}]}:undefined,generationConfig:{maxOutputTokens:mx}})}).then(J).then(function(j){
    var c=(j.candidates||[])[0]||{},u=j.usageMetadata||{};return {text:((c.content||{}).parts||[]).filter(function(p){return !p.thought}).map(function(p){return p.text||''}).join(''),i:u.promptTokenCount||0,o:(u.candidatesTokenCount||0)+(u.thoughtsTokenCount||0),cut:c.finishReason==='MAX_TOKENS'}});
  else req=K.keys.fetch(id,'/chat/completions',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({model:oid(m),max_completion_tokens:mx,messages:(o.sys?[{role:'system',content:o.sys}]:[]).concat([{role:'user',content:prompt}])})}).then(J).then(function(j){
    var c=(j.choices||[])[0]||{},u=j.usage||{};return {text:(c.message||{}).content||'',i:u.prompt_tokens||0,o:u.completion_tokens||0,cut:c.finish_reason==='length'}});
  return req.then(function(r){r.ms=Math.round(performance.now()-t0);var p=K.eff?K.eff(m,r.i):m;r.cost=r.i*p.in/1e6+r.o*p.out/1e6;return r})},
 /* exact input tokens from the provider's count endpoint (Anthropic, Gemini) */
 count:function(m,text){var id=pid(m);
  if(id==='anthropic')return K.keys.fetch(id,'/v1/messages/count_tokens',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({model:m.id,messages:[{role:'user',content:text}]})}).then(J).then(function(j){return j.input_tokens});
  if(id==='gemini')return K.keys.fetch(id,'/v1beta/models/'+encodeURIComponent(m.id)+':countTokens',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({contents:[{parts:[{text:text}]}]})}).then(J).then(function(j){return j.totalTokens});
  return Promise.reject(0)},
 err:function(e,m){if(m&&m.p==='local')return K.t('ai_local_err');var id=pid(m)||PID[m&&m.p];return typeof e==='number'&&e>0?K.t('k_bad')+' ('+e+')':K.t('k_err',{host:HOST[id]||''})},
 stat:function(r){return K.num(r.ms)+' ms · '+K.num(r.i)+' → '+K.num(r.o)+' tok · '+K.usd(r.cost)},
 /* <details data-ai> panels: show "connect" or the live controls depending on saved keys */
 paint:function(){[].forEach.call(document.querySelectorAll('[data-ai-yes]'),function(e){e.hidden=!K.ai.any()});[].forEach.call(document.querySelectorAll('[data-ai-no]'),function(e){e.hidden=K.ai.any()})}};
window.addEventListener('apps:keys',K.ai.paint);
if(LM&&LM.availability){try{LM.availability().then(function(v){if(v&&v!=='unavailable'){K.ai.local=v;K.ai.paint();try{window.dispatchEvent(new Event('apps:keys'))}catch(e){}}},function(){})}catch(e){}}if(document.readyState!=='loading')K.ai.paint();else document.addEventListener('DOMContentLoaded',K.ai.paint);
})();
/* search: accent-free (Vietnamese-safe), every word must match, synonyms (any of our 15 languages → the English concept,
   which is in every tool's keywords), prefix and one typo (two for long words); ranked name > slug > description */
(function(){var K=window.AppKit;
var SYN={cost:'price',costs:'price',pricing:'price',prices:'price',cheap:'price',cheapest:'price',expensive:'price',gia:'price',phi:'price',preis:'price',kosten:'price',prix:'price',cout:'price',precio:'price',preco:'price',costo:'price',custo:'price',prezzo:'price',fiyat:'price',
 tokens:'token',tokenizer:'token',tokenize:'token',tok:'token',dem:'count',zahlen:'count',compteur:'count',contador:'count',contatore:'count',counter:'count',sayac:'count',
 compare:'compare',comparison:'compare',versus:'compare',vs:'compare',sanh:'compare',vergleich:'compare',vergleichen:'compare',comparer:'compare',comparar:'compare',confronto:'compare',karsilastir:'compare',bandingkan:'compare',
 context:'context',canh:'context',kontext:'context',contexte:'context',contexto:'context',contesto:'context',baglam:'context',konteks:'context',window:'context',
 cache:'caching',cached:'caching',prompts:'prompt',promt:'prompt',propmt:'prompt',agents:'agent',tac:'agent',agente:'agent',
 chatgpt:'openai',gpt:'openai',gemini:'google',bard:'google',claude:'anthropic',muse:'meta',llama:'meta',
 jailbreak:'injection',inject:'injection',security:'injection',sicherheit:'injection',securite:'injection',seguridad:'injection',toan:'injection',
 robots:'robots',crawler:'robots',crawlers:'robots',llmstxt:'llms',mcp:'mcp',video:'video',script:'video',kich:'video',ban:'video'};
var STOP={to:1,a:1,an:1,the:1,for:1,of:1,and:1,'in':1,my:1,free:1,online:1,tool:1,tools:1,app:1,how:1,cong:1,cu:1,mien:1};
function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d').replace(/[\s\-_/.,:;!?()"'«»“”·|+&]+/g,' ').trim()}
function lev(a,b,max){if(Math.abs(a.length-b.length)>max)return max+1;var pp=null,prev=[],i,j;for(j=0;j<=b.length;j++)prev[j]=j;
 for(i=1;i<=a.length;i++){var cur=[i],best=i;for(j=1;j<=b.length;j++){cur[j]=Math.min(prev[j]+1,cur[j-1]+1,prev[j-1]+(a[i-1]===b[j-1]?0:1));
  if(pp&&i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1])cur[j]=Math.min(cur[j],pp[j-2]+1);if(cur[j]<best)best=cur[j]}if(best>max)return max+1;pp=prev;prev=cur}return prev[b.length]}
function W(s){return s?s.split(' '):[]}
K.search={norm:norm,
 prep:function(name,slug,desc){var n=norm(name),sl=norm(String(slug||'').replace(/-/g,' ')),d=norm(desc);return {n:n,s:sl,d:d,nw:W(n),sw:W(sl),dw:W(n+' '+sl+' '+d)}},
 score:function(r,q){var raw=W(norm(q)),ts=raw.filter(function(w){return !STOP[w]});if(!ts.length)ts=raw;if(!ts.length)return 1;var tot=0;
  for(var k=0;k<ts.length;k++){var w=ts[k],alts=[w],best=0;if(SYN[w]&&SYN[w]!==w)alts.push(SYN[w]);
   alts.forEach(function(a,ai){var f=ai?0.8:1,b=0;
    if(r.nw.indexOf(a)>-1)b=10;else if(r.sw.indexOf(a)>-1)b=8;
    else if(r.nw.some(function(x){return x.indexOf(a)===0})||r.sw.some(function(x){return x.indexOf(a)===0}))b=a.length>=2?7:3;
    else if(r.dw.indexOf(a)>-1)b=4;else if(a.length>=3&&r.dw.some(function(x){return x.indexOf(a)===0}))b=3;
    else if(r.n.indexOf(a)>-1)b=6;else if(r.d.indexOf(a)>-1)b=2;   /* scripts without spaces (ja, th) and inner matches */
    else if(a.length>=4){var mx=a.length>=8?2:1;function near(x){return x.length>=3&&(lev(a,x,mx)<=mx||(x.length>a.length&&lev(a,x.slice(0,a.length),mx)<=mx))}
     if(r.nw.some(near)||r.sw.some(near))b=5;else if(r.dw.some(function(x){return x.length>=4&&lev(a,x,mx)<=mx}))b=2}
    if(b*f>best)best=b*f});
   if(!best)return 0;tot+=best}return tot}};
})();
/* ★ favourites (shared with the dashboard: localStorage apps:fav) */
(function(){var K=window.AppKit,FK='apps:fav';if(!window.addEventListener||!document.querySelectorAll)return;
function rd(){try{var v=JSON.parse(localStorage.getItem(FK)||'[]');return Array.isArray(v)?v:[]}catch(e){return []}}
K.favs={all:rd,has:function(id){return rd().indexOf(id)>-1},toggle:function(id){var f=rd(),i=f.indexOf(id);if(i>-1)f.splice(i,1);else f.unshift(id);try{localStorage.setItem(FK,JSON.stringify(f))}catch(e){}paint();return i<0}};
function paint(){[].forEach.call(document.querySelectorAll('[data-fav]'),function(b){b.setAttribute('aria-pressed',K.favs.has(b.getAttribute('data-fav')))})}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-fav]');if(b){var on=K.favs.toggle(b.getAttribute('data-fav'));if(K.toast)K.toast(K.t(on?'hub_fav':'d_unpin')+(on?' ★':''))}});
if(document.readyState!=='loading')paint();else document.addEventListener('DOMContentLoaded',paint);
window.addEventListener('storage',function(e){if(e.key===FK)paint()});
})();
/* micro-UX: toast stack (3.2 s, polite live region), [data-tip] popover, report-a-problem link that steps aside */
(function(){var K=window.AppKit;if(!window.addEventListener||!document.createElement)return;var box;
K.toast=function(msg){if(!box){box=document.createElement('div');box.className='toasts';box.setAttribute('role','status');box.setAttribute('aria-live','polite');document.body.appendChild(box)}
 var t=document.createElement('div');t.className='toast';t.textContent=msg;box.appendChild(t);while(box.children.length>3)box.removeChild(box.firstChild);
 setTimeout(function(){t.classList.add('out');setTimeout(function(){if(t.parentNode)t.parentNode.removeChild(t)},300)},3200)};
var tip;function hideTip(){if(tip){tip.remove();tip=null}}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-tip]');if(!b){if(tip&&!e.target.closest('.tipb'))hideTip();return}
 e.preventDefault();e.stopPropagation();if(tip&&tip._for===b){hideTip();return}hideTip();tip=document.createElement('div');tip.className='tipb';tip.setAttribute('role','tooltip');tip.id='tipb';tip.textContent=b.getAttribute('data-tip');tip._for=b;
 document.body.appendChild(tip);b.setAttribute('aria-describedby','tipb');var r=b.getBoundingClientRect(),w=Math.min(280,innerWidth-24),x=Math.max(12,Math.min(innerWidth-w-12,r.left+r.width/2-w/2));
 tip.style.width=w+'px';tip.style.left=x+'px';tip.style.top=(r.bottom+8+window.scrollY)+'px'},true);
document.addEventListener('keydown',function(e){if(e.key==='Escape')hideTip()});
var fb=document.querySelector('.fbk');if(fb){var y=window.scrollY;
 window.addEventListener('scroll',function(){var d=window.scrollY-y;y=window.scrollY;if(Math.abs(d)>4)fb.classList.toggle('aside',d>0)},{passive:true});
 document.addEventListener('focusin',function(e){if(e.target.matches&&e.target.matches('input,textarea,select,[contenteditable]'))fb.classList.add('aside')});
 document.addEventListener('focusout',function(){setTimeout(function(){var a=document.activeElement;if(!a||!a.matches||!a.matches('input,textarea,select,[contenteditable]'))fb.classList.remove('aside')},50)})}
})();
/* in-browser ML (transformers.js in a module worker, self-hosted runtime; models cached by the browser).
   K.ml.run({task, model, opts, input, args, bar, msg, mb}) -> Promise(out). bar: <progress>, msg: status element, mb: download size */
(function(){var K=window.AppKit;if(!window.Worker)return;var W=null,seq=0,cb={};
function worker(){if(!W){W=new Worker('/apps/assets/ml-worker.js?v='+((document.querySelector('script[data-mlv]')||{}).getAttribute?document.querySelector('script[data-mlv]').getAttribute('data-mlv'):'1')+'&vb='+encodeURIComponent(K.vb),{type:'module'});
 W.onmessage=function(e){var d=e.data||{},c=cb[d.id];if(c)c(d)};W.onerror=function(){Object.keys(cb).forEach(function(k){cb[k]({type:'error',msg:'worker'})});W=null}}return W}
K.ml={
 metered:function(){var c=navigator.connection;return !!(c&&(c.saveData||c.type==='cellular'||/(^|-)(2g|3g)$/.test(c.effectiveType||'')))},
 cached:function(model){if(!window.caches)return Promise.resolve(false);return caches.open('transformers-cache').then(function(c){return c.keys()}).then(function(ks){return ks.some(function(r){return r.url.indexOf('/'+model+'/')>-1})},function(){return false})},
 run:function(o){return new Promise(function(res,rej){var id=++seq,files={},bar=o.bar,msg=o.msg,t0=Date.now();
  if(bar){bar.hidden=false;bar.removeAttribute('value')}
  cb[id]=function(d){if(d.type==='progress'&&d.p&&d.p.status==='progress'&&d.p.total){files[d.p.file]=[d.p.loaded,d.p.total];var a=0,b=0;Object.keys(files).forEach(function(k){a+=files[k][0];b+=files[k][1]});
    if(bar){bar.max=b;bar.value=a}if(msg)msg.textContent=K.t('ml_dl',{a:K.num(a/1e6,0),b:K.num(Math.max(b,(o.mb||0)*1e6)/1e6,0)})}
   else if(d.type==='ready'){if(bar)bar.removeAttribute('value');if(msg)msg.textContent=K.t('ml_busy')}
   else if(d.type==='done'){delete cb[id];if(bar)bar.hidden=true;if(msg)msg.textContent=K.t('ml_ready')+' · '+K.num((Date.now()-t0)/1000,1)+' s';res(d.out)}
   else if(d.type==='error'){delete cb[id];if(bar)bar.hidden=true;if(msg)msg.textContent=K.t('ml_err');rej(new Error(d.msg))}};
  try{var tr=[];if(o.input&&o.input.buffer instanceof ArrayBuffer)tr=[o.input.buffer];worker().postMessage({id:id,task:o.task,model:o.model,opts:o.opts||{},input:o.input==null?null:o.input,args:o.args||{}},tr)}
  catch(e){delete cb[id];if(msg)msg.textContent=K.t('ml_err');rej(e)}})},
 /* paint the "downloads once (~N MB)" note + mobile-data warning into el */
 note:function(el,model,mb){if(!el)return;var rt=window.caches?caches.open('ml-runtime').then(function(c){return c.keys()}).then(function(k){return k.length>0},function(){return false}):Promise.resolve(false);
  Promise.all([K.ml.cached(model),rt]).then(function(v){var c=v[0]&&v[1];if(!v[1])mb+=14;/* + the 14 MB ONNX runtime, once for all tools */el.textContent=c?K.t('ml_cached'):K.t('ml_once',{n:mb});if(!c&&K.ml.metered()){var w=document.createElement('strong');w.className='mlwarn';w.textContent=' '+K.t('ml_cell',{n:mb});el.appendChild(w)}})}};
})();
/* file inputs: one translated drop zone for every tool. The input itself covers the zone (invisible), so click, keyboard and
   native drag-and-drop work without extra code. K.sample(inputId, fn -> File | File[] | Promise) adds a one-click example. */
(function(){var K=window.AppKit;if(!document.querySelectorAll||!window.addEventListener)return;
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
[].forEach.call(document.querySelectorAll('main .tool input[type=file]:not(.sr)'),function(i){
 var z=document.createElement('div');z.className='dz';i.parentNode.insertBefore(z,i);
 z.innerHTML='<span class="dzb" aria-hidden="true">'+esc(K.t(i.multiple?'dz_pick_many':'dz_pick'))+'</span><span class="dzh small" aria-hidden="true">'+esc(K.t('dz_drop'))+'</span><span class="dzn small" role="status"></span>';
 z.appendChild(i);var name=z.querySelector('.dzn');
 /* registered before the tool script, so the names are read even when the tool clears the input */
 i.addEventListener('change',function(){var f=i.files;if(f&&f.length)name.textContent=f.length>1?f[0].name+' +'+(f.length-1):f[0].name});
 ['dragenter','dragover'].forEach(function(t){z.addEventListener(t,function(){z.classList.add('on')})});
 ['dragleave','drop'].forEach(function(t){z.addEventListener(t,function(){z.classList.remove('on')})})});
K.setFiles=function(i,files){try{var dt=new DataTransfer();[].concat(files).forEach(function(f){dt.items.add(f)});i.files=dt.files;i.dispatchEvent(new Event('change',{bubbles:true}));return true}catch(e){return false}};
K.sample=function(id,make){var i=document.getElementById(id);if(!i)return;var b=document.createElement('button');b.type='button';b.className='chip dzs';b.setAttribute('data-sample',id);b.textContent=K.t('dz_sample');
 var z=i.closest('.dz')||i;z.parentNode.insertBefore(b,z.nextSibling);
 b.addEventListener('click',function(){b.disabled=true;Promise.resolve().then(make).then(function(f){K.setFiles(i,f)}).then(function(){b.disabled=false},function(){b.disabled=false;K.toast&&K.toast(K.t('err_js'))})})};
/* a picture drawn on a canvas, as a PNG file: sample input that needs no download and no third-party asset */
K.canvasFile=function(w,h,draw,name){return new Promise(function(res,rej){var c=document.createElement('canvas');c.width=w;c.height=h;draw(c.getContext('2d'),w,h);c.toBlob(function(b){b?res(new File([b],name,{type:'image/png'})):rej(new Error('canvas'))},'image/png')})};
})();
/* <textarea data-file>: open or drop a text / code file (read in the browser, nothing uploaded). Several files are joined. */
(function(){var K=window.AppKit;if(!document.querySelectorAll||!window.FileReader)return;var MAX=5e6;
function read(f){return new Promise(function(res,rej){var r=new FileReader();r.onload=function(){res(String(r.result))};r.onerror=rej;r.readAsText(f)})}
function load(ta,files,note){var fs=[].slice.call(files||[]),size=fs.reduce(function(a,f){return a+f.size},0);if(!fs.length)return;
 if(size>MAX){note.textContent=K.t('tf_big');return}
 Promise.all(fs.map(read)).then(function(all){var t=all.join('\n\n');if(t.indexOf('\u0000')>-1){note.textContent=K.t('tf_bin');return}
  ta.value=t;note.textContent=fs.length>1?fs[0].name+' +'+(fs.length-1):fs[0].name;ta.dispatchEvent(new Event('input',{bubbles:true}))},function(){note.textContent=K.t('tf_bin')})}
[].forEach.call(document.querySelectorAll('main .tool textarea[data-file]'),function(ta){
 var row=document.createElement('div');row.className='tfr';var b=document.createElement('label');b.className='chip tfb';b.textContent=K.t('tf_open');
 var i=document.createElement('input');i.type='file';i.multiple=true;i.className='sr';i.setAttribute('data-for',ta.id);
 i.accept='.txt,.md,.markdown,.csv,.tsv,.json,.jsonl,.yaml,.yml,.xml,.html,.css,.js,.ts,.tsx,.jsx,.py,.go,.rs,.java,.c,.h,.cpp,.rb,.php,.sh,.sql,.log,.srt,.vtt,text/*';
 b.appendChild(i);var note=document.createElement('span');note.className='small';note.setAttribute('role','status');row.appendChild(b);row.appendChild(note);ta.parentNode.insertBefore(row,ta.nextSibling);
 i.addEventListener('change',function(){load(ta,i.files,note);i.value=''});
 ta.addEventListener('dragover',function(e){if(e.dataTransfer&&[].indexOf.call(e.dataTransfer.types,'Files')>-1){e.preventDefault();ta.classList.add('on')}});
 ta.addEventListener('dragleave',function(){ta.classList.remove('on')});
 ta.addEventListener('drop',function(e){ta.classList.remove('on');if(e.dataTransfer&&e.dataTransfer.files.length){e.preventDefault();load(ta,e.dataTransfer.files,note)}})});
})();
