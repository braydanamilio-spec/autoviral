(function(){var K=AppKit,$=K.$,$$=K.$$;
/* /apps/ dashboard: fuzzy search, filters, sort, grid/list, pins, recents. Cards are server-rendered; this only enhances.
   localStorage keys (prefix apps:): apps:fav (pins), apps:recent (set by apps.js on tool pages), apps:dash (view + sort). */
var q=$('#hq'),grid=$('#grid'),empty=$('#hempty'),cnt=$('#hcount'),FK='apps:fav',RK='apps:recent',DK='apps:dash';
var cards=$$('li.tc',grid),total=cards.length,view='all',filt={},sort='pop';
function rd(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}}
function wr(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var fav=rd(FK,[]);if(!Array.isArray(fav))fav=[];
var rec=rd(RK,[]);if(!Array.isArray(rec))rec=[];
var pref=rd(DK,{});if(typeof pref!=='object'||!pref)pref={};
function norm(s){return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d')}
cards.forEach(function(li){li._q=norm(li.getAttribute('data-q'));li._n=norm(li.getAttribute('data-n'));li._p=K.search.prep(li.getAttribute('data-n'),li.getAttribute('data-id'),li.getAttribute('data-q'))});
/* score: whole word/substring hits rank above in-order letter matches (typo-tolerant-ish "fuzzy") */
function sub(w,s){/* letters of w in order, inside a window of at most 2x its length (catches typos like 'tokn', 'promt') */
 for(var st=s.indexOf(w[0]);st>-1;st=s.indexOf(w[0],st+1)){var i=1,j=st+1,lim=st+w.length*2;for(;j<s.length&&j<lim&&i<w.length;j++)if(s[j]===w[i])i++;if(i===w.length)return true}return false}
function score(li,ws){return K.search.score(li._p,ws.join(' '))}
function score0(li,ws){var t=0;for(var i=0;i<ws.length;i++){var w=ws[i];
 if(li._n.indexOf(w)===0)t+=6;else if(li._n.indexOf(w)>-1)t+=4;else if(li._q.indexOf(w)>-1)t+=2;else if(w.length>2&&sub(w,li._n))t+=1;else return 0}return t}
function ok(li){var id=li.getAttribute('data-id');
 if(view==='pinned'&&fav.indexOf(id)<0)return false;if(view==='recent'&&rec.indexOf(id)<0)return false;
 if(filt.off&&li.getAttribute('data-off')!=='1')return false;if(filt.sig&&li.getAttribute('data-sig')!=='1')return false;if(filt['new']&&li.getAttribute('data-st')!=='new')return false;return true}
function cmp(a,b){if(sort==='new')return (b.getAttribute('data-added')).localeCompare(a.getAttribute('data-added'))||a.getAttribute('data-rank')-b.getAttribute('data-rank');
 if(sort==='az')return a.getAttribute('data-n').localeCompare(b.getAttribute('data-n'),K.lang);return a.getAttribute('data-rank')-b.getAttribute('data-rank')}
function paintPins(root){$$('li.tc',root||document).forEach(function(li){var on=fav.indexOf(li.getAttribute('data-id'))>-1,b=$('.pin',li);li.classList.toggle('pinned',on);b.setAttribute('aria-pressed',on);b.setAttribute('aria-label',K.t(on?'d_unpin':'d_pin')+': '+li.getAttribute('data-n'))})}
function row(box,ul,ids){var list=ids.map(function(id){return cards.filter(function(c){return c.getAttribute('data-id')===id})[0]}).filter(Boolean).slice(0,4);
 ul.innerHTML='';list.forEach(function(c){var n=c.cloneNode(true);n.removeAttribute('hidden');ul.appendChild(n)});box.hidden=!list.length;paintPins(ul)}
function has(id){return cards.some(function(c){return c.getAttribute('data-id')===id})}
function snaps(){var o;try{o=JSON.parse(localStorage.getItem('apps:snap')||'{}')}catch(e){o={}}if(!o||typeof o!=='object')o={};
 cards.forEach(function(li){var s=o[li.getAttribute('data-id')],p=$('.snip',li);if(!p)return;if(s&&s.t&&s.l===K.lang){p.textContent=K.t('d_last',{s:s.t});p.hidden=false}else p.hidden=true})}
function render(){snaps();var ws=norm(q.value).split(/\s+/).filter(Boolean),shown=[];
 cards.forEach(function(li){var s=ws.length?score(li,ws):1;li._s=s;var vis=s>0&&ok(li);li.hidden=!vis;if(vis)shown.push(li)});
 var order=cards.slice().sort(function(a,b){return ws.length?(b._s-a._s)||cmp(a,b):cmp(a,b)});order.forEach(function(li){grid.appendChild(li)});
 var calm=!ws.length&&view==='all'&&!filt.off&&!filt.sig&&!filt['new'];
 row($('#dpin'),$('#pgrid'),calm?fav:[]);row($('#drec'),$('#rgrid'),calm?rec.filter(function(id){return fav.indexOf(id)<0}):[]);
 $('#npin').textContent=fav.filter(has).length;$('#nrec').textContent=rec.filter(has).length;
 empty.hidden=shown.length>0;$('p',empty).textContent=K.t(view==='pinned'&&!ws.length?'d_pinned_empty':'hub_empty');
 cnt.textContent=K.t('d_results',{n:shown.length,t:total});
 $$('.dside [data-v]').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-v')===view)});
 var s={};if(q.value)s.q=q.value;if(view!=='all')s.v=view;var f=Object.keys(filt).filter(function(k){return filt[k]});if(f.length)s.f=f.join(',');K.state.set(s)}
function setView(v){grid.setAttribute('data-view',v);$$('button[data-view]').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-view')===v)});pref.view=v;wr(DK,pref)}
/* events */
document.addEventListener('click',function(e){var p=e.target.closest('.pin');if(p){var id=p.closest('li.tc').getAttribute('data-id'),i=fav.indexOf(id);if(i>-1)fav.splice(i,1);else fav.unshift(id);wr(FK,fav);paintPins();render();return}
 var v=e.target.closest('.dside [data-v]');if(v){view=view===v.getAttribute('data-v')?'all':v.getAttribute('data-v');render();return}
 var f=e.target.closest('[data-f]');if(f){var k=f.getAttribute('data-f');filt[k]=!filt[k];f.setAttribute('aria-pressed',!!filt[k]);render();return}
 var vb=e.target.closest('button[data-view]');if(vb){setView(vb.getAttribute('data-view'));return}
 if(e.target.closest('#dclear')){q.value='';view='all';filt={};$$('[data-f]').forEach(function(b){b.setAttribute('aria-pressed','false')});render();q.focus();return}
 /* whole card is clickable (except its links and buttons) */
 var li=e.target.closest('li.tc');if(li&&!e.target.closest('a,button')){var a=$('h3 a',li);if(a)location.href=a.getAttribute('href')}});
$('#dsort').addEventListener('change',function(){sort=this.value;pref.sort=sort;wr(DK,pref);render()});
q.addEventListener('input',K.debounce(render,40));
q.addEventListener('keydown',function(e){if(e.key==='Escape'){q.value='';render();q.blur()}else if(e.key==='Enter'&&q.value){var f=cards.filter(function(c){return !c.hidden}).sort(function(a,b){return b._s-a._s})[0];if(f){e.preventDefault();location.href=$('h3 a',f).getAttribute('href')}}});
/* restore */
var s0=K.state.get();if(s0.q)q.value=s0.q;if(s0.v)view=s0.v;if(s0.f)String(s0.f).split(',').forEach(function(k){filt[k]=true;var b=$('[data-f="'+k+'"]');if(b)b.setAttribute('aria-pressed','true')});
if(pref.sort){sort=pref.sort;$('#dsort').value=sort}setView(pref.view==='list'?'list':'grid');
paintPins();render();
window.addEventListener('apps:refresh',function(){rec=rd(RK,[]);if(!Array.isArray(rec))rec=[];render()});
})();
/* quick-open drawer: the tool runs in a sandboxed same-origin iframe (?embed=1), state stays in its own localStorage/hash */
(function(){var K=AppKit,$=K.$,$$=K.$$,drw=$('#drw'),frm=$('#drwF'),tmo,cur='',blocked=false;if(!drw||!drw.showModal)return;
/* if a Content-Security-Policy forbids framing, skip the drawer and open the full page instead */
document.addEventListener('securitypolicyviolation',function(e){if(/^(frame|child)-src/.test(e.effectiveDirective||e.violatedDirective||'')){blocked=true;if(drw.open&&cur){drw.close();location.href=cur}}});
function open(li,hash){var href=$('h3 a',li).getAttribute('href');if(blocked){location.href=href;return}cur=href;
 $('#drwT').textContent=li.getAttribute('data-n');frm.title=li.getAttribute('data-n');$('#drwFull').href=href;$('#drwE2').href=href;
 $('#drwL').hidden=false;$('#drwE').hidden=true;frm.classList.remove('on');frm.src=href+'?embed=1'+(hash||'');
 clearTimeout(tmo);tmo=setTimeout(function(){if(!frm.classList.contains('on')){$('#drwL').hidden=true;$('#drwE').hidden=false}},10000);
 drw.showModal()}
K.quick=function(id){var li=$('#grid li.tc[data-id="'+id+'"]');if(li&&$('.qo',li)){open(li);return true}return false};
document.addEventListener('click',function(e){var b=e.target.closest('[data-qo]');if(b){e.preventDefault();e.stopPropagation();open(b.closest('li.tc'));return}
 if(e.target.closest('#drw [data-close]'))drw.close()},true);
/* "Open full page" keeps what the user typed: copy the iframe's current hash (state) */
$('#drwFull').addEventListener('click',function(){try{var h=frm.contentWindow.location.hash;if(h)this.href=cur+h}catch(x){}});
drw.addEventListener('click',function(e){if(e.target===drw)drw.close()});
drw.addEventListener('close',function(){frm.src='about:blank';clearTimeout(tmo);try{window.dispatchEvent(new Event('apps:refresh'))}catch(x){}});
window.addEventListener('message',function(e){if(e.origin!==location.origin||!e.data||e.source!==frm.contentWindow)return;
 if(e.data.type==='apps:ready'){frm.classList.add('on');$('#drwL').hidden=true;clearTimeout(tmo)}
 else if(e.data.type==='apps:nav'){try{var u=new URL(e.data.href,location.href);if(u.origin!==location.origin)return;var m=u.pathname.match(/\/apps\/([a-z0-9-]+)\/$/),li=m&&$('#grid li.tc[data-id="'+m[1]+'"]');if(li&&$('.qo',li)){open(li,u.hash);return}location.href=u.href}catch(x){}}});
})();

/* "AI mode ✦" badge on cards whose provider key is saved (AI connections) */
(function(){var K=AppKit;function ai(){[].forEach.call(document.querySelectorAll('.b-ai[data-ai]'),function(b){b.hidden=!(K.keys&&b.getAttribute('data-ai').split(' ').some(K.keys.has))})}
ai();window.addEventListener('apps:keys',ai);window.addEventListener('apps:refresh',ai)})();
