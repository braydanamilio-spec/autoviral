/* v21: trend radar ("Xu huong") - daily keyword clusters -> guide/video ideas (pipeline/trends.py -> pipeline/data/trends/*.json).
   Read-only page + safe actions: copy an idea, copy the "add to review queue" command. Nothing is published from here. */
(function(){
var R=window.VIEWS,t=window.t,esc=window.esc,su=window.su,GH='https://github.com/braydanamilio-spec/autoviral',RAWR='https://raw.githubusercontent.com/braydanamilio-spec/autoviral/main/pipeline/data/trends/';
var D=window.TRENDS={d:null,q:null,err:null,loading:false,vid:'',lang:'',qs:'',sel:'',cmd:'',cmdFor:'',n:30};
Object.assign(window.IC,{trends:'<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>'});
function get(f){return fetch(RAWR+f,{cache:'no-store'}).then(function(r){if(r.status===404)return null;if(!r.ok)throw new Error('HTTP '+r.status);return r.json()})}
function redraw(){if(window.CURPAGE&&window.CURPAGE()==='trends')window.rerender()}
window.loadTrends=function(){if(D.loading)return;D.loading=true;D.err=null;
 var p=window.__DEV_TRENDS?Promise.resolve([window.__DEV_TRENDS,{items:[]}]):Promise.all([get('latest.json'),get('queue.json').catch(function(){return null})]);
 p.then(function(a){D.d=a[0]||{ideas:[],missing:true};D.q=a[1]||{items:[]}}).catch(function(e){D.err=String(e.message||e)}).then(function(){D.loading=false;redraw()})};
function sid(x){return String(x).replace(/[^a-z0-9-]/gi,'')}
window.trendRows=function(){var q=D.qs.trim().toLowerCase();return ((D.d&&D.d.ideas)||[]).filter(function(x){
 return (!D.vid||x.video===D.vid||(D.vid!=='both'&&x.video==='both'))&&(!D.lang||(x.priority_langs||[]).indexOf(D.lang)>=0)&&(!q||(x.title+' '+x.keyword+' '+(x.keywords_secondary||[]).join(' ')).toLowerCase().indexOf(q)>=0)}).sort(function(a,b){return b.score-a.score||String(a.id).localeCompare(String(b.id))})};
function queued(id){return ((D.q&&D.q.items)||[]).find(function(x){return x.id===id})}
function scoreCls(n){return n>=70?'ok':n>=50?'ac':''}
function chip(val,label){return '<button type="button" class="'+(D.vid===val?'on':'')+'" aria-pressed="'+(D.vid===val)+'" data-trvid="'+esc(val)+'">'+esc(label)+'</button>'}
function row(x){var qd=queued(x.id);return '<button type="button" class="rd-row'+(D.sel===x.id?' on':'')+'" aria-pressed="'+(D.sel===x.id)+'" data-tropen="'+esc(x.id)+'"><span class="pill '+scoreCls(x.score)+'">'+(+x.score)+'</span><span class="rd-main"><b>'+esc(x.title)+'</b><span class="sub">'+esc(x.keyword)+' · '+t('tr_v_'+x.video)+' · '+esc((x.priority_langs||[]).slice(0,3).join(' '))+'</span><span class="rd-tags"><span class="pill">'+t('tr_p_'+x.pattern)+'</span>'+(qd?'<span class="pill ac">'+t('tr_queued')+'</span>':'')+(x.feedback?'<span class="pill warn">'+t('tr_fb_'+(x.feedback.action==='retitle'?'retitle':'update'))+'</span>':x.scores&&x.scores.covered_by_us?'<span class="pill warn">'+t('tr_covered')+'</span>':'')+'</span></span></button>'}
window.trendList=function(){var l=window.trendRows();return l.length?l.slice(0,D.n).map(row).join('')+(l.length>D.n?'<button type="button" class="btn" data-trmore="1">'+t('rd_more')+' ('+(l.length-D.n)+')</button>':''):'<div class="empty">'+t('rd_nomatch')+'</div>'};
window.trendPickCmd=function(x){return 'gh workflow run trend-radar.yml -f pick='+sid(x.id)};
/* xss-ok: plain text for the clipboard, never inserted as HTML */
window.trendMd=function(x){return '# '+x.title+'\n- '+t('tr_angle')+': '+x.angle+'\n- '+t('tr_kw')+': '+x.keyword+' | '+(x.keywords_secondary||[]).join(', ')+'\n- '+t('tr_langs')+': '+(x.priority_langs||[]).join(', ')+'\n- '+t('tr_video')+': '+x.video+'\n- Hook EN: '+((x.hook||{}).en||'')+'\n- Hook VI: '+((x.hook||{}).vi||'')+'\n'+(x.signals||[]).map(function(s){return '- '+s.title+' <'+s.url+'>'}).join('\n')+'\n'}; /* xss-ok */
function bar(k,v,inv){var n=Math.round(100*(v||0));return '<div class="rd-bar"><span>'+t('tr_s_'+k)+'</span><i><i style="width:'+n+'%"></i></i><span class="mono">'+n+'</span></div>'}
function detail(x){if(!x)return '<div class="card rd-detail rd-hint"><div class="empty">'+t('tr_pick')+'</div></div>';
 var s=x.scores||{},qd=queued(x.id),h=x.hook||{};
 var act='<div class="row" style="flex-wrap:wrap;margin-top:8px"><button type="button" class="btn" data-trcopy="idea">'+t('tr_copy')+'</button>'+(qd?'':'<button type="button" class="btn pri" data-trqueue="1">'+t('tr_queue')+'</button>')+'</div>'+
  (D.cmd&&D.cmdFor===x.id?'<div class="alert ok" style="margin-top:10px" role="status"><div style="min-width:0;flex:1"><b>'+t('rd_copied')+'</b><textarea class="inp mono" rows="2" readonly aria-label="'+esc(t('tr_cmd'))+'" style="width:100%;margin:6px 0">'+esc(D.cmd)+'</textarea><a class="btn sm" target="_blank" rel="noopener noreferrer" href="'+GH+'/actions/workflows/trend-radar.yml">'+t('rd_open_wf')+' ↗</a><div class="sub" style="margin-top:6px">'+t('tr_how')+'</div></div></div>':'<div class="sub" style="margin-top:6px">'+t('tr_safe')+'</div>');
 return '<div class="card rd-detail"><div class="ch"><span class="pill '+scoreCls(x.score)+'">'+(+x.score)+'/100</span><button type="button" class="btn sm rd-close" data-tropen="">✕ '+t('rd_close')+'</button></div><h3>'+esc(x.title)+'</h3>'+
  (qd?'<div class="alert ok" style="margin-bottom:8px" role="status"><div>'+t('tr_inq')+' <a target="_blank" rel="noopener noreferrer" href="'+GH+'/blob/main/'+esc(String(qd.brief||'').replace(/[^a-zA-Z0-9_\/.-]/g,''))+'">'+t('tr_brief')+' ↗</a></div></div>':'')+
  (x.feedback?'<div class="alert warn" role="status"><b>!</b><span>'+t('tr_fb_'+(x.feedback.action==='retitle'?'retitle':'update'))+': <span class="mono">'+esc(x.feedback.path)+'</span> · '+(+x.feedback.views||0)+' '+t('tr_views')+(x.feedback.ctr!=null?' · CTR '+(100*x.feedback.ctr).toFixed(1)+'%':'')+'</span></div>':'')+'<h4>'+t('tr_angle')+'</h4><p>'+esc(x.angle)+'</p><h4>'+t('tr_kw')+'</h4><div class="rd-tags"><span class="pill ac">'+esc(x.keyword)+'</span>'+(x.keywords_secondary||[]).map(function(k){return '<span class="pill">'+esc(k)+'</span>'}).join('')+'</div>'+
  '<h4>'+t('tr_langs')+'</h4><div class="rd-tags">'+(x.priority_langs||[]).map(function(c){return '<span class="pill">'+esc(c)+'</span>'}).join('')+'</div><p class="sub">'+t('tr_rollout')+'</p>'+
  '<h4>'+t('tr_video')+': '+t('tr_v_'+x.video)+'</h4><p><b>'+t('tr_hook')+' EN:</b> '+esc(h.en||'')+'</p><p><b>'+t('tr_hook')+' VI:</b> '+esc(h.vi||'')+'</p>'+
  '<h4>'+t('tr_scores')+'</h4>'+bar('heat',s.heat)+bar('fit',s.fit)+bar('competition',s.competition)+'<p class="sub">'+t('tr_proxy')+' '+(s.trending_in&&s.trending_in.length?t('tr_trending')+': '+esc(s.trending_in.join(', ')):'')+'</p>'+
  '<h4>'+t('rd_sources')+'</h4><ul class="rd-src">'+(x.signals||[]).map(function(g){return '<li><a target="_blank" rel="noopener noreferrer" href="'+su(g.url)+'">'+esc(g.title)+'</a> <span class="sub">'+esc(g.source)+'</span></li>'}).join('')+'</ul><p class="sub">'+esc(x.note||'')+'</p>'+act+'</div>'}
R.trends=function(){
 if(!D.d&&!D.loading&&!D.err)window.loadTrends();
 var d=D.d,head='<div class="ch"><span class="sub">'+t('tr_sub')+(d&&d.generated_at?' · '+t('tr_at')+' '+window.fmtDT(d.generated_at):'')+(d&&d.sources?' · '+t('tr_src')+' '+(+d.sources.ok)+'/'+(+d.sources.total)+' · '+(+d.signals||0)+' '+t('tr_signals'):'')+'</span><button type="button" class="btn sm" data-trreload="1">'+t('x076')+'</button></div>';
 if(D.err)return head+'<div class="alert bad" role="alert"><b>✕</b><span>'+t('rd_err')+' <span class="mono">'+esc(D.err)+'</span></span></div>';
 if(!d)return head+'<div class="card"><div class="empty">'+t('tr_loading')+'</div></div>';
 var all=d.ideas||[];
 if(!all.length)return head+'<div class="card"><div class="empty">'+t('tr_empty')+'</div></div>';
 var langs={};all.forEach(function(x){(x.priority_langs||[]).forEach(function(l){langs[l]=1})});
 var fails=((d.sources&&d.sources.failed)||[]);
 var qs=(D.q&&D.q.items)||[];
 return head+'<div class="rd-filters"><div class="seg" role="group" aria-label="'+esc(t('tr_video'))+'">'+chip('',t('rd_all')+' '+all.length)+['short','long','both'].map(function(k){return chip(k,t('tr_v_'+k)+' '+all.filter(function(x){return x.video===k}).length)}).join('')+'</div>'+
  '<input class="inp" id="tr-q" type="search" placeholder="'+esc(t('tr_search'))+'" aria-label="'+esc(t('tr_search'))+'" value="'+esc(D.qs)+'">'+
  '<select class="inp" data-trsel="lang" aria-label="'+esc(t('tr_langs'))+'"><option value="">'+esc(t('tr_alllang'))+'</option>'+Object.keys(langs).sort().map(function(l){return '<option value="'+esc(l)+'"'+(D.lang===l?' selected':'')+'>'+esc(l)+'</option>'}).join('')+'</select></div>'+
  '<div class="rd-grid'+(D.sel?' open':'')+'"><div class="rd-list" id="tr-list">'+window.trendList()+'</div>'+detail(all.find(function(x){return x.id===D.sel}))+'</div>'+
  (qs.length?'<div class="card" style="margin-top:12px"><h3>'+t('tr_queue_h')+' ('+qs.length+')</h3><ul class="rd-src">'+qs.map(function(x){return '<li>'+esc(x.title)+' <span class="sub mono">'+esc(x.id)+'</span></li>'}).join('')+'</ul></div>':'')+
  (fails.length?'<div class="card" style="margin-top:12px"><h3>'+t('tr_fail_h')+' ('+fails.length+')</h3><ul class="rd-src">'+fails.map(function(f){return '<li><span class="mono">'+esc(f.id)+'</span> <span class="sub">'+esc(f.error)+'</span></li>'}).join('')+'</ul></div>':'')};
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-trvid],[data-tropen],[data-trmore],[data-trreload],[data-trcopy],[data-trqueue]');if(!b)return;var d=b.dataset;
 var x=D.d&&(D.d.ideas||[]).find(function(i){return i.id===D.sel});
 if(d.trvid!==undefined){D.vid=d.trvid;D.n=30}else if(d.tropen!==undefined){D.sel=d.tropen;D.cmd=''}else if(d.trmore){D.n+=30}else if(d.trreload){D.d=null;D.err=null}
 else if(d.trcopy&&x){if(navigator.clipboard)navigator.clipboard.writeText(window.trendMd(x)).catch(function(){});if(window.toast)window.toast(t('tr_copied'))}
 else if(d.trqueue&&x){D.cmd=window.trendPickCmd(x);D.cmdFor=x.id;if(navigator.clipboard)navigator.clipboard.writeText(D.cmd).catch(function(){});if(window.toast)window.toast(t('rd_copied'))}
 window.rerender()});
document.addEventListener('change',function(e){var s=e.target.dataset&&e.target.dataset.trsel;if(!s)return;D[s]=e.target.value;D.n=30;window.rerender()});
document.addEventListener('input',function(e){if(e.target.id!=='tr-q')return;D.qs=e.target.value;D.n=30;var l=document.getElementById('tr-list');if(l)l.innerHTML=window.trendList()});
})();
