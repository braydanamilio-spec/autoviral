/* Free-tier "Upgrade advisor" (top of the Free-tier meters page). Modelled on GrabCast admin-capacity.js:
   per service usage vs. free limit, Watch >= 70 %, Upgrade >= 90 %, 30-day sparkline, "Check now".
   Data: pipeline/data/metrics/*.json (MET, already loaded by views3), /admin/build-stats.json (written by site/build.py),
   live GitHub API on "Check now". Anything a free API cannot read is "manual": the owner types the value from the
   provider console (kept in this browser only). No secrets, no Google Fonts, Lucide icons, site tokens. */
(function(){
var W=70,U=90,HK='av2cap:hist',MK='av2cap:manual',GHR='braydanamilio-spec/autoviral',BS=null,LIVE={},BUSY={};
Object.assign(window.IC,{
 server:'<rect width="20" height="8" x="2" y="2" rx="2" ry="2"/><rect width="20" height="8" x="2" y="14" rx="2" ry="2"/><line x1="6" x2="6.01" y1="6" y2="6"/><line x1="6" x2="6.01" y1="18" y2="18"/>',
 database:'<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5V19A9 3 0 0 0 21 19V5"/><path d="M3 12A9 3 0 0 0 21 12"/>',
 github:'<path d="M15 22v-4a4.8 4.8 0 0 0-1-3.5c3 0 6-2 6-5.5.08-1.25-.27-2.48-1-3.5.28-1.15.28-2.35 0-3.5 0 0-1 0-3 1.5-2.64-.5-5.36-.5-8 0C6 2 5 2 5 2c-.3 1.15-.3 2.35 0 3.5A5.403 5.403 0 0 0 4 9c0 3.5 3 5.5 6 5.5-.39.49-.68 1.05-.85 1.65-.17.6-.22 1.23-.15 1.85v4"/><path d="M9 18c-4.51 2-5-2-7-2"/>',
 youtube:'<path d="M2.5 17a24.12 24.12 0 0 1 0-10 2 2 0 0 1 1.4-1.4 49.56 49.56 0 0 1 16.2 0A2 2 0 0 1 21.5 7a24.12 24.12 0 0 1 0 10 2 2 0 0 1-1.4 1.4 49.55 49.55 0 0 1-16.2 0A2 2 0 0 1 2.5 17"/><path d="m10 15 5-3-5-3z"/>',
 mic:'<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" x2="12" y1="19" y2="22"/>',
 cloud:'<path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/>',
 package:'<path d="m7.5 4.27 9 5.15"/><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/><path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>',
 ext:'<path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>'});
var t=window.t,esc=window.esc,fmtNum=window.fmtNum||function(n){return Number(n).toLocaleString()};
function J(k,d){try{return JSON.parse(localStorage.getItem(k)||'null')||d}catch(e){return d}}
function Jset(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function man(k){return (J(MK,{})[k])||null}
function day(){return new Date().toISOString().slice(0,10)}
function record(k,v){if(v==null||!isFinite(v))return;var h=J(HK,{}),a=h[k]||[],d=day();if(a.length&&a[a.length-1][0]===d)a[a.length-1][1]=v;else a.push([d,v]);h[k]=a.slice(-30);Jset(HK,h)}
function hist(k){return (J(HK,{})[k]||[]).map(function(x){return x[1]})}
function sparkline(v){if(!v||v.length<2)return '';var w=72,h=20,mx=Math.max.apply(0,v),mn=Math.min.apply(0,v),r=(mx-mn)||1;
 return '<svg class="cap-spk" width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'" role="img" aria-label="'+t('cap_trend')+'"><polyline fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" points="'+v.map(function(x,i){return (i*w/(v.length-1)).toFixed(1)+','+(h-2-(x-mn)/r*(h-4)).toFixed(1)}).join(' ')+'"/></svg>'}
function stOf(pct){return pct==null?'manual':pct>=U?'upgrade':pct>=W?'watch':'ok'}
var RANK={upgrade:0,blocked:1,watch:2,manual:3,ok:4},TONE={ok:'ok',watch:'warn',upgrade:'bad',blocked:'bad',manual:''};

/* ---- services: every metric = {k,label,unit,limit,value,src,spark?} ---- */
function services(){var M=window.MET||{},q=M.quota||{},sy=M.system||{},w=M.web||{},b=BS||{},gl=LIVE.gh||{};
 function m(k,label,limit,unit,auto,src){var mv=man(k),v=auto!=null?auto:(mv?mv.v:null),s=auto!=null?(src||'auto'):(mv?'manual':'none');record(k,v);return {k:k,label:label,limit:limit,unit:unit,value:v,src:s,at:auto!=null?null:(mv&&mv.at)}}
 var pubMB=b.public_bytes!=null?b.public_bytes/1048576:null,budMB=b.budget_mb||null,gateMB=b.public_bytes!=null?b.public_bytes/1e6:null,repoMB=gl.size_kb!=null?gl.size_kb/1024:(sy.repo&&sy.repo.size_kb!=null?sy.repo.size_kb/1024:null);
 var webDay=(w.daily||[]).slice(-1)[0],estMB=webDay&&b.avg_page_kb?Math.round((+webDay.views||0)*b.avg_page_kb/1024):null;
 var S=[
  {id:'hosting',ic:'server',name:'Firebase Hosting (Spark)',free:'10 GB storage · 360 MB/day transfer (~10 GB/month)',console:'https://console.firebase.google.com/project/autoviral-studio-qk/hosting/usage',up:'https://firebase.google.com/pricing',plan:'Blaze (pay as you go): $0.026/GB storage, $0.15/GB transfer above the free quota',
   ms:[m('fh.store','Storage (deployed site)',10240,'MB',pubMB),m('fh.xfer','Transfer today (Cloudflare serves most)',360,'MB',estMB,'estimate')]},
  {id:'firestore',ic:'database',name:'Firestore (Spark)',free:'50,000 reads · 20,000 writes · 20,000 deletes per day · 1 GiB stored',console:'https://console.firebase.google.com/project/autoviral-studio-qk/firestore/usage',up:'https://firebase.google.com/pricing',plan:'Blaze: $0.06 / 100k reads above the free quota',
   ms:[m('fs.r','Reads today (whole project)',50000,'',null),m('fs.w','Writes today (whole project)',20000,'',null),m('fs.dr','Reads by this dashboard today',50000,'',window.counter?window.counter('r'):null,'estimate')]},
  {id:'github',ic:'github',name:'GitHub Actions + repo',free:'Public repo: Actions minutes are free and unlimited; repo should stay under 1 GB (hard limit 5 GB), release files < 2 GB each',console:'https://github.com/'+GHR+'/actions',up:'https://github.com/pricing',plan:'Keep the repo public (free minutes); move large media to Releases',
   ms:[m('gh.size','Repository size',1024,'MB',repoMB),m('gh.runs','Workflow runs (24 h)',null,'',gl.runs!=null?gl.runs:(sy.ci?+sy.ci.runs_24h:null))]},
  {id:'youtube',ic:'youtube',name:'YouTube Data API',free:'10,000 units/day per project (upload = 1,600 units)',console:'https://console.cloud.google.com/apis/api/youtube.googleapis.com/quotas',up:'https://support.google.com/youtube/contact/yt_api_form',plan:'Quota extension form (free, needs an audit)',
   blocked:q.youtube_api&&q.youtube_api.status==='suspended'?(q.youtube_api.note||'suspended'):null,ms:[m('yt.units','Units used today',10000,'',null)]},
  {id:'elevenlabs',ic:'mic',name:'ElevenLabs',free:'10,000 characters/month (free plan); pipeline budget EL_MONTHLY_BUDGET = 9,000',console:'https://elevenlabs.io/app/usage',up:'https://elevenlabs.io/pricing',plan:'Starter $5/month: 30,000 characters',
   ms:[m('el.chars','Characters this month',10000,'',q.elevenlabs&&q.elevenlabs.used!=null?+q.elevenlabs.used:null)]},
  {id:'cloudflare',ic:'cloud',name:'Cloudflare (Free)',free:'CDN bandwidth unmetered · Workers 100,000 requests/day · Web Analytics free',console:'https://dash.cloudflare.com/',up:'https://www.cloudflare.com/plans/',plan:'Workers Paid $5/month: 10 M requests',
   ms:[m('cf.wk','Workers requests today (contact API)',100000,'',null)]},
  {id:'budget',ic:'package',name:'CI size budget (site)',free:budMB?'Deployed site must stay under '+budMB+' MB (CI gate: tests/check_budget.py)':'Deployed site has a CI size limit (tests/check_budget.py); the number appears once build-stats.json loads',console:'https://github.com/'+GHR+'/actions/workflows/site-deploy.yml',up:'https://github.com/'+GHR+'/blob/main/docs/SITE.md',plan:'Trim images/OG files or move media to Releases before raising the budget',
   ms:[m('ci.size','Deployed site size',budMB,'MB',gateMB)]}];
 S.forEach(function(s){s.ms.forEach(function(x){x.pct=x.limit&&x.value!=null?Math.round(x.value/x.limit*100):null;x.st=x.limit?stOf(x.pct):(x.value!=null?'ok':'manual')});
  var meas=s.ms.filter(function(x){return x.pct!=null}),w2=meas.reduce(function(a,x){return RANK[x.st]<RANK[a]?x.st:a},'ok');
  s.st=s.blocked?'blocked':meas.length?w2:(s.ms.some(function(x){return x.value!=null})?'ok':'manual');s.top=s.ms.filter(function(x){return x.pct!=null}).sort(function(a,b){return b.pct-a.pct})[0]});
 return S}

function metric(x){var pct=x.pct,tone=TONE[x.st]||'',val=x.value==null?'—':fmtNum(Math.round(x.value*10)/10);
 var src=x.src==='auto'?'':'<span class="pill">'+t(x.src==='estimate'?'cap_est':x.src==='manual'?'cap_man':'cap_none')+'</span>';
 return '<div class="cap-m"><div class="cap-ml"><span>'+esc(x.label)+' '+src+sparkline(hist(x.k))+'</span><b class="mono">'+val+(x.limit?' / '+fmtNum(x.limit):'')+(x.unit?' '+x.unit:'')+(pct!=null?' · '+pct+'%':'')+'</b></div>'+
  (pct!=null?'<div class="bar '+(tone||'ok')+'" role="progressbar" aria-label="'+esc(x.label)+'" aria-valuenow="'+Math.min(100,pct)+'" aria-valuemin="0" aria-valuemax="100"><i style="width:'+Math.max(2,Math.min(100,pct))+'%"></i></div>':'')+
  (x.src==='manual'||x.src==='none'?'<button class="btn sm cap-ed" data-cap-man="'+esc(x.k)+'">'+t('cap_edit')+'</button>':'')+'</div>'}
function card(s){var b=t('cap_s_'+s.st),tone=TONE[s.st];
 return '<section class="card cap-svc '+tone+'" id="cap-'+esc(s.id)+'"><div class="cap-hd"><span class="cap-ic">'+window.ic(s.ic)+'</span><h3>'+esc(s.name)+'</h3><span class="pill '+tone+'">'+b+'</span></div>'+
  '<p class="sub cap-free">'+esc(s.free)+'</p>'+(s.blocked?'<p class="sub"><b>'+t('cap_s_blocked')+':</b> '+esc(s.blocked)+'</p>':'')+s.ms.map(metric).join('')+
  (s.st==='watch'||s.st==='upgrade'?'<p class="sub cap-rec"><b>'+t('cap_rec')+':</b> '+esc(s.plan)+'</p>':'')+
  '<div class="row cap-act"><button class="btn sm'+(BUSY[s.id]?'" aria-busy="true':'')+'" data-cap-check="'+esc(s.id)+'">'+window.ic('refresh')+t('cap_check')+'</button><a class="btn sm" target="_blank" rel="noopener noreferrer" href="'+esc(s.console)+'">'+t('cap_console')+' '+window.ic('ext')+'</a><a class="btn sm'+(s.st==='upgrade'?' pri':'')+'" target="_blank" rel="noopener noreferrer" href="'+esc(s.up)+'">'+t('cap_plan')+' '+window.ic('ext')+'</a></div></section>'}
function panel(){var S=services(),att=S.filter(function(s){return s.st==='watch'||s.st==='upgrade'||s.st==='blocked'}).sort(function(a,b){return RANK[a.st]-RANK[b.st]}),top=att[0],bad=att.some(function(s){return s.st!=='watch'});
 var sum=att.length?'<div class="alert '+(bad?'bad':'warn')+'" role="status"><b>'+att.length+'</b><span>'+t('cap_n')+'. '+t('cap_urgent')+': <b>'+esc(top.name)+'</b>'+(top.top?' · '+esc(top.top.label)+' '+top.top.pct+'%':'')+' — '+esc(top.plan)+'</span></div>':'<div class="alert ok" role="status"><b>✓</b><span>'+t('cap_ok')+'</span></div>';
 return '<div class="cap"><div class="ch"><h3>'+t('cap_title')+'</h3><span class="sub">'+t('cap_sub')+(BS&&BS.built_at?' · '+t('cap_upd')+' '+esc(BS.built_at.replace('T',' ').slice(0,16)):'')+'</span></div>'+sum+'<div class="cap-grid">'+S.map(card).join('')+'</div></div>'}

/* ---- data loads ---- */
function loadBS(){return fetch('/admin/build-stats.json',{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(j){if(j)BS=j}).catch(function(){})}
function ghLive(){return Promise.all([fetch('https://api.github.com/repos/'+GHR).then(function(r){return r.ok?r.json():null}),
 fetch('https://api.github.com/repos/'+GHR+'/actions/runs?per_page=1&created=%3E'+new Date(Date.now()-864e5).toISOString().slice(0,19)).then(function(r){return r.ok?r.json():null})]).then(function(a){LIVE.gh={size_kb:a[0]&&a[0].size,runs:a[1]&&a[1].total_count}}).catch(function(){})}
function check(id){BUSY[id]=1;window.rerender();var p=id==='github'?ghLive():(id==='hosting'||id==='budget')?loadBS():(window.loadMetrics?window.loadMetrics(true):Promise.resolve());
 return p.then(function(){delete BUSY[id];window.rerender()})}
loadBS().then(function(){window.CURPAGE&&window.CURPAGE()==='quota'&&window.rerender()});
document.addEventListener('click',function(e){var b=e.target.closest('[data-cap-check],[data-cap-man]');if(!b)return;
 if(b.dataset.capCheck){check(b.dataset.capCheck);return}
 var k=b.dataset.capMan,cur=man(k),v=window.prompt(t('cap_prompt'),cur?cur.v:'');if(v==null)return;v=parseFloat(String(v).replace(/[, ]/g,''));
 var all=J(MK,{});if(isFinite(v))all[k]={v:v,at:Date.now()};else delete all[k];Jset(MK,all);window.rerender()});
var css='.cap{margin-bottom:16px}.cap .ch{display:flex;flex-wrap:wrap;align-items:baseline;gap:8px;margin-bottom:10px}.cap .alert{margin-bottom:12px}'+
 '.cap-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:12px}.cap-svc{min-width:0}.cap-svc.warn{border-color:var(--warn)}.cap-svc.bad{border-color:var(--bad)}'+
 '.cap-hd{display:flex;align-items:center;gap:8px}.cap-hd h3{margin:0;font-size:14.5px;margin-inline-end:auto;min-width:0}.cap-ic svg{width:18px;height:18px;display:block}'+
 '.cap-free{margin:6px 0 8px;font-size:12px}.cap-m{margin:10px 0}.cap-ml{display:flex;justify-content:space-between;gap:8px;font-size:12.5px;align-items:center}.cap-ml b{white-space:nowrap}'+
 '.cap-m .bar{margin-top:4px}.cap-spk{vertical-align:middle;margin-inline-start:6px;color:var(--mut)}.cap-ed{margin-top:4px}.cap-rec{margin:8px 0 0}.cap-act{margin-top:10px;gap:6px;flex-wrap:wrap}'+
 '.cap-act .btn svg{width:14px;height:14px}.cap-act [aria-busy="true"] svg{animation:capspin 1s linear infinite}@keyframes capspin{to{transform:rotate(360deg)}}@media (max-width:520px){.cap-grid{grid-template-columns:1fr}}';
var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
var old=window.VIEWS.quota;window.VIEWS.quota=function(){return panel()+(old?old():'')};
window.CAP={services:services,check:check};
})();
