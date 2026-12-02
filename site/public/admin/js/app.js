(function(){
var $=function(i){return document.getElementById(i)},PAGES=['overview','channels','pipeline','calendar','review','quota','analytics','site','settings'],CUR='overview',P=new URLSearchParams(location.search);
function toast(m){var e=document.createElement('div');e.className='toast';e.textContent=m;e.setAttribute('role','status');document.body.appendChild(e);setTimeout(function(){e.remove()},2600)}
function buildNav(){var rv=S.vid.filter(function(v){return v.stage==='review'}).length;
 $('nav').innerHTML=PAGES.map(function(p,i){return (p==='analytics'?'<div class="sep"></div>':'')+'<a href="#'+p+'" data-p="'+p+'" class="'+(p===CUR?'on':'')+'" title="g'+(i+1)+'">'+ic(p)+'<span>'+t('nav_'+p)+'</span>'+(p==='review'&&rv?'<span class="cnt hot">'+rv+'</span>':'')+'</a>'}).join('');
 var tab=['overview','pipeline','calendar','review'];$('tabbar').innerHTML=tab.map(function(p){return '<a href="#'+p+'" data-p="'+p+'" class="'+(p===CUR?'on':'')+'">'+ic(p)+t('nav_'+p)+'</a>'}).join('')+'<a id="tab-more" role="button" tabindex="0">'+ic('more')+t('nav_more')+'</a>'}
function banner(){var d=Object.keys(S.demo).filter(function(k){return S.demo[k]}),b=$('banner');
 if(!d.length){b.classList.add('hide');return}
 b.classList.remove('hide');b.innerHTML='<span>'+t('demo_banner')+' <b class="mono">'+d.join(', ')+'</b>. '+t('demo_note')+'</span>'+(S.live?'<button class="btn sm" id="seedbtn">'+t('seed')+'</button>':'')}
function render(){buildNav();banner();
 var el=$('view');el.innerHTML=VIEWS[CUR]();$('title').textContent=t('nav_'+CUR);
 var c=el.querySelector('script[type="x/cov"]');if(c){var cv=$('calcov');if(cv)cv.textContent=t('cal_coverage')+': '+c.dataset.f+'/'+c.dataset.t+' '+t('cal_fill')}
 $('mode').textContent=(S.live?t('mode_live')+' · '+(S.user||''):t('mode_demo'));
 $('age').textContent=S.live?(S.fromCache?t('cache_age')+' · ':'')+t('reads_today')+': '+counter('r'):''}
function go(p){if(PAGES.indexOf(p)<0)p='overview';CUR=p;document.querySelector('.side').classList.remove('open');if(location.hash!=='#'+p)history.replaceState(null,'','#'+p);render();window.scrollTo(0,0)}
async function refresh(force){var b=$('refbtn');b.disabled=true;try{await loadAll(force);render();if(force)toast(t('refreshed'))}catch(e){console.warn(e);toast(String(e.code||e.message||e))}b.disabled=false}
async function boot(){
 document.documentElement.lang=LANG;
 try{var th=localStorage.getItem('avt');document.documentElement.dataset.theme=th||(matchMedia('(prefers-color-scheme: light)').matches?'light':'dark')}catch(e){document.documentElement.dataset.theme='dark'}
 $('langbtn').textContent=LANG.toUpperCase();
 try{var ls=JSON.parse(localStorage.getItem('av2settings')||'null');}catch(e){}
 if(P.get('demo')||!window.__fb){S.live=false;await loadAll();if(ls&&S.demo.settings)S.settings=ls;go((location.hash||'#overview').slice(1));return}
 var f=__fb;$('gate').style.display='grid';
 f.Au.onAuthStateChanged(f.auth,async function(u){
  if(!u){S.live=false;S.user=null;$('outbtn').classList.add('hide');$('gate').style.display='grid';$('gmsg').textContent=t('signin_msg');return}
  if(!u.emailVerified){$('gmsg').textContent=t('noaccess');f.Au.signOut(f.auth);return}
  S.user=u.email;S.live=true;$('gate').style.display='none';$('outbtn').classList.remove('hide');
  try{await loadAll()}catch(e){console.warn(e);if(e.code==='permission-denied'){S.live=false;$('gate').style.display='grid';$('gmsg').textContent=t('noaccess')+' ('+u.email+')';f.Au.signOut(f.auth);return}S.live=false;await loadAll()}
  if(ls&&S.demo.settings)S.settings=ls;
  go((location.hash||'#overview').slice(1))})}
window.signIn=async function(){var f=__fb;try{await f.Au.signInWithPopup(f.auth,new f.Au.GoogleAuthProvider())}catch(e){$('gmsg').textContent=e.code}};
/* ---------- events ---------- */
document.addEventListener('click',async function(e){var a=e.target.closest('[data-p]');
 if(a&&a.getAttribute('href')){e.preventDefault();go(a.dataset.p);return}
 var T=function(s){return e.target.closest(s)};
 if(T('#tab-more')||T('.menu-btn')){document.querySelector('.side').classList.toggle('open');return}
 if(T('#refbtn')){refresh(true);return}
 if(T('#themebtn')){toggleTheme();return}
 if(T('#langbtn')){setLang(LANG==='vi'?'en':'vi');$('langbtn').textContent=LANG.toUpperCase();render();return}
 if(T('#outbtn')){__fb.Au.signOut(__fb.auth);return}
 if(T('#seedbtn')){if(!confirm(t('seed')+'?'))return;try{await seedAll();await loadAll(true);render();toast(t('seeded'))}catch(x){toast(String(x.code||x))}return}
 var b;
 if(b=T('[data-wk]')){setWeek(+b.dataset.wk);render();return}
 if(b=T('[data-sel]')){setSel(b.dataset.sel);render();return}
 if(T('[data-golden]')){var at=$('rv-at'),v=S.vid.find(function(x){return x.id===getSel()}),d=new Date(at.value||Date.now()),tm=((S.settings.times||{})[v.format]||'19:00').split(':');d.setHours(+tm[0],+tm[1]);at.value=toLocalInput(d);return}
 if(b=T('[data-quick]')){quick(b.dataset.quick);return}
 if(b=T('[data-gorev]')){setSel(b.dataset.gorev);go('review');return}
 if(T('[data-approve]')){approve();return}
 if(T('[data-reject]')){reject();return}
 if(b=T('[data-empty]')){pickSlot(b.dataset.ch,b.dataset.day,b.dataset.slot);return}
 if(b=T('.slot.f:not(.pub)')){editVideo(b.dataset.id);return}
 if(b=T('.tk')){editVideo(b.dataset.id);return}
 if(T('[data-sitemap]')){loadSitemap();return}
 if(T('[data-savesettings]')){saveSet();return}
});
document.addEventListener('change',function(e){var f=e.target.dataset.f;if(f){FILT[f]=e.target.value;render();return}
 if(e.target.dataset.d){var v=S.vid.find(function(x){return x.id===getSel()});var d=Object.assign({},v.disclosure);d[e.target.dataset.d]=e.target.checked;patchVideo(v,{disclosure:d}).catch(function(x){toast(String(x.code||x))})}});
$('q').addEventListener('input',function(e){FILT.q=e.target.value;if(['pipeline','channels','calendar','analytics'].indexOf(CUR)>=0){var s=e.target.selectionStart;render()}});
window.addEventListener('hashchange',function(){go(location.hash.slice(1))});
/* shortcuts */
var gpend=0;document.addEventListener('keydown',function(e){var tg=e.target.tagName;if(tg==='INPUT'||tg==='TEXTAREA'||tg==='SELECT'||e.metaKey||e.ctrlKey)return;
 if(e.key==='Escape'){document.querySelectorAll('dialog[open]').forEach(function(d){d.close()});document.querySelector('.side').classList.remove('open');return}
 if(e.key==='/'){e.preventDefault();$('q').focus();return}
 if(e.key==='r'){refresh(true);return}if(e.key==='t'){toggleTheme();return}
 if(e.key==='g'){gpend=Date.now();return}
 if(gpend&&Date.now()-gpend<1500&&/[1-9]/.test(e.key)){go(PAGES[+e.key-1]);gpend=0;return}
 if((e.key==='Enter'||e.key===' ')&&e.target.classList.contains('tk')){e.preventDefault();editVideo(e.target.dataset.id)}});
function toggleTheme(){var r=document.documentElement;r.dataset.theme=r.dataset.theme==='light'?'dark':'light';try{localStorage.setItem('avt',r.dataset.theme)}catch(e){}}
/* ---------- drag & drop ---------- */
var dragId=null;
document.addEventListener('dragstart',function(e){var el=e.target.closest&&e.target.closest('[data-id]');if(!el)return;dragId=el.dataset.id;el.classList.add('drag');e.dataTransfer.setData('text/plain',dragId);e.dataTransfer.effectAllowed='move'});
document.addEventListener('dragend',function(e){dragId=null;document.querySelectorAll('.drag,.over').forEach(function(x){x.classList.remove('drag','over')})});
document.addEventListener('dragover',function(e){var z=e.target.closest&&e.target.closest('.col,.cell');if(z&&dragId){e.preventDefault();document.querySelectorAll('.over').forEach(function(x){x.classList.remove('over')});z.classList.add('over')}});
document.addEventListener('drop',async function(e){var z=e.target.closest&&e.target.closest('.col,.cell');if(!z||!dragId)return;e.preventDefault();var v=S.vid.find(function(x){return x.id===dragId});if(!v)return;
 try{
 if(z.classList.contains('col')){var st=z.dataset.stage;if(v.stage===st)return;await patchVideo(v,{stage:st});await logAct(t('log_move')+': '+v.title+' → '+t('st_'+st))}
 else{if(z.dataset.ch!==v.channel){toast(t('cal_bad'));return}
  var k=z.dataset.day,tk=v.scheduled_at?new Date(v.scheduled_at):new Date(),p=k.split('-'),nd=new Date(+p[0],+p[1]-1,+p[2],tk.getHours(),tk.getMinutes());
  if(S.vid.some(function(x){return x.id!==v.id&&x.channel===v.channel&&x.format===v.format&&x.scheduled_at&&dayKey(x.scheduled_at)===k&&x.stage!=='failed'})){toast(t('cal_full'));return}
  await patchVideo(v,{scheduled_at:nd.toISOString(),stage:v.stage==='published'?'published':'scheduled'});await logAct(t('log_resched')+': '+v.title+' → '+fmtDT(nd));toast(t('cal_moved'))}
 }catch(x){toast(String(x.code||x))}render()});
/* ---------- dialogs & actions ---------- */
function dlg(html){var d=$('dlg');d.innerHTML=html;if(!d.open)d.showModal();return d}
function pickSlot(ch,day,fm){var c=chanOf(ch),cand=S.vid.filter(function(v){return v.channel===ch&&v.format===fm&&(v.stage==='approved'||v.stage==='review'||(v.stage==='scheduled'&&!v.scheduled_at))});
 dlg('<h3>'+t('cal_pick')+'</h3><div class="sub mono">'+esc(c.name)+' · '+fm+' · '+day+'</div><div class="rlist" style="margin-top:10px">'+(cand.length?cand.map(function(v){return '<button class="ri" data-assign="'+esc(v.id)+'"><div class="tt">'+esc(v.title)+'</div>'+stPillS(v.stage)+'</button>'}).join(''):'<div class="empty">'+t('cal_nopick')+'</div>')+'</div><div class="dact"><button class="btn" onclick="this.closest(\'dialog\').close()">'+t('close')+'</button></div>');
 $('dlg').onclick=async function(e){var b=e.target.closest('[data-assign]');if(!b)return;var v=S.vid.find(function(x){return x.id===b.dataset.assign}),p=day.split('-'),tm=((S.settings.times||{})[fm]||'19:00').split(':');
  var nd=new Date(+p[0],+p[1]-1,+p[2],+tm[0],+tm[1]);if(nd<new Date()){toast(t('rv_past'));return}
  try{await patchVideo(v,{scheduled_at:nd.toISOString(),stage:'scheduled'});await logAct(t('log_resched')+': '+v.title+' → '+fmtDT(nd))}catch(x){toast(String(x.code||x))}$('dlg').close();render()}}
function stPillS(s){return '<span class="pill">'+t('st_'+s)+'</span>'}
function editVideo(id){var v=S.vid.find(function(x){return x.id===id});if(!v)return;
 dlg('<h3>'+esc(v.title)+'</h3><div class="row">'+(v.platform==='youtube'?'YouTube':'Facebook')+' · '+esc(chName2(v.channel))+' · '+v.format+' · '+stPillS(v.stage)+'</div><div class="form" style="margin-top:10px"><label>'+t('rv_publish_at')+'<input class="inp" type="datetime-local" id="ed-at" value="'+toLocalInput(v.scheduled_at)+'"></label><label>Stage<select class="sel" id="ed-st">'+STAGES.concat(['failed']).map(function(s){return '<option value="'+s+'"'+(v.stage===s?' selected':'')+'>'+t('st_'+s)+'</option>'}).join('')+'</select></label></div><div class="dact"><button class="btn" onclick="this.closest(\'dialog\').close()">'+t('cancel')+'</button><button class="btn pri" id="ed-save">'+t('save')+'</button></div>');
 $('dlg').onclick=async function(e){if(!e.target.closest('#ed-save'))return;var at=$('ed-at').value,st=$('ed-st').value,p={stage:st};if(at)p.scheduled_at=new Date(at).toISOString();else if(st!=='published')p.scheduled_at=null;
  try{await patchVideo(v,p);await logAct(t('log_resched')+': '+v.title)}catch(x){toast(String(x.code||x))}$('dlg').close();render()}}
function chName2(id){var c=chanOf(id);return c?c.name:id}
async function approve(){var v=S.vid.find(function(x){return x.id===getSel()}),d=v.disclosure||{};
 if(!(d.voice&&d.synthetic&&d.source&&d.original)){toast(t('rv_need_all'));return}
 var at=$('rv-at').value;if(!at||new Date(at)<new Date()){toast(t('rv_past'));return}
 try{await patchVideo(v,{title:$('rv-title').value,desc:$('rv-desc').value,stage:'scheduled',scheduled_at:new Date(at).toISOString(),approved_by:S.user||'demo',approved_at:new Date().toISOString()});await logAct(t('log_approve')+': '+v.title+' → '+fmtDT(at));toast(t('rv_approved'))}catch(x){toast(String(x.code||x))}render()}
async function quick(id){var v=S.vid.find(function(x){return x.id===id}),tm=((S.settings.times||{})[v.format]||'19:00').split(':'),d=new Date();d.setDate(d.getDate()+1);d.setHours(+tm[0],+tm[1],0,0);
 try{await patchVideo(v,{stage:'scheduled',scheduled_at:d.toISOString(),approved_by:S.user||'demo',approved_at:new Date().toISOString()});await logAct(t('log_approve')+': '+v.title+' → '+fmtDT(d));toast(t('rv_approved')+' · '+fmtDT(d))}catch(x){toast(String(x.code||x))}render()}
async function reject(){if(!confirm(t('rv_confirm_reject')))return;var v=S.vid.find(function(x){return x.id===getSel()});try{await patchVideo(v,{stage:'failed',scheduled_at:null});await logAct(t('log_reject')+': '+v.title);toast(t('rv_rejected'))}catch(x){toast(String(x.code||x))}render()}
async function saveSet(){var langs=[].map.call(document.querySelectorAll('[data-lang]:checked'),function(x){return x.dataset.lang}),g=function(i){return $(i).value},lk={};
 ['site','sitemap','github','studio','elevenlabs'].forEach(function(k){lk[k]=g('lk-'+k)});
 var s={cadence:{long:+g('se-l'),short:+g('se-s')},times:{long:g('se-tl'),short:g('se-ts')},languages:langs,voice:g('se-v'),links:lk};
 try{await saveSettings(s);await logAct(t('log_settings'));toast(t('se_saved'))}catch(x){toast(String(x.code||x))}render()}
async function loadSitemap(){try{var r=await fetch('/sitemap.xml',{cache:'no-store'});if(!r.ok)throw 0;var x=new DOMParser().parseFromString(await r.text(),'text/xml'),us=[].map.call(x.querySelectorAll('url'),function(u){var l=u.querySelector('loc'),m=u.querySelector('lastmod');return{url:l.textContent,lastmod:m?m.textContent:'',title:l.textContent.replace(/^https?:\/\/[^/]+/,'').replace(/\/$/,'').split('/').pop()||'home'}});
  us.sort(function(a,b){return (b.lastmod||'').localeCompare(a.lastmod||'')});S.site=Object.assign({},S.site,{sitemap_count:us.length,articles:us.slice(0,60)});toast(t('si_loaded')+' ('+us.length+')')}catch(e){toast(t('si_cors'))}render()}
boot();
})();
