/* v22: "Hom nay" (one-screen daily view) + "Tang truong" (30/60/90 milestones). Read-only: public repo JSON, same-origin probes, public GitHub API.
   No tokens, no writes. The only buttons are reload and "open a GitHub page" behind a confirm(); nothing here changes or deletes data. */
(function(){
var R=window.VIEWS,t=window.t,esc=window.esc,H=window.FLOWH,F=H.F,LN=H.LN,pill=H.pill,GH=H.GH,getJ=H.getJ,soft=H.soft;
var T=window.TODAY={d:null,loading:false,at:0};
var START='2026-12-06';
Object.assign(window.IC,{today:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',growth:'<path d="M3 17l6-6 4 4 8-8"/><path d="M15 7h6v6"/>'});
function probe(p){var t0=performance.now();return fetch(p,{cache:'no-store',redirect:'manual'}).then(function(r){return {path:p,http:r.type==='opaqueredirect'?302:r.status,ms:Math.round(performance.now()-t0)}}).catch(function(){return {path:p,http:0,ms:0}})}
window.loadToday=function(){if(window.__DEV_TODAY){T.d=window.__DEV_TODAY;T.at=Date.now();return}
 if(T.loading)return;T.loading=true;
 if(!F.d)window.loadFlow();
 Promise.all([soft(getJ('pipeline/data/metrics/system.json')),soft(getJ('pipeline/data/metrics/growth.json')),soft(getJ('pipeline/data/metrics/web.json')),soft(getJ('pipeline/data/metrics/content.json')),
  soft(getJ('https://api.github.com/repos/'+H.GHR+'/actions/workflows/seo-watch.yml/runs?per_page=1&branch=main',1)),probe('/'),probe('/vi/'),probe('/sitemap.xml'),probe('/robots.txt')
 ]).then(function(a){T.d={sys:a[0],gr:a[1],web:a[2],content:a[3],seo:a[4]&&a[4].workflow_runs&&a[4].workflow_runs[0]||null,probes:a.slice(5)}}).then(function(){T.loading=false;T.at=Date.now();if(['today','growth'].indexOf(window.CURPAGE())>=0)window.rerender()})};
function ensure(){if(!T.d&&!T.loading)window.loadToday();if(!F.d&&!F.loading&&!F.err)window.loadFlow()}
function head(){return '<div class="ch"><span class="sub">'+t('td_sub')+(T.at?' · '+window.fmtDT(new Date(T.at).toISOString()):'')+'</span><button class="btn sm fl-tap" data-flreload="1" data-tdreload="1">'+t('x076')+'</button></div>'}
function loading(){return head()+'<div class="card"><div class="empty">'+t('fl_loading')+'</div></div>'}
function go(label,url,msg){return '<button class="btn sm fl-tap" data-tdgo="'+esc(url)+'" data-tdmsg="'+esc(msg)+'">'+esc(label)+' ↗</button>'}
/* ---- alerts: pipeline alerts + site health ---- */
function extra(){var o=[],d=T.d;
 d.probes.forEach(function(p){var ok=p.http>=200&&p.http<400;if(!ok)o.push(['bad',t('td_a_probe').replace('{p}',p.path).replace('{h}',p.http||'—')])});
 var r=d.seo;if(r&&r.status==='completed'&&r.conclusion!=='success')o.push(['bad',t('td_a_seo')]);
 if(d.sys&&d.sys.status_overall==='attention')o.push(['warn',t('td_a_sys')]);
 if(d.sys&&d.sys.uptime&&d.sys.uptime.ssl&&d.sys.uptime.ssl.days_left<21)o.push(['bad',t('td_a_ssl').replace('{n}',d.sys.uptime.ssl.days_left)]);
 return o}
function alertBox(){var a=H.alerts().concat(extra());if(!a.length)return '<div class="alert ok"><b>✓</b><span>'+t('fl_all_ok')+'</span></div>';
 return '<div class="fl-alerts">'+a.sort(function(x,y){return x[0]===y[0]?0:x[0]==='bad'?-1:1}).map(function(x){return '<div class="alert '+x[0]+'" role="alert"><b>'+(x[0]==='bad'?'✕':'!')+'</b><span>'+esc(x[1])+'</span></div>'}).join('')+'</div>'}
/* ---- 9 languages x 30 days: made / passed QC / stored / scheduled + day strip ---- */
function matrix(){var cut=Date.now()-30*864e5,pl=F.d.plan||{},sl=pl.slots||[],today=new Date();today.setHours(0,0,0,0);
 var rows=LN.map(function(l){var v=F.d.videos.filter(function(x){return x.lang===l&&(Date.parse(x.updated||x.drafted_at||'')||0)>=cut}),inf=v.map(function(x){return [x,H.vInfo(x)]}),
  qc=inf.filter(function(a){var s=a[1].st,q=a[0].qc||{};return s==='done'||s==='store_pending'||a[0].stage==='final_review'||a[0].stage==='published'||(q.post&&+q.post.score>=92)}).length,
  st=inf.filter(function(a){return a[1].st==='done'||a[1].p.stored===true}).length,sc=sl.filter(function(s){return s.channel===l&&s.status&&s.status!=='empty'}).length,bad=inf.filter(function(a){return a[1].tone==='bad'}).length,
  days=new Array(30).fill(0);v.forEach(function(x){var k=Math.floor((today-new Date(Date.parse(x.updated||x.drafted_at||'')).setHours(0,0,0,0))/864e5);if(k>=0&&k<30)days[29-k]++});
  return {l:l,n:v.length,qc:qc,st:st,sc:sc,bad:bad,days:days}});
 function strip(a){return '<span class="td-strip" role="img" aria-label="'+esc(t('td_strip_a').replace('{n}',a.reduce(function(s,x){return s+x},0)))+'">'+a.map(function(n){return '<i class="'+(n>=2?'h2':n?'h1':'')+'"></i>'}).join('')+'</span>'}
 return '<section class="card"><h3>'+t('td_matrix')+'</h3><p class="sub">'+t('td_matrix_sub')+'</p><div class="fl-scroll"><table class="fl-t td-m"><thead><tr><th scope="col">'+t('fl_lang')+'</th><th scope="col">'+t('fl_p_made')+'</th><th scope="col">'+t('td_qc')+'</th><th scope="col">'+t('fl_p_stored')+'</th><th scope="col">'+t('fl_p_sched')+'</th><th scope="col">'+t('td_30d')+'</th></tr></thead><tbody>'+rows.map(function(r){
  function c(v,tone){return '<td class="mono '+(v?tone:'fl-empty')+'">'+v+'</td>'}
  return '<tr'+(r.bad?' class="fl-bad"':'')+'><th scope="row" class="mono">'+r.l+(r.bad?' <span class="pill bad" title="'+esc(t('fl_k_bad'))+'">'+r.bad+'</span>':'')+'</th><td class="mono">'+r.n+'</td>'+c(r.qc,'ok')+c(r.st,'ok')+c(r.sc,'')+'<td>'+strip(r.days)+'</td></tr>'}).join('')+'</tbody></table></div></section>'}
/* ---- things to fix now: waiting review / QC fail / store_pending, each with the reason and safe actions ---- */
function drive429(p){return /429|quota|d1-budget/i.test((p.store_note||'')+' '+(p.reason||''))}
function item(x,i,kind){var p=i.p,r=p.run||x.run_id,why=p.reason||p.store_note||'',nr='';
 if(kind==='store'&&p.store_at){var h=+(F.d.vp||{}).store_wait_hours||3,at=Date.parse(p.store_at)+h*36e5;nr=' · '+t('td_retry').replace('{t}',window.fmtDT(new Date(Math.max(at,Date.now())).toISOString()))}
 if(i.flag==='stuck')why=t('fl_stuck').replace('{h}',Math.round(i.age))+(why?' · '+why:'');
 return '<li><div><span class="mono"><b>'+esc(x.slug||x.id)+'</b> · '+esc(x.lang)+'</span> '+pill(kind==='wait'?'warn':i.tone||'warn',kind==='wait'?t('td_wait'):H.stLabel(i),p.step||'')+(drive429(p)?' '+pill('warn','Drive 429'):'')+'</div>'+
  '<div class="sub">'+esc(why||'—')+nr+'</div><div class="row fl-acts">'+(r?'<a class="btn sm fl-tap" target="_blank" rel="noopener" href="'+GH+'/actions/runs/'+esc(r)+'">Run '+esc(String(r).slice(-6))+' ↗</a>':'')+
  (kind==='wait'?'<a class="btn sm fl-tap" href="#review">'+t('td_to_review')+'</a>':'')+'<button class="btn sm fl-tap" data-tdcopy="'+esc(x.slug||x.id)+'">'+t('td_copy')+'</button></div></li>'}
function group(title,list,kind,tone){return '<h4>'+title+' '+pill(list.length?tone:'ok',String(list.length))+'</h4>'+(list.length?'<ul class="fl-list td-items">'+list.slice(0,10).map(function(a){return item(a[0],a[1],kind)}).join('')+'</ul>':'<div class="empty">'+t('td_fix_none')+'</div>')}
function fixes(){var V=F.d.videos.map(function(x){return [x,H.vInfo(x)]}),wait=V.filter(function(a){return a[0].stage==='final_review'&&a[1].st!=='store_pending'}),
 fail=V.filter(function(a){return a[1].tone==='bad'&&a[1].st!=='store_pending'}),store=V.filter(function(a){return a[1].st==='store_pending'}),is=F.d.issues,
 n429=store.filter(function(a){return drive429(a[1].p)}).length;
 var drive='<div class="fl-sw"><span>Drive</span>'+(n429?pill('warn',t('td_d429').replace('{n}',n429)):store.length?pill('warn',t('td_dpend').replace('{n}',store.length)):pill('ok',t('td_dok')))+'</div>'+(n429?'<p class="sub">'+t('td_d429_why')+'</p>':'');
 return '<section class="card"><h3>'+t('td_fix')+'</h3>'+drive+group(t('td_g_wait'),wait,'wait','warn')+group(t('td_g_fail'),fail,'fail','bad')+group(t('td_g_store'),store,'store','warn')+
  (is&&is.length?'<h4>'+t('fl_ci')+' '+pill('bad',String(is.length))+'</h4><ul class="fl-list">'+is.slice(0,8).map(function(i){return '<li><a class="fl-tap" target="_blank" rel="noopener" href="'+esc(i.html_url)+'">#'+i.number+' '+esc(i.title)+'</a></li>'}).join('')+'</ul>':'')+
  '<div class="row fl-acts">'+go(t('td_open_vp'),GH+'/actions/workflows/video-pipeline.yml',t('td_confirm_open'))+go(t('td_open_ci'),GH+'/actions?query=is%3Afailure+branch%3Amain',t('td_confirm_open'))+'</div><p class="sub">'+t('td_safe')+'</p></section>'}
/* ---- site health ---- */
function health(){var d=T.d,sys=d.sys||{},up=sys.uptime||{},r=d.seo,probes=d.probes.concat((up.probes||[]).filter(function(p){return p.path==='/admin/'}).map(function(p){return {path:p.path,http:p.http,ms:p.ms,ci:1}}));
 function row(l,tone,txt){return '<div class="fl-sw"><span>'+esc(l)+'</span>'+pill(tone,txt)+'</div>'}
 var seo=!r?row('SEO watch','','—'):r.status!=='completed'?row('SEO watch','warn',r.status):row('SEO watch',r.conclusion==='success'?'ok':'bad',r.conclusion+' · '+window.fmtDT(r.updated_at));
 return '<section class="card"><h3>'+t('td_health')+'</h3>'+probes.map(function(p){var ok=p.http>=200&&p.http<400;return row(p.path+(p.ci?' ('+t('td_probe_ci')+')':''),ok?'ok':'bad',(p.http||'—')+' · '+p.ms+' ms')}).join('')+seo+
  row(t('td_ssl'),up.ssl&&up.ssl.days_left>=21?'ok':up.ssl?'bad':'',up.ssl?up.ssl.days_left+' d':'—')+row('Google Search Console','ok',t('td_verified'))+row('Bing Webmaster','ok',t('td_verified'))+
  '<p class="sub">'+t('td_health_note')+' <a target="_blank" rel="noopener" href="'+GH+'/blob/main/docs/SEO-POLICY.md">SEO-POLICY</a></p></section>'}
R.today=function(){ensure();if(!F.d||!T.d)return F.err?head()+'<div class="alert bad"><b>✕</b><span>'+t('fl_err')+' <span class="mono">'+esc(F.err)+'</span></span></div>':loading();
 return head()+alertBox()+H.kpis()+fixes()+matrix()+H.queue()+'<div class="fl-two">'+health()+H.switches()+'</div>'+H.videoTable()};
/* ---- growth: 30/60/90 ---- */
function avg7(web){var d=web&&web.status==='ok'&&web.daily;if(!d||!d.length)return null;var l=d.slice(-7);return Math.round(l.reduce(function(s,x){return s+(+x.visits||0)},0)/l.length)}
function growth(){var g=T.d.gr||{},sm=g.summary||{},c=T.d.content||{},site=c.site||{},web=T.d.web||{},v=avg7(web),day=Math.max(0,Math.floor((Date.now()-Date.parse(START))/864e5)),
 M=[[30,1000,'2027-01-05'],[60,10000,'2027-02-04'],[90,50000,'2027-03-06']],nxt=M.filter(function(m){return m[0]>=day})[0]||M[2];
 function k(l,val,tone){return '<div class="card fl-k"><div class="sub">'+esc(l)+'</div><b class="mono '+(tone||'')+'">'+val+'</b></div>'}
 var ms='<section class="card"><h3>'+t('gr_ms')+'</h3><div class="bar" role="progressbar" aria-label="'+esc(t('gr_day'))+'" aria-valuenow="'+Math.min(90,day)+'" aria-valuemin="0" aria-valuemax="90"><i style="width:'+Math.max(2,Math.min(100,day/90*100))+'%"></i></div><p class="sub">'+t('gr_day').replace('{d}',day)+'</p><div class="fl-scroll"><table class="fl-t"><thead><tr><th scope="col">'+t('gr_col_day')+'</th><th scope="col">'+t('fl_day')+'</th><th scope="col">'+t('gr_target')+'</th><th scope="col">'+t('gr_now')+'</th><th scope="col"></th></tr></thead><tbody>'+M.map(function(m){
  var tone=v==null?'warn':v>=m[1]?'ok':m[0]>day?'':'bad',txt=v==null?t('gr_nodata'):v>=m[1]?t('gr_met'):m[0]>day?t('gr_ahead'):t('gr_behind');
  return '<tr'+(m===nxt?' class="td-next"':'')+'><th scope="row" class="mono">'+m[0]+'</th><td class="mono">'+m[2]+'</td><td class="mono">≥ '+m[1].toLocaleString()+'</td><td class="mono">'+(v==null?'—':v.toLocaleString())+'</td><td>'+pill(tone,txt)+'</td></tr>'}).join('')+'</tbody></table></div><p class="sub">'+(v==null?t('gr_web_off'):t('gr_web_on'))+'</p></section>';
 var total=3205,pages=site.pages_total,idx=k(t('gr_pages'),pages!=null?pages.toLocaleString()+' / '+total.toLocaleString():'—')+k(t('gr_indexed'),'—','warn');
 var kp='<div class="fl-kpis">'+k(t('gr_visits'),v==null?'—':v.toLocaleString(),v==null?'warn':'')+idx+k(t('gr_articles'),site.articles!=null?site.articles:'—')+k(t('gr_seo'),sm.avg_score!=null?sm.avg_score:'—',sm.below_pass?'bad':'ok')+k(t('gr_below'),sm.below_pass!=null?sm.below_pass:'—',sm.below_pass?'bad':'ok')+k(t('gr_gaps'),(g.translation_gaps||[]).length,(g.translation_gaps||[]).length?'warn':'ok')+'</div>';
 var bl=sm.by_lang||{},pl=site.pages_by_lang||{},langs=Object.keys(bl).sort(function(a,b){return (bl[a].avg_score||0)-(bl[b].avg_score||0)});
 var tb='<section class="card"><h3>'+t('gr_bylang')+'</h3><input class="fl-q" type="search" id="fl-q" placeholder="'+esc(t('fl_search'))+'" aria-label="'+esc(t('fl_search'))+'" autocomplete="off"><div class="fl-scroll"><table class="fl-t"><thead><tr><th scope="col">'+t('fl_lang')+'</th><th scope="col">'+t('gr_pgs')+'</th><th scope="col">'+t('gr_articles')+'</th><th scope="col">'+t('gr_seo')+'</th><th scope="col">'+t('gr_below')+'</th><th scope="col">'+t('fl_p_sched')+'</th></tr></thead><tbody>'+(langs.length?langs.map(function(l){var o=bl[l];return '<tr data-slug="'+esc(l.toLowerCase())+'"><th scope="row" class="mono">'+esc(l)+'</th><td class="mono">'+(pl[l]!=null?pl[l]:'—')+'</td><td class="mono">'+o.articles+'</td><td class="mono '+(o.avg_score>=85?'ok':'bad')+'">'+o.avg_score+'</td><td class="mono '+(o.below_pass?'bad':'fl-empty')+'">'+o.below_pass+'</td><td class="mono">'+o.scheduled+'</td></tr>'}).join(''):'<tr><td colspan="6" class="sub">'+t('fl_none')+'</td></tr>')+'</tbody></table></div></section>';
 var low=(g.articles||[]).slice().sort(function(a,b){return a.score-b.score}).slice(0,8),lw='<section class="card"><h3>'+t('gr_low')+'</h3>'+(low.length?'<ul class="fl-list">'+low.map(function(a){return '<li><a class="fl-tap" target="_blank" rel="noopener" href="'+esc(a.url)+'">'+esc(a.key)+'</a> '+pill(a.score>=(g.pass_mark||85)?'ok':'bad',String(a.score))+'<span class="sub"> '+esc((a.fixes||[])[0]||'')+'</span></li>'}).join('')+'</ul>':'<div class="empty">'+t('fl_none')+'</div>')+'</section>';
 var kw=((g.keywords||{}).en||[]).filter(function(x){return x.action==='new_article'}).slice(0,8),kk='<section class="card"><h3>'+t('gr_kw')+'</h3>'+(kw.length?'<ul class="fl-list">'+kw.map(function(x){return '<li><span class="mono">'+esc(x.query)+'</span> <span class="sub">· '+esc(x.seed)+' · '+x.hits+'</span></li>'}).join('')+'</ul>':'<div class="empty">'+t('fl_none')+'</div>')+'</section>';
 var tp=((web.windows||{})['28']||{}).pages||[],top=tp.length?'<section class="card"><h3>'+t('gr_top')+'</h3><ul class="fl-list">'+tp.slice(0,8).map(function(p){return '<li><span class="mono">'+esc(p.path)+'</span> <span class="sub">· '+p.views+'</span></li>'}).join('')+'</ul></section>':'';
 var links='<section class="card"><h3>'+t('gr_loop')+'</h3><ul class="fl-list"><li><a class="fl-tap" target="_blank" rel="noopener" href="'+GH+'/blob/main/docs/GROWTH-PLAN.md">GROWTH-PLAN.md</a></li><li><a class="fl-tap" target="_blank" rel="noopener" href="https://search.google.com/search-console">Google Search Console</a></li><li><a class="fl-tap" target="_blank" rel="noopener" href="https://www.bing.com/webmasters">Bing Webmaster</a></li></ul><p class="sub">'+t('gr_loop_sub')+'</p></section>';
 return ms+kp+'<div class="fl-two">'+lw+kk+'</div>'+tb+top+links}
R.growth=function(){ensure();if(!T.d)return loading();return head()+growth()};
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-tdgo],[data-tdreload],[data-tdcopy]');if(!b)return;
 if(b.dataset.tdcopy){try{navigator.clipboard.writeText(b.dataset.tdcopy);b.textContent='✓'}catch(_){}return}
 if(b.dataset.tdreload){T.d=null;window.rerender();return}
 if(window.confirm(b.dataset.tdmsg+'\n\n'+b.dataset.tdgo))window.open(b.dataset.tdgo,'_blank','noopener')});
})();
