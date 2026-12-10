/* v21: Pipeline A-Z - read-only status of the whole automation (video pipeline x language, script queue, 30-day progress, 90-day web calendar,
   open ci-failure issues, build size, publish switches). Public repo JSON + /admin/flow.json + public GitHub issues API. No tokens, no writes, no switch buttons. */
(function(){
var R=window.VIEWS,t=window.t,esc=window.esc,GHR='braydanamilio-spec/autoviral',GH='https://github.com/'+GHR,RAW='https://raw.githubusercontent.com/'+GHR+'/main/';
var LN=['vi','en','pt-BR','de','fr','es','id','hi','ja'];
var F=window.FLOW={d:null,err:null,loading:false,at:0,lang:'',sel:''};
Object.assign(window.IC,{flow:'<circle cx="6" cy="6" r="3"/><circle cx="18" cy="18" r="3"/><path d="M9 6h6a3 3 0 0 1 3 3v6"/><path d="m15 12 3 3 3-3"/>'});
function getJ(u,abs){return fetch(abs?u:RAW+u+'?t='+Math.floor(Date.now()/12e4),{cache:'no-store'}).then(function(r){if(r.status===404)return null;if(!r.ok)throw new Error(u+' HTTP '+r.status);return r.json()})}
function soft(p){return p.catch(function(){return null})}
window.loadFlow=function(){if(window.__DEV_FLOW){F.d=window.__DEV_FLOW;F.loading=false;F.at=Date.now();return}
 if(F.loading)return;F.loading=true;F.err=null;
 Promise.all([getJ('pipeline/data/review/videos.json'),soft(getJ('config/video_pipeline.json')),soft(getJ('pipeline/data/schedule/plan.json')),soft(getJ('config/auto_publish.json')),soft(getJ('config/web_publish.json')),
  soft(getJ('pipeline/data/review/pipeline-status.json')),soft(getJ('/admin/flow.json',1)),soft(getJ('/admin/build-stats.json',1)),soft(getJ('https://api.github.com/repos/'+GHR+'/issues?labels=ci-failure&state=open&per_page=30',1))
 ]).then(function(a){F.d={videos:(a[0]&&a[0].items)||[],vp:a[1]||{},plan:a[2]||{},ap:a[3]||{},wp:a[4]||{},st:a[5],flow:a[6],bs:a[7],issues:Array.isArray(a[8])?a[8].filter(function(i){return !i.pull_request}):null}}).catch(function(e){F.err=String(e.message||e)}).then(function(){F.loading=false;F.at=Date.now();if(window.CURPAGE&&['flow','today','growth'].indexOf(window.CURPAGE())>=0)window.rerender()})};
function hrs(iso){var d=Date.parse(iso||'');return isNaN(d)?null:(Date.now()-d)/36e5}
function pill(tone,txt,title){return '<span class="pill '+tone+'"'+(title?' title="'+esc(title)+'"':'')+'>'+esc(txt)+'</span>'}
function sc(v){return v==null||v===''?'—':(+v).toFixed(1)}
/* ---- per-video status ---- */
var BAD={qc_failed:1,blocked:1,infra_retry:1};
function vInfo(x){var p=x.pipe||{},st=p.state||'',vp=(F.d&&F.d.vp)||{},stuck=+vp.stuck_hours||6,storeAlert=+vp.store_alert_hours||26,age=hrs(p.since),tone='',flag='';
 if(st==='done'||x.stage==='final_review')tone='ok';
 if(BAD[st]){tone='bad';flag=st}
 else if(p.alert){tone='bad';flag='alert'}
 else if((st==='draft_running'||st==='voice_running')&&age!=null&&age>stuck){tone='bad';flag='stuck'}
 else if(st==='store_pending'){var sa=hrs(p.store_since);tone=sa!=null&&sa>storeAlert?'bad':'warn';flag=tone==='bad'?'store_late':'store'}
 else if(st)tone='';
 return {p:p,st:st||(x.stage||'draft_silent'),tone:tone,flag:flag,age:age}}
function stLabel(i){var k='fl_s_'+i.st;var v=t(k);return v===k?i.st:v}
function scoreCell(x,i){var q=x.qc||{},dr=q.draft||{},pre=q.pre||{},po=(i.p.scores&&i.p.scores.post)!=null?i.p.scores.post:(q.post&&q.post.score);
 function c(l,v,ok){return '<span class="pill '+(v==null?'':ok?'ok':'bad')+'">'+l+' '+sc(v)+'</span>'}
 return c('PRE',pre.score,pre.pass!==false&&+pre.score>=92)+' '+c(t('fl_draft'),dr.total,+dr.total>=92)+' '+c('POST',po,+po>=92)}
function runCell(x,i){var r=i.p.run||x.run_id;return r?'<a class="mono" target="_blank" rel="noopener" href="'+GH+'/actions/runs/'+esc(r)+'">'+esc(String(r).slice(-6))+'</a>':'—'}
function reasonCell(i){var p=i.p,m=p.reason||p.store_note||'';if(i.flag==='stuck')m=t('fl_stuck').replace('{h}',Math.round(i.age))+(m?' · '+m:'');return m?'<span class="sub">'+esc(m)+'</span>':'<span class="sub">—</span>'}
/* ---- alerts ---- */
function alerts(){var d=F.d,out=[],bad=[],V=d.videos.map(function(x){return [x,vInfo(x)]});
 V.forEach(function(a){if(a[1].tone==='bad'){var k=a[1].flag==='store_late'?'store':a[1].flag==='stuck'?'stuck':'fail';var g=bad.filter(function(x){return x.k===k})[0];if(!g){g={k:k,ids:[]};bad.push(g)}g.ids.push(a[0].id)}}); bad.forEach(function(g){var n=g.ids.length;out.push(['bad',t('fl_a_'+g.k).replace('{id}',g.ids.slice(0,3).join(', ')+(n>3?' +'+(n-3):''))])});
 var bs=d.bs;if(bs&&bs.public_bytes!=null&&bs.budget_mb){var pct=bs.public_bytes/1e6/bs.budget_mb*100;if(pct>=90)out.push(['bad',t('fl_a_build').replace('{p}',Math.round(pct)).replace('{m}',bs.budget_mb)]);else if(pct>=80)out.push(['warn',t('fl_a_build80').replace('{p}',Math.round(pct))])}
 if(d.issues&&d.issues.length)out.push(['bad',t('fl_a_ci').replace('{n}',d.issues.length)]);
 if(d.ap&&d.ap.stop)out.push(['warn',t('fl_a_stop')]);
 if(d.vp&&d.vp.enabled===false)out.push(['warn',t('fl_a_vpoff')]);
 var inv=(d.plan&&d.plan.inventory)||{},empty=LN.filter(function(l){return inv[l]&&!inv[l].approved_long&&!inv[l].approved_short});if(empty.length===LN.length)out.push(['warn',t('fl_a_inv')]);
 var fl=d.flow;if(fl&&fl.langs){var low=['vi','en'].filter(function(l){var g=fl.langs[l];if(!g)return false;var n=0;Object.keys(g.days).forEach(function(k){if((Date.parse(k)-Date.parse(fl.start))/864e5<14)n++});return n<3});if(low.length)out.push(['warn',t('fl_a_web').replace('{l}',low.join(', '))])}
 return out}
function alertBox(){var a=alerts();if(!a.length)return '<div class="alert ok"><b>✓</b><span>'+t('fl_all_ok')+'</span></div>';
 return '<div class="fl-alerts">'+a.sort(function(x,y){return x[0]===y[0]?0:x[0]==='bad'?-1:1}).map(function(x){return '<div class="alert '+x[0]+'" role="alert"><b>'+(x[0]==='bad'?'✕':'!')+'</b><span>'+esc(x[1])+'</span></div>'}).join('')+'</div>'}
/* ---- switches (display only) ---- */
function sw(label,on,note,invert){var tone=on===null?'':(on!==!!invert)?'ok':'';var txt=on===null?'—':on?t('fl_on'):t('fl_off');return '<div class="fl-sw"><span>'+esc(label)+(note?'<span class="sub"> '+esc(note)+'</span>':'')+'</span>'+pill(tone,txt)+'</div>'}
function switches(){var d=F.d,ap=d.ap||{},wp=d.wp||{},vp=d.vp||{},pl=d.plan||{};
 return '<section class="card"><h3>'+t('fl_switches')+'</h3>'+
  sw(t('fl_sw_vp'),vp.enabled==null?null:!!vp.enabled)+sw(t('fl_sw_shorts'),vp.shorts&&vp.shorts.enabled!=null?!!vp.shorts.enabled:null)+
  sw(t('fl_sw_ap'),ap.enabled==null?null:!!ap.enabled)+sw(t('fl_sw_stop'),ap.stop==null?null:!!ap.stop,'',true)+sw(t('fl_sw_owner'),ap.owner_ok==null?false:!!ap.owner_ok)+sw(t('fl_sw_test'),ap.private_test_ok==null?false:!!ap.private_test_ok)+
  sw(t('fl_sw_web'),wp.enabled==null?null:!!wp.enabled)+sw(t('fl_sw_plan'),pl.dry_run==null?null:!pl.dry_run,pl.dry_run?t('fl_dry'):'')+
  '<p class="sub">'+t('fl_sw_note')+'</p></section>'}
/* ---- KPIs ---- */
function kpis(){var d=F.d,V=d.videos.map(vInfo),inflight=V.filter(function(i){return i.st==='draft_running'||i.st==='voice_running'}).length,bad=V.filter(function(i){return i.tone==='bad'}).length,sp=V.filter(function(i){return i.st==='store_pending'}).length,done=V.filter(function(i){return i.st==='done'}).length,bs=d.bs,pct=bs&&bs.public_bytes!=null&&bs.budget_mb?Math.round(bs.public_bytes/1e6/bs.budget_mb*100):null;
 function k(l,v,tone){return '<div class="card fl-k"><div class="sub">'+esc(l)+'</div><b class="mono '+(tone||'')+'">'+v+'</b></div>'}
 return '<div class="fl-kpis">'+k(t('fl_k_run'),inflight)+k(t('fl_k_done'),done,done?'ok':'')+k(t('fl_k_store'),sp,sp?'warn':'')+k(t('fl_k_bad'),bad,bad?'bad':'ok')+k(t('fl_k_ci'),d.issues==null?'—':d.issues.length,d.issues&&d.issues.length?'bad':'ok')+k(t('fl_k_build'),pct==null?'—':pct+'%',pct>=90?'bad':pct>=80?'warn':'')+'</div>'}
/* ---- video x language ---- */
function videoTable(){var d=F.d,all=d.videos.slice().sort(function(a,b){var ia=vInfo(a),ib=vInfo(b),r={bad:0,warn:1,'':2,ok:3};return (r[ia.tone]-r[ib.tone])||String(b.updated||'').localeCompare(String(a.updated||''))}),
 rows=all.filter(function(x){return !F.lang||x.lang===F.lang});
 var chips='<div class="seg" role="group"><button data-flang="" class="'+(F.lang?'':'on')+'">'+t('rd_all')+' '+all.length+'</button>'+LN.map(function(l){var n=all.filter(function(x){return x.lang===l}).length;return '<button data-flang="'+l+'" class="'+(F.lang===l?'on':'')+'">'+l+' '+n+'</button>'}).join('')+'</div>';
 var q='<input class="fl-q" type="search" id="fl-q" placeholder="'+esc(t('fl_search'))+'" aria-label="'+esc(t('fl_search'))+'" autocomplete="off">';
 var body=rows.length?'<div class="fl-scroll"><table class="fl-t"><thead><tr><th>'+t('fl_video')+'</th><th>'+t('fl_lang')+'</th><th>'+t('fl_step')+'</th><th>QC</th><th>'+t('fl_reason')+'</th><th>Run</th></tr></thead><tbody>'+rows.map(function(x){var i=vInfo(x);
  return '<tr data-slug="'+esc(String(x.slug||x.id).toLowerCase())+'" class="'+(i.tone==='bad'?'fl-bad':'')+'"><td><b>'+esc(x.slug||x.id)+'</b></td><td class="mono">'+esc(x.lang)+'</td><td>'+pill(i.tone,stLabel(i),i.p.step||'')+(i.p.tries?' <span class="sub">×'+i.p.tries+'</span>':'')+'</td><td>'+scoreCell(x,i)+'</td><td>'+reasonCell(i)+'</td><td>'+runCell(x,i)+'</td></tr>'}).join('')+'</tbody></table></div>':'<div class="empty">'+t('fl_none')+'</div>';
 return '<section class="card"><div class="ch"><h3>'+t('fl_videos')+'</h3>'+chips+'</div>'+q+body+'</section>'}
/* ---- counters per kind written by the pipeline tick (pipeline-status.json) ---- */
function kinds(){var s=F.d.st;if(!s||!s.kinds)return '<section class="card"><h3>'+t('fl_kinds')+'</h3><div class="empty">'+t('fl_kinds_none')+'</div></section>';
 var K=['in_scope','running','passed_qc','stored','store_pending','qc_failed','blocked','scheduled','voiced_today'],lim=s.limits_today||{};
 return '<section class="card"><h3>'+t('fl_kinds')+'</h3><p class="sub">'+t('fl_kinds_sub')+(s.updated?' · '+window.fmtDT(s.updated):'')+' · <a target="_blank" rel="noopener" href="'+GH+'/blob/main/docs/CAPACITY.md">'+t('fl_cap')+'</a></p><div class="fl-scroll"><table class="fl-t fl-grid"><thead><tr><th>'+t('fl_kind')+'</th>'+K.map(function(k){return '<th>'+t('fl_c_'+k)+'</th>'}).join('')+'</tr></thead><tbody>'+['long','short'].map(function(k){var o=s.kinds[k]||{};return '<tr><td><b>'+t('fl_k_'+k)+'</b></td>'+K.map(function(c){var v=o[c]||0,tone=(c==='qc_failed'||c==='blocked')&&v?'bad':c==='store_pending'&&v?'warn':(c==='stored'||c==='passed_qc')&&v?'ok':'';return '<td class="mono '+tone+'">'+v+'</td>'}).join('')+'</tr>'}).join('')+'</tbody></table></div>'+(Object.keys(lim).length?'<p class="sub mono">'+t('fl_limits')+': '+esc(JSON.stringify(lim))+'</p>':'')+'</section>'}
/* ---- 30-day progress per language ---- */
function progress(){var d=F.d,cut=Date.now()-30*864e5,pl=d.plan||{},sl=pl.slots||[],rows=LN.map(function(l){
  var v=d.videos.filter(function(x){return x.lang===l&&(Date.parse(x.updated||x.drafted_at||'')||0)>=cut}),inf=v.map(vInfo);
  var built=inf.filter(function(i){return i.p.voiced&&i.p.voiced.length||i.st==='store_pending'||i.st==='done'}).length,stored=inf.filter(function(i){return i.st==='done'||(i.p.stored===true)}).length,
   sched=sl.filter(function(s){return s.channel===l&&s.status&&s.status!=='empty'}).length,pub=v.filter(function(x){return x.stage==='published'||(x.pub&&x.pub.published)}).length;
  return {l:l,n:v.length,built:built,stored:stored,sched:sched,pub:pub}});
 var mx=Math.max(1,Math.max.apply(null,rows.map(function(r){return r.n}))),vp=d.vp||{},ramp=(vp.ramp||[]).filter(function(r){return r.from<=new Date().toISOString().slice(0,10)}).slice(-1)[0];
 function cell(v,tone){return '<td class="mono '+(v?tone:'')+'">'+v+'</td>'}
 return '<section class="card"><h3>'+t('fl_p30')+'</h3>'+(ramp?'<p class="sub">'+t('fl_ramp').replace('{l}',ramp.longs_per_day).replace('{s}',ramp.shorts_per_day)+'</p>':'')+
  '<div class="fl-scroll"><table class="fl-t"><thead><tr><th>'+t('fl_lang')+'</th><th>'+t('fl_p_made')+'</th><th>'+t('fl_p_built')+'</th><th>'+t('fl_p_stored')+'</th><th>'+t('fl_p_sched')+'</th><th>'+t('fl_p_pub')+'</th><th></th></tr></thead><tbody>'+rows.map(function(r){
   return '<tr><td class="mono"><b>'+r.l+'</b></td><td class="mono">'+r.n+'</td>'+cell(r.built,'ok')+cell(r.stored,'ok')+cell(r.sched,'')+cell(r.pub,'ok')+'<td class="fl-barc"><div class="bar ok" aria-hidden="true"><i style="width:'+Math.round(r.built/mx*100)+'%"></i></div></td></tr>'}).join('')+'</tbody></table></div></section>'}
/* ---- script queue by day (next 7 days from the GrabCast dry-run plan) ---- */
function queue(){var pl=F.d.plan||{},sl=pl.slots||[],inv=pl.inventory||{};if(!sl.length)return '<section class="card"><h3>'+t('fl_queue')+'</h3><div class="empty">'+t('fl_none')+'</div></section>';
 var days={};sl.forEach(function(s){var o=days[s.date]||(days[s.date]={});var c=o[s.channel]||(o[s.channel]={n:0,f:0});c.n++;if(s.status!=='empty')c.f++});
 var ds=Object.keys(days).sort();
 return '<section class="card"><h3>'+t('fl_queue')+'</h3><p class="sub">'+t('fl_queue_sub').replace('{c}',pl.ceiling_per_day||'—')+(pl.dry_run?' · '+t('fl_dry'):'')+'</p><div class="fl-scroll"><table class="fl-t fl-grid"><thead><tr><th>'+t('fl_day')+'</th>'+LN.map(function(l){return '<th class="mono">'+l+'</th>'}).join('')+'</tr></thead><tbody>'+ds.map(function(k){return '<tr><td class="mono">'+k.slice(5)+'</td>'+LN.map(function(l){var c=days[k][l];return '<td class="mono '+(c&&c.f?'ok':c?'fl-empty':'')+'">'+(c?c.f+'/'+c.n:'—')+'</td>'}).join('')+'</tr>'}).join('')+
  '<tr class="fl-sum"><td>'+t('fl_stock')+'</td>'+LN.map(function(l){var v=inv[l]||{};return '<td class="mono '+(v.approved_long||v.approved_short?'':'fl-empty')+'" title="'+esc(t('fl_waiting')+' '+(v.waiting_owner||0))+'">'+((v.approved_long||0)+(v.approved_short||0))+'</td>'}).join('')+'</tr></tbody></table></div></section>'}
/* ---- 90-day web calendar per language ---- */
function webCal(){var fl=F.d.flow;if(!fl||!fl.langs)return '<section class="card"><h3>'+t('fl_web')+'</h3><div class="empty">'+t('fl_web_none')+'</div></section>';
 var s0=Date.parse(fl.start),W=13,langs=Object.keys(fl.langs);
 return '<section class="card"><h3>'+t('fl_web')+'</h3><p class="sub">'+t('fl_web_sub').replace('{d}',fl.start)+'</p><div class="fl-scroll"><table class="fl-t fl-grid"><thead><tr><th>'+t('fl_lang')+'</th><th>'+t('fl_web_pub')+'</th>'+Array.from({length:W},function(_,i){return '<th class="mono">'+(i+1)+'</th>'}).join('')+'<th>'+t('fl_web_later')+'</th></tr></thead><tbody>'+langs.map(function(l){var g=fl.langs[l],wk=new Array(W).fill(0);
  Object.keys(g.days).forEach(function(k){var i=Math.floor((Date.parse(k)-s0)/864e5/7);if(i>=0&&i<W)wk[i]+=g.days[k]});
  return '<tr><td class="mono"><b>'+esc(l)+'</b></td><td class="mono">'+g.published+'</td>'+wk.map(function(n,i){return '<td class="mono '+(n>=3?'ok':n>0?'warn':(i<2?'bad':'fl-empty'))+'">'+n+'</td>'}).join('')+'<td class="mono">'+g.later+'</td></tr>'}).join('')+'</tbody></table></div><p class="sub">'+t('fl_web_legend')+'</p></section>'}
/* ---- ci-failure issues + build budget ---- */
function issues(){var is=F.d.issues;return '<section class="card"><h3>'+t('fl_ci')+(is?' '+pill(is.length?'bad':'ok',String(is.length)):'')+'</h3>'+(is==null?'<div class="empty">'+t('fl_ci_none')+'</div>':!is.length?'<div class="empty">'+t('fl_ci_ok')+'</div>':
 '<ul class="fl-list">'+is.slice(0,12).map(function(i){return '<li><a target="_blank" rel="noopener" href="'+esc(i.html_url)+'">#'+i.number+' '+esc(i.title)+'</a><span class="sub"> · '+window.fmtDT(i.updated_at)+'</span></li>'}).join('')+'</ul>')+'</section>'}
function build(){var bs=F.d.bs;if(!bs||bs.public_bytes==null)return '<section class="card"><h3>'+t('fl_build')+'</h3><div class="empty">'+t('fl_build_none')+'</div></section>';
 var mb=bs.public_bytes/1e6,lim=bs.budget_mb||200,pct=mb/lim*100,tone=pct>=90?'bad':pct>=80?'warn':'ok';
 return '<section class="card"><h3>'+t('fl_build')+' '+pill(tone,Math.round(pct)+'%')+'</h3><div class="mono"><b>'+mb.toFixed(1)+'</b> / '+lim+' MB</div><div class="bar '+tone+'" role="progressbar" aria-label="'+esc(t('fl_build'))+'" aria-valuenow="'+Math.min(100,Math.round(pct))+'" aria-valuemin="0" aria-valuemax="100"><i style="width:'+Math.max(2,Math.min(100,pct))+'%"></i></div><p class="sub">'+t('fl_build_sub').replace('{f}',bs.files||'—').replace('{p}',bs.html_pages||'—')+'</p></section>'}
R.flow=function(){
 if(!F.d&&!F.loading&&!F.err)window.loadFlow();
 var head='<div class="ch"><span class="sub">'+t('fl_sub')+(F.at?' · '+window.fmtDT(new Date(F.at).toISOString()):'')+'</span><button class="btn sm" data-flreload="1">'+t('x076')+'</button></div>';
 if(F.err)return head+'<div class="alert bad"><b>✕</b><span>'+t('fl_err')+' <span class="mono">'+esc(F.err)+'</span></span></div>';
 if(!F.d)return head+'<div class="card"><div class="empty">'+t('fl_loading')+'</div></div>';
 return head+alertBox()+kpis()+kinds()+videoTable()+'<div class="fl-two">'+progress()+switches()+'</div>'+queue()+webCal()+'<div class="fl-two">'+issues()+build()+'</div>'};
window.FLOWH={F:F,LN:LN,GH:GH,GHR:GHR,getJ:getJ,soft:soft,hrs:hrs,pill:pill,vInfo:vInfo,alerts:alerts,alertBox:alertBox,kpis:kpis,videoTable:videoTable,queue:queue,switches:switches,issues:issues,build:build,progress:progress,stLabel:stLabel};
document.addEventListener('input',function(e){if(e.target.id!=='fl-q')return;var v=e.target.value.trim().toLowerCase();[].forEach.call(document.querySelectorAll('.fl-t tr[data-slug]'),function(r){r.hidden=!!v&&r.dataset.slug.indexOf(v)<0})});
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-flang],[data-flreload]');if(!b)return;
 if(b.dataset.flreload){F.d=null;F.err=null}else F.lang=b.dataset.flang;window.rerender()});
})();
