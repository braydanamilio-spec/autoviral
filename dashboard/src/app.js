(function(){
var $=function(i){return document.getElementById(i)},PAGES=['today','growth','overview','analytics','users','inbox','reports','send','pipeline','calendar','review','radar','flow','content','channels','alerts','health','keys','quota','settings','trends'],CUR='today',P=new URLSearchParams(location.search);
function toast(m,undo){if(undo){var u=document.createElement('div');u.className='toast';u.setAttribute('role','status');u.innerHTML='<span></span> <button class="btn sm" style="margin-left:10px">'+t('x001')+'</button>';u.firstChild.textContent=m;u.querySelector('button').onclick=function(){u.remove();undo()};document.body.appendChild(u);setTimeout(function(){u.remove()},6000);return}
 var e0=0;function _t(){}var e=document.createElement('div');e.className='toast';e.textContent=m;e.setAttribute('role','status');document.body.appendChild(e);setTimeout(function(){e.remove()},2600)}
function buildNav(){var rv=S.vid.filter(function(v){return v.stage==='review'}).length;
 var bd=window.badges?window.badges():{};
 $('nav').innerHTML=window.NAVG.map(function(g){return (g[0]?'<div class="gh">'+t(g[0])+'</div>':'')+g[1].map(function(p){var i=PAGES.indexOf(p),b=bd[p];return '<a href="#'+p+'" data-p="'+p+'" class="'+(p===CUR?'on':'')+'" title="g'+(i+1)+'">'+ic(p)+'<span>'+t('nav_'+p)+'</span>'+(b&&b[0]?'<span class="cnt '+b[1]+'">'+b[0]+'</span>':'')+'</a>'}).join('')}).join('');
 var tab=['today','growth','pipeline','review'];$('tabbar').innerHTML=tab.map(function(p){return '<a href="#'+p+'" data-p="'+p+'" class="'+(p===CUR?'on':'')+'">'+ic(p)+t('nav_'+p)+'</a>'}).join('')+'<a id="tab-more" role="button" tabindex="0">'+ic('more')+t('nav_more')+'</a>'}
function banner(){var d=Object.keys(S.demo).filter(function(k){return S.demo[k]}),b=$('banner');
 if(S.loadErr){b.classList.remove('hide');b.innerHTML='<span><b>'+t('x002')+'</b> ('+esc(S.loadErr)+t('x003')+'</span>';return}
 if(!d.length||CUR!=='overview'){b.classList.add('hide');return}
 b.classList.remove('hide');b.innerHTML='<span><b>'+t('x004')+'</b> · '+d.length+' '+t('x005')+'</span>'+(S.live?'<button class="btn sm" id="seedbtn">'+t('seed')+'</button>':'')}
function render(){buildNav();banner();if(window.sysBanner)window.sysBanner();
 var el=$('view');el.innerHTML=VIEWS[CUR]();el.dataset.sec=({analytics:'traffic',users:'traffic',inbox:'traffic',reports:'sys',send:'traffic',pipeline:'video',calendar:'video',review:'video',flow:'video',content:'content',channels:'dist',alerts:'sys',health:'sys',keys:'sys',quota:'money',trends:'content',settings:'sys',overview:'home',today:'home',growth:'traffic'})[CUR]||'home';el.classList.remove('vin');void el.offsetWidth;el.classList.add('vin');$('title').textContent=t('nav_'+CUR);
 var c=el.querySelector('script[type="x/cov"]');if(c){var cv=$('calcov');if(cv)cv.textContent=t('cal_coverage')+': '+c.dataset.f+'/'+c.dataset.t+' '+t('cal_fill')}
 $('mode').textContent=(S.live?t('mode_live')+' · '+(S.user||''):t('mode_demo'));
 $('age').textContent=S.live?(S.fromCache?t('cache_age')+' · ':'')+t('reads_today')+': '+counter('r'):''}
window.CURPAGE=function(){return CUR};window.rerender=function(){render()};
function go(p){if(p==='site')p='content';if(PAGES.indexOf(p)<0)p='today';CUR=p;document.querySelector('.side').classList.remove('open');if(location.hash!=='#'+p)history.replaceState(null,'','#'+p);render();window.scrollTo(0,0)}
window.go=go;
async function refresh(force){var b=$('refbtn');b.disabled=true;try{S.loadErr=null;await loadAll(force);render();if(force)toast(t('refreshed'))}catch(e){console.warn(e);toast(String(e.code||e.message||e))}b.disabled=false}
async function boot(){
 document.documentElement.lang=LANG;
 try{var th=localStorage.getItem('theme')||localStorage.getItem('avt');document.documentElement.dataset.theme=th==='light'?'light':'dark'}catch(e){document.documentElement.dataset.theme='dark'}
 $('langbtn').textContent=LANG.toUpperCase();
 try{var ls=JSON.parse(localStorage.getItem('av2settings')||'null');}catch(e){}
 if(!window.__fb&&!window.__DEV){return}
 if(window.__DEV&&(P.get('demo')||!window.__fb)){S.live=false;await loadAll();if(ls&&S.demo.settings)S.settings=ls;go((location.hash||'#today').slice(1));return}
 var f=__fb;$('gate').style.display='grid';
 f.Au.onAuthStateChanged(f.auth,async function(u){
  if(!u){S.live=false;S.user=null;document.body.classList.remove('authed');$('outbtn').classList.add('hide');$('gate').style.display='grid';showNote();return}
  if(!u.emailVerified){lockOut('err',t('x006'),1);return}
  if(sessionExpired()){try{localStorage.removeItem('av2login')}catch(e){}lockOut('info',t('x007'),0);return}
  S.user=u.email;S.live=true;NOTE=null;showNote();$('gate').style.display='none';document.body.classList.add('authed');$('outbtn').classList.remove('hide');
  try{await loadAll()}catch(e){console.warn(e);if(e.code==='permission-denied'){S.live=false;lockOut('err',t('x008'),1);return}S.loadErr=String(e.code||e.message||e);try{var rc=JSON.parse(localStorage.getItem('av2cache')||'null');if(rc&&rc.raw&&rc.u===S.user){window.applyRaw&&window.applyRaw(rc.raw);S.fromCache=true}else window.applyRaw&&window.applyRaw({})}catch(x){window.applyRaw&&window.applyRaw({})}}
  touchSeen();
  if(ls&&S.demo.settings)S.settings=ls;
  go((location.hash||'#today').slice(1))})}
window.addEventListener('error',function(e){try{console.warn('admin error',e.message)}catch(x){}});window.addEventListener('unhandledrejection',function(e){var r=e.reason||{};if(r.code==='permission-denied')return;try{toast(t('x009')+' '+String(r.code||r.message||r).slice(0,120))}catch(x){}});
var NOTE=null,SESSION=12*3600*1000,IDLE=30*60*1000,lastAct=Date.now();['click','keydown','pointermove','scroll'].forEach(function(ev){document.addEventListener(ev,function(){lastAct=Date.now()},{passive:true})});setInterval(function(){if(S.live&&Date.now()-lastAct>IDLE){lockOut('info',t('x010'))}},60000);
function showNote(){var n=$('gnote');if(!NOTE){n.className='gnote hide';return}n.className='gnote '+NOTE[0];n.textContent=NOTE[1];$('btn-other').classList.toggle('hide',!NOTE[2])}
function lockOut(kind,text,other){try{if(text)sessionStorage.setItem('av2note',text)}catch(e){}document.body.classList.remove('authed');NOTE=[kind,text,other];showNote();$('gate').style.display='grid';if(window.__fb)__fb.Au.signOut(__fb.auth)}
window.signIn=async function(other){var f=__fb,p=new f.Au.GoogleAuthProvider();p.setCustomParameters({prompt:'select_account'});try{NOTE=null;showNote();try{await f.Au.signInWithPopup(f.auth,p)}catch(pe){if(/popup-blocked|operation-not-supported|web-storage-unsupported/.test(pe.code||'')){await f.Au.signInWithRedirect(f.auth,p);return}throw pe}try{localStorage.setItem('av2login',String(Date.now()))}catch(e){}}catch(e){NOTE=['err',t('x011')+' '+(e.code||e.message),0];showNote()}};
window.signOutUser=function(){NOTE=['neutral',t('x012'),0];try{localStorage.removeItem('av2login')}catch(e){}__fb.Au.signOut(__fb.auth)};
function sessionExpired(){try{var t=+localStorage.getItem('av2login')||0;if(!t){localStorage.setItem('av2login',String(Date.now()));return false}return Date.now()-t>SESSION}catch(e){return false}}
setInterval(function(){if(S.live&&sessionExpired()){try{localStorage.removeItem('av2login')}catch(e){}lockOut('info',t('x007'),0)}},300000);
/* ---------- events ---------- */
document.addEventListener('click',async function(e){var cl=e.target.closest('[data-close]');if(cl){var dd=cl.closest('dialog');if(dd)dd.close();return}
 var gb=e.target.closest('#gbtn');if(gb){signIn();return}
 var a=e.target.closest('[data-p]');
 if(a&&a.getAttribute('href')){e.preventDefault();go(a.dataset.p);return}
 var T=function(s){return e.target.closest(s)};
 if(T('#tab-more')||T('.menu-btn')){document.querySelector('.side').classList.toggle('open');return}
 if(T('#refbtn')){refresh(true);return}
 if(T('#themebtn')){toggleTheme();return}
 if(T('#langbtn')){setLang(LANG==='vi'?'en':'vi');$('langbtn').textContent=LANG.toUpperCase();render();return}
 if(T('#outbtn')){signOutUser();return}
 if(T('#seedbtn')){if(!confirm(t('seed')+'?'))return;try{await seedAll();await loadAll(true);render();toast(t('seeded'))}catch(x){toast(String(x.code||x))}return}
 var b;
 if(b=T('[data-ctab]')){setTab('content',b.dataset.ctab);if(b.dataset.ctab==='news'&&!window.__newsTried){window.__newsTried=1;loadNews().catch(function(e){toast(e.message)}).then(render)}render();return}
 if(T('[data-loadart]')){toast(t('x013'));loadArticles().then(function(){toast(t('x014'));render()}).catch(function(e){toast(e.message)});return}
 if(T('[data-loadnews]')){loadNews().then(function(){toast(t('x014'));render()}).catch(function(e){toast(e.message);render()});return}
 if(b=T('[data-range]')){setRange(+b.dataset.range);render();return}
 if(b=T('[data-chan]')){e.preventDefault();chanDialog(b.dataset.chan);return}
 if(b=T('[data-health]')){health(b.dataset.health);return}
 if(b=T('[data-guide]')){guide(b.dataset.guide);return}
 if(b=T('[data-editconn]')){editConn(b.dataset.editconn);return}
 if(T('[data-vunlock]')){vUnlock();return}
 if(T('[data-vlock]')){vaultState().key=null;vaultState().items=null;render();return}
 if(T('[data-vadd]')){vAdd();return}
 if(b=T('[data-vcopy]')){vCopy(b.dataset.vcopy);return}
 if(b=T('[data-vdel]')){vDel(b.dataset.vdel);return}
 if(T('[data-invite]')){invite();return}
 if(b=T('[data-revoke]')){revoke(b.dataset.revoke);return}
 if(T('[data-bootstrap]')){bootstrap();return}
 if(T('[data-moreaudit]')){moreAudit();return}
 if(T('[data-copyrules]')){navigator.clipboard&&navigator.clipboard.writeText($('rules-out').value);toast(t('x015'));return}
 if(T('#btn-other')){signIn(true);return}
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
document.addEventListener('change',function(e){if(e.target.dataset.setrole){setRole(e.target.dataset.setrole,e.target.value);return}
 if(e.target.id==='gsc-file'){gscImport(e.target.files[0]);return}
 var f=e.target.dataset.f;if(f){FILT[f]=e.target.value;render();return}
 if(e.target.dataset.d){var v=S.vid.find(function(x){return x.id===getSel()});var d=Object.assign({},v.disclosure);d[e.target.dataset.d]=e.target.checked;patchVideo(v,{disclosure:d}).catch(function(x){toast(String(x.code||x))})}});
$('q').addEventListener('input',function(e){FILT.q=e.target.value;if(['pipeline','channels','calendar','analytics'].indexOf(CUR)>=0){var s=e.target.selectionStart;render()}});
window.addEventListener('hashchange',function(){go(location.hash.slice(1))});
/* shortcuts */
document.addEventListener('keydown',function(e){if((e.metaKey||e.ctrlKey)&&e.key==='Enter'){var b=document.querySelector('#view .btn.pri:not([disabled])');if(b){e.preventDefault();b.click()}}});
function kbdHelp(){var K=[['⌘K / Ctrl K','kb_palette'],['/','kb_search'],['g 1–9','kb_go'],['r','kb_refresh'],['t','kb_theme'],['⌘↵ / Ctrl ↵','kb_primary'],['?','kb_help'],['Esc','kb_close']];
 var d=dlg('<h3 style="margin:0 0 12px">'+t('kb_title')+'</h3><div class="kbdhelp">'+K.map(function(k){return '<kbd>'+k[0]+'</kbd><span>'+t(k[1])+'</span>'}).join('')+'</div><div class="dact"><button class="btn" data-close="1">'+t('close')+'</button></div>')}
var gpend=0;document.addEventListener('keydown',function(e){var tg=e.target.tagName;if(tg==='INPUT'||tg==='TEXTAREA'||tg==='SELECT'||e.metaKey||e.ctrlKey)return;if(e.key==='?'){e.preventDefault();kbdHelp();return}
 if(e.key==='Escape'){document.querySelectorAll('dialog[open]').forEach(function(d){d.close()});document.querySelector('.side').classList.remove('open');return}
 if(e.key==='/'){e.preventDefault();$('q').focus();return}
 if(e.key==='r'){refresh(true);return}if(e.key==='t'){toggleTheme();return}
 if(e.key==='g'){gpend=Date.now();return}
 if(gpend&&Date.now()-gpend<1500&&/[1-9]/.test(e.key)){go(PAGES[+e.key-1]);gpend=0;return}
 if((e.key==='Enter'||e.key===' ')&&e.target.classList.contains('tk')){e.preventDefault();editVideo(e.target.dataset.id)}});
function toggleTheme(){var r=document.documentElement;r.dataset.theme=r.dataset.theme==='light'?'dark':'light';try{localStorage.setItem('theme',r.dataset.theme)}catch(e){}}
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
 dlg('<h3>'+t('cal_pick')+'</h3><div class="sub mono">'+esc(c.name)+' · '+fm+' · '+day+'</div><div class="rlist" style="margin-top:10px">'+(cand.length?cand.map(function(v){return '<button class="ri" data-assign="'+esc(v.id)+'"><div class="tt">'+esc(v.title)+'</div>'+stPillS(v.stage)+'</button>'}).join(''):'<div class="empty">'+t('cal_nopick')+'</div>')+'</div><div class="dact"><button class="btn" data-close="1">'+t('close')+'</button></div>');
 $('dlg').onclick=async function(e){var b=e.target.closest('[data-assign]');if(!b)return;var v=S.vid.find(function(x){return x.id===b.dataset.assign}),p=day.split('-'),tm=((S.settings.times||{})[fm]||'19:00').split(':');
  var nd=new Date(+p[0],+p[1]-1,+p[2],+tm[0],+tm[1]);if(nd<new Date()){toast(t('rv_past'));return}
  try{await patchVideo(v,{scheduled_at:nd.toISOString(),stage:'scheduled'});await logAct(t('log_resched')+': '+v.title+' → '+fmtDT(nd))}catch(x){toast(String(x.code||x))}$('dlg').close();render()}}
function stPillS(s){return '<span class="pill">'+t('st_'+s)+'</span>'}
function editVideo(id){var v=S.vid.find(function(x){return x.id===id});if(!v)return;
 if(v.src==='review'&&v.stage!=='scheduled'){window.openReview(v.rid);return}
 dlg('<h3>'+esc(v.title)+'</h3><div class="row">'+(v.platform==='youtube'?'YouTube':'Facebook')+' · '+esc(chName2(v.channel))+' · '+v.format+' · '+stPillS(v.stage)+'</div><div class="form" style="margin-top:10px"><label>'+t('rv_publish_at')+'<input class="inp" type="datetime-local" id="ed-at" value="'+toLocalInput(v.scheduled_at)+'"></label><label'+(v.src==='review'?' hidden':'')+'>'+t('rv4_state')+'<select class="sel" id="ed-st">'+STAGES.concat(['failed']).map(function(s){return '<option value="'+s+'"'+(v.stage===s?' selected':'')+'>'+t('st_'+s)+'</option>'}).join('')+'</select></label></div><div class="dact"><button class="btn" data-close="1">'+t('cancel')+'</button><button class="btn pri" id="ed-save">'+t('save')+'</button></div>');
 $('dlg').onclick=async function(e){if(!e.target.closest('#ed-save'))return;var at=$('ed-at').value,st=$('ed-st').value,p={stage:st};if(at)p.scheduled_at=new Date(at).toISOString();else if(st!=='published')p.scheduled_at=null;
  try{await patchVideo(v,p);await logAct(t('log_resched')+': '+v.title)}catch(x){toast(String(x.code||x))}$('dlg').close();render()}}
function chName2(id){var c=chanOf(id);return c?c.name:id}
async function approve(){var v=S.vid.find(function(x){return x.id===getSel()}),d=v.disclosure||{};
 if(!(d.voice&&d.synthetic&&d.source&&d.original)){toast(t('rv_need_all'));return}
 var at=$('rv-at').value;if(!at||new Date(at)<new Date()){toast(t('rv_past'));return}
 try{await patchVideo(v,{title:$('rv-title').value,desc:$('rv-desc').value,stage:'scheduled',scheduled_at:new Date(at).toISOString(),approved_by:S.user||'demo',approved_at:new Date().toISOString()});await logAct(t('log_approve')+': '+v.title+' → '+fmtDT(at));toast(t('rv_approved'))}catch(x){toast(String(x.code||x))}render()}
async function quick(id){var v=S.vid.find(function(x){return x.id===id}),tm=((S.settings.times||{})[v.format]||'19:00').split(':'),d=new Date();d.setDate(d.getDate()+1);d.setHours(+tm[0],+tm[1],0,0);
 var prev={stage:v.stage,scheduled_at:v.scheduled_at||null};try{await patchVideo(v,{stage:'scheduled',scheduled_at:d.toISOString(),approved_by:S.user||'demo',approved_at:new Date().toISOString()});await logAct(t('log_approve')+': '+v.title+' → '+fmtDT(d));toast(t('rv_approved')+' · '+fmtDT(d),async function(){try{await patchVideo(v,prev);await logAct(t('x016')+' '+v.title)}catch(x){}render()})}catch(x){toast(String(x.code||x))}render()}
async function reject(){if(!confirm(t('rv_confirm_reject')))return;var v=S.vid.find(function(x){return x.id===getSel()});try{await patchVideo(v,{stage:'failed',scheduled_at:null});await logAct(t('log_reject')+': '+v.title);toast(t('rv_rejected'))}catch(x){toast(String(x.code||x))}render()}
async function saveSet(){var langs=[].map.call(document.querySelectorAll('[data-lang]:checked'),function(x){return x.dataset.lang}),g=function(i){return $(i).value},lk={};
 ['site','sitemap','github','studio','elevenlabs'].forEach(function(k){lk[k]=g('lk-'+k)});
 var s={cadence:{long:+g('se-l'),short:+g('se-s')},times:{long:g('se-tl'),short:g('se-ts')},languages:langs,voice:g('se-v'),links:lk};
 try{await saveSettings(s);await logAct(t('log_settings'));toast(t('se_saved'))}catch(x){toast(String(x.code||x))}render()}
async function loadSitemap(){try{var r=await fetch('/sitemap.xml',{cache:'no-store'});if(!r.ok)throw 0;var x=new DOMParser().parseFromString(await r.text(),'text/xml'),us=[].map.call(x.querySelectorAll('url'),function(u){var l=u.querySelector('loc'),m=u.querySelector('lastmod');return{url:l.textContent,lastmod:m?m.textContent:'',title:l.textContent.replace(/^https?:\/\/[^/]+/,'').replace(/\/$/,'').split('/').pop()||'home'}});
  us.sort(function(a,b){return (b.lastmod||'').localeCompare(a.lastmod||'')});S.site=Object.assign({},S.site,{sitemap_count:us.length,articles:us.slice(0,60)});toast(t('si_loaded')+' ('+us.length+')')}catch(e){toast(t('si_cors'))}render()}
/* ---------- v3 actions ---------- */
function touchSeen(){try{var me=(S.user||'').toLowerCase();if(S.live&&!S.demo.admins&&S.admins.some(function(x){return (x.email||x.id).toLowerCase()===me})){var f=__fb;f.F.setDoc(f.F.doc(f.db,'admins',me),{last_seen:new Date().toISOString()},{merge:true})}}catch(e){}}
function say(x){toast(String(x&&x.message||x.code||x))}
function chanDialog(id){var c=chanOf(id);if(!c)return;var vs=S.vid.filter(function(v){return v.channel===id}),last=vs.filter(function(v){return v.stage==='published'}).slice(0,3),nxt=vs.filter(function(v){return v.stage==='scheduled'&&v.scheduled_at}).sort(function(a,b){return new Date(a.scheduled_at)-new Date(b.scheduled_at)}).slice(0,5),cn=S.conn[(c.platform==='youtube'?'youtube-':'facebook-')+c.lang]||{},st=cn.status||'missing',sl={ok:'ok',missing:'bad',expiring:'warn',expired:'bad'}[st]||'warn';
 dlg('<h3>'+UI.plat(c.platform)+' '+esc(c.name)+'</h3><div class="sub mono">'+esc(c.handle||'')+' · '+esc(c.lang)+'</div><div class="row" style="margin:10px 0"><span class="pill '+sl+'">token: '+st+'</span><span class="pill '+({active:'ok',error:'bad'}[c.status]||'warn')+'">'+t('ch_status_'+(c.status||'pending'))+'</span></div><div class="grid g2"><div><div class="sub">'+t('x017')+'</div>'+(last.length?last.map(function(v){return '<div style="padding:4px 0">'+esc(v.title)+' <span class="sub mono">'+fmtDT(v.published_at)+'</span></div>'}).join(''):'<div class="sub">—</div>')+'</div><div><div class="sub">'+t('x018')+'</div>'+(nxt.length?nxt.map(function(v){return '<div style="padding:4px 0"><span class="mono">'+fmtDT(v.scheduled_at)+'</span> '+esc(v.title)+'</div>'}).join(''):'<div class="sub">—</div>')+'</div></div><div class="dact"><a class="btn" target="_blank" rel="noopener" href="'+su(c.url||'#')+t('x019')+'</a>'+(c.platform==='youtube'?'<a class="btn" target="_blank" rel="noopener" href="https://studio.youtube.com">Studio ↗</a>':'')+'<button class="btn pri" data-close="1">'+t('close')+'</button></div>')}
async function saveConn(id,patch){var cur=S.conn[id]||{};S.conn[id]=Object.assign({},cur,patch);if(S.live&&!S.demo.conn){await fsSet('connections',id,patch,true)}}
async function health(id){var c=INTEG().find(function(x){return x.id===id}),ok=null,msg='';
 try{if(c.health==='github'){var r=await fetch('https://api.github.com/repos/braydanamilio-spec/autoviral');ok=r.ok;msg=r.ok?t('x020'):t('x021')+' '+r.status}else if(c.health==='firebase'){ok=S.live;msg=S.live?t('x022'):t('x023')}else{msg=t('x024')+id+t('x025')}}catch(e){ok=false;msg=t('x026')+' '+e.message}
 toast(msg);if(ok!==null&&can('admin')){try{await saveConn(id,{checked_at:new Date().toISOString(),status:ok?'ok':'missing'});await logAct(t('x027')+' '+c.name+': '+(ok?'OK':t('x028')),'health',id)}catch(e){say(e)}render()}}
function guide(id){var c=INTEG().find(function(x){return x.id===id});dlg('<h3>'+esc(c.name)+'</h3><ol class="steps">'+c.steps.map(function(s){return '<li>'+esc(s)+'</li>'}).join('')+'</ol><p class="sub">'+t('x029')+'</p><div class="dact"><a class="btn pri" target="_blank" rel="noopener" href="'+su(c.create)+t('x030')+'</a><button class="btn" data-close="1">'+t('close')+'</button></div>')}
function editConn(id){var m=S.conn[id]||{},c=INTEG().find(function(x){return x.id===id});dlg('<h3>'+esc(c.name)+'</h3><div class="form"><label>'+t('x031')+'<select class="sel" id="ec-st">'+['ok','missing'].map(function(s){return '<option'+(m.status===s?' selected':'')+'>'+s+'</option>'}).join('')+'</select></label><div class="frow"><label>'+t('x032')+(m.created_at||'').slice(0,10)+'"></label><label>'+t('x033')+(m.expires_at||'').slice(0,10)+'"></label></div><label>'+t('x034')+esc((m.scopes||c.scopes||[]).join(', '))+'"></label><label>'+t('x035')+esc(m.note||'')+'"></label></div><div class="dact"><button class="btn" data-close="1">'+t('cancel')+'</button><button class="btn pri" id="ec-save">'+t('save')+'</button></div>');
 $('dlg').onclick=async function(e){if(!e.target.closest('#ec-save'))return;var n=$('ec-n').value;if(/(sk-|AIza|gsk_|EAA|ya29\.|xox|ghp_)/.test(n)){toast(t('x036'));return}try{await saveConn(id,{status:$('ec-st').value,created_at:$('ec-c').value?new Date($('ec-c').value).toISOString():null,expires_at:$('ec-e').value?new Date($('ec-e').value).toISOString():null,scopes:$('ec-s').value.split(',').map(function(x){return x.trim()}).filter(Boolean),note:n});await logAct(t('x037')+' '+c.name,'conn',id)}catch(x){say(x)}$('dlg').close();render()}}
/* vault */
var MEM={};async function vStore(){if(S.live&&!S.demo.admins){return await fsList('vault',60)}return Object.keys(MEM).map(function(k){return Object.assign({id:k},MEM[k])})}
async function vPut(id,o){if(S.live&&!S.demo.admins){await fsSet('vault',id,o)}else MEM[id]=o}
async function vRm(id){if(S.live&&!S.demo.admins){await fsDel('vault',id)}else delete MEM[id]}
function vUnlock(){dlg('<h3>'+t('x038')+'</h3><div class="form"><label>Passphrase<input class="inp" type="password" id="vp1" autocomplete="off"></label><label id="vp2l" class="hide">'+t('x039')+'<input class="inp" type="password" id="vp2" autocomplete="off"></label></div><p class="sub">'+t('x040')+'</p><div class="dact"><button class="btn" data-close="1">'+t('cancel')+'</button><button class="btn pri" id="vp-go">'+t('x041')+'</button></div>');
 $('dlg').onclick=async function(e){if(!e.target.closest('#vp-go'))return;var p=$('vp1').value;if(p.length<8){toast(t('x042'));return}
  try{var items=await vStore(),meta=items.find(function(x){return x.id==='_meta'});
   if(!meta){if($('vp2l').classList.contains('hide')){$('vp2l').classList.remove('hide');toast(t('x043'));return}
    if($('vp2').value!==p){toast(t('x044'));return}var salt=Vault.newSalt(),key=await Vault.derive(p,salt),chk=await Vault.encrypt(key,'ok');meta={salt:salt,check:chk,created_at:new Date().toISOString()};await vPut('_meta',meta);items=[];await logAct(t('x045'),'vault','_meta')}
   var key2=await Vault.derive(p,meta.salt);try{await Vault.decrypt(key2,meta.check.iv,meta.check.ct)}catch(x){toast(t('y004'));return}
   var vs=vaultState();vs.key=key2;vs.meta=meta;vs.items=items.filter(function(x){return x.id!=='_meta'});$('dlg').close();render()}catch(x){say(x)}}}
function vAdd(){dlg('<h3>'+t('x046')+'</h3><div class="form"><label>'+t('x047')+'<input class="inp" id="va-l" placeholder="vd: ElevenLabs API key"></label><label>'+t('x048')+'<input class="inp" id="va-p" placeholder="elevenlabs"></label><label>'+t('x049')+'<input class="inp" type="password" id="va-v" autocomplete="off"></label></div><div class="dact"><button class="btn" data-close="1">'+t('cancel')+'</button><button class="btn pri" id="va-go">'+t('x050')+'</button></div>');
 $('dlg').onclick=async function(e){if(!e.target.closest('#va-go'))return;var l=$('va-l').value.trim(),val=$('va-v').value;if(!l||!val){toast(t('x051'));return}
  try{var enc=await Vault.encrypt(vaultState().key,val);$('va-v').value='';var id='k'+Date.now().toString(36),o={label:l,provider:$('va-p').value.trim(),iv:enc.iv,ct:enc.ct,created_at:new Date().toISOString()};await vPut(id,o);vaultState().items.push(Object.assign({id:id},o));await logAct(t('x052')+' '+l,'vault',id);$('dlg').close();render()}catch(x){say(x)}}}
async function vCopy(id){try{var it=vaultState().items.find(function(x){return x.id===id}),pt=await Vault.decrypt(vaultState().key,it.iv,it.ct);await navigator.clipboard.writeText(pt);pt=null;toast(t('x053'));setTimeout(function(){navigator.clipboard.writeText('').catch(function(){})},30000);logAct(t('x054')+' '+it.label,'vault-copy',id)}catch(x){say(x)}}
async function vDel(id){var it=vaultState().items.find(function(x){return x.id===id});if(!confirm(t('x055')+it.label+t('x056')))return;try{await vRm(id);vaultState().items=vaultState().items.filter(function(x){return x.id!==id});await logAct(t('x057')+' '+it.label,'vault-del',id)}catch(x){say(x)}render()}
/* users */
async function invite(){var em=$('inv-email').value.trim().toLowerCase(),role=$('inv-role').value;if(S.bootstrap){toast(t('z_boot_first'));return}if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)){toast(t('x058'));return}
 try{var o={email:em,role:role,status:'invited',invited_by:S.user||'demo',created_at:new Date().toISOString()};if(S.live&&!S.demo.admins)await fsSet('admins',em,o);S.admins=S.admins.filter(function(x){return (x.email||x.id)!==em}).concat([Object.assign({id:em},o)]);await logAct(t('x059')+' '+em+' ('+role+')','invite',em);toast(t('x060'))}catch(x){say(x)}render()}
async function setRole(id,role){if(role!=='owner'&&window.lastOwner(id)){toast(t('z_last_owner'));render();return}try{if(S.live&&!S.demo.admins)await fsSet('admins',id,{role:role},true);var a=S.admins.find(function(x){return x.id===id});a.role=role;await logAct(t('x061')+' '+id+' → '+role,'role',id)}catch(x){say(x)}render()}
async function revoke(id){if(window.lastOwner(id)){toast(t('z_last_owner'));return}if(!confirm(t('x062')+' '+id+'?'))return;try{if(S.live&&!S.demo.admins)await fsDel('admins',id);S.admins=S.admins.filter(function(x){return x.id!==id});await logAct(t('x063')+' '+id,'revoke',id);toast(t('x064'))}catch(x){say(x)}render()}
async function bootstrap(){var me=(S.user||'').toLowerCase();try{await fsSet('admins',me,{email:me,role:'owner',status:'active',created_at:new Date().toISOString()});S.bootstrap=false;S.demo.admins=false;S.admins=[{id:me,email:me,role:'owner',status:'active'}];toast(t('x065'))}catch(x){say(x)}render()}
async function moreAudit(){try{if(S.live){S.act=await fsList('activity',100,'at')}else toast(t('x023'));}catch(x){say(x)}render()}
async function gscImport(f){if(!f)return;try{var g=parseGscCsv(await f.text());S.analytics=Object.assign({},S.analytics,{gsc:g,updated_at:new Date().toISOString()});if(S.live&&!S.demo.analytics)await fsSet('analytics','summary',{gsc:g,updated_at:S.analytics.updated_at},true);await logAct(t('x066')+g.queries.length+' '+t('x067'),'gsc','summary');toast(t('x068'))}catch(x){say(x)}render()}
boot();
})();
