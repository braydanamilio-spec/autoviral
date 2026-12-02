(function(){var K=AppKit,$=K.$,$$=K.$$;
var q=$('#hq'),grid=$('#grid'),empty=$('#hempty'),cnt=$('#hcount'),cat='all',FK='apps:fav',RK='apps:recent';
function rd(k){try{var v=JSON.parse(localStorage.getItem(k));return Array.isArray(v)?v:[]}catch(e){return []}}
function wr(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var fav=rd(FK);
function norm(s){return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/đ/g,'d')}
function paint(){$$('li[data-id]',grid).forEach(function(li){var on=fav.indexOf(li.getAttribute('data-id'))>-1,b=$('.star',li);li.setAttribute('data-fav',on?'1':'');b.setAttribute('aria-pressed',on);b.textContent=on?'★':'☆';b.setAttribute('aria-label',K.t(on?'unstar':'star')+': '+li.getAttribute('data-n'))})}
function filter(){var t=norm(q.value).split(/\s+/).filter(Boolean),n=0;
 $$('li[data-id]',grid).forEach(function(li){var ok=(cat==='all'||(cat==='fav'?li.getAttribute('data-fav')==='1':li.getAttribute('data-cat')===cat))&&t.every(function(w){return norm(li.getAttribute('data-q')).indexOf(w)>-1});li.hidden=!ok;if(ok)n++});
 empty.hidden=n>0;empty.textContent=K.t(cat==='fav'&&!t.length?'hub_fav_empty':'hub_empty');cnt.textContent=K.t('hub_count',{n:n});
 try{var s={};if(q.value)s.q=q.value;if(cat!=='all')s.c=cat;K.state.set(s)}catch(e){}}
function recent(){var r=rd(RK).filter(function(id){return $('li[data-id="'+id+'"]',grid)}).slice(0,6),box=$('#hrecent');if(!r.length){box.hidden=true;return}
 box.hidden=false;$('#hrl').innerHTML=r.map(function(id){var li=$('li[data-id="'+id+'"]',grid);return '<li><a href="'+li.querySelector('a').getAttribute('href')+'">'+li.getAttribute('data-n')+'</a></li>'}).join('')}
grid.addEventListener('click',function(e){var b=e.target.closest('.star');if(!b)return;var id=b.parentNode.getAttribute('data-id'),i=fav.indexOf(id);if(i>-1)fav.splice(i,1);else fav.push(id);wr(FK,fav);paint();filter()});
$$('[data-cat-btn]').forEach(function(b){b.addEventListener('click',function(){cat=b.getAttribute('data-cat-btn');$$('[data-cat-btn]').forEach(function(x){x.setAttribute('aria-pressed',x===b)});filter()})});
q.addEventListener('input',K.debounce(filter,60));
document.addEventListener('keydown',function(e){if(e.key==='/'&&!/^(INPUT|TEXTAREA|SELECT)$/.test((document.activeElement||{}).tagName)&&!e.ctrlKey&&!e.metaKey){e.preventDefault();q.focus()}else if(e.key==='Escape'&&document.activeElement===q){q.value='';filter();q.blur()}});
var s=K.state.get();if(s.q)q.value=s.q;if(s.c){var b=$('[data-cat-btn="'+s.c+'"]');if(b)b.click()}
paint();recent();filter();
})();
