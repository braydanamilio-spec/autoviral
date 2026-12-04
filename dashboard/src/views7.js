/* v19: content radar - hot AI news/research + starred GitHub repos (pipeline/radar.py) -> draft request into the normal news QA path. */
(function(){
var R=window.VIEWS,t=window.t,esc=window.esc,su=window.su,GH='https://github.com/braydanamilio-spec/autoviral',RAWR='https://raw.githubusercontent.com/braydanamilio-spec/autoviral/main/pipeline/data/';
var D=window.RADAR={d:null,err:null,loading:false,at:0,made:{},type:'',topic:'',ch:'',q:'',sort:'score',sel:'',lang:'en,vi',n:30};
var TYPES=['news','research','community','repo'];
function get(f){return fetch(RAWR+f,{cache:'no-store'}).then(function(r){if(r.status===404)return null;if(!r.ok)throw new Error('HTTP '+r.status);return r.json()})}
function redraw(){if(window.CURPAGE&&window.CURPAGE()==='radar')window.rerender()}
window.loadRadar=function(){if(D.loading)return;D.loading=true;D.err=null;
 var p=window.__DEV_RADAR?Promise.resolve([window.__DEV_RADAR,null]):Promise.all([get('radar.json'),get('index.json').catch(function(){return null})]);
 p.then(function(a){D.d=a[0]||{items:[],missing:true};D.made={};((a[1]&&a[1].stories)||[]).forEach(function(s){D.made[s.story_id]=s})}).catch(function(e){D.err=String(e.message||e)}).then(function(){D.loading=false;D.at=Date.now();redraw()})};
window.radarRows=function(){var q=D.q.trim().toLowerCase();return ((D.d&&D.d.items)||[]).filter(function(x){
 return (!D.type||x.type===D.type)&&(!D.topic||(x.topics||[]).indexOf(D.topic)>=0)&&(!D.ch||(x.channels||[]).indexOf(D.ch)>=0)&&(!q||(x.title+' '+(x.orgs||[]).join(' ')).toLowerCase().indexOf(q)>=0)})
 .sort(function(a,b){if(D.sort==='new')return String(b.published).localeCompare(String(a.published));if(D.sort==='stars')return (b.stars_day||0)-(a.stars_day||0)||b.score-a.score;return b.score-a.score})};
/* our own one-line note, built from facts only (nothing copied from the source) */
function note(x){if(x.type==='repo')return t('rd_n_repo').replace('{s}',window.fmtNum(x.stars)).replace('{d}',window.fmtNum(Math.round(x.stars_day))).replace('{b}',t(x.rate_basis==='measured'?'rd_measured':'rd_average')).replace('{l}',x.language||'—');
 return t('rd_n_news').replace('{o}',(x.orgs||[]).join(', ')).replace('{n}',(x.sources||[]).length)+(x.hn_points?' · '+x.hn_points+' HN':'')}
function chip(attr,val,cur,label){return '<button class="'+(cur===val?'on':'')+'" aria-pressed="'+(cur===val)+'" data-rd'+attr+'="'+esc(val)+'">'+esc(label)+'</button>'}
function sel(attr,cur,opts,label){return '<select class="inp" data-rdsel="'+attr+'" aria-label="'+esc(label)+'"><option value="">'+esc(label)+'</option>'+opts.map(function(o){return '<option value="'+esc(o[0])+'"'+(o[0]===cur?' selected':'')+'>'+esc(o[1])+'</option>'}).join('')+'</select>'}
function scoreCls(n){return n>=70?'ok':n>=45?'ac':''}
function row(x){var m=D.made[x.id];return '<button class="rd-row'+(D.sel===x.id?' on':'')+'" data-rdopen="'+esc(x.id)+'"><span class="pill '+scoreCls(x.score)+'">'+(+x.score)+'</span><span class="rd-main"><b>'+esc(x.title)+'</b><span class="sub">'+esc(note(x))+'</span><span class="rd-tags"><span class="pill">'+t('rd_t_'+x.type)+'</span>'+(x.topics||[]).map(function(k){return '<span class="pill">'+esc(k)+'</span>'}).join('')+(m?'<span class="pill ac">'+esc(m.state)+'</span>':'')+'</span></span></button>'}
window.radarList=function(){var l=window.radarRows();return l.length?l.slice(0,D.n).map(row).join('')+(l.length>D.n?'<button class="btn" data-rdmore="1">'+t('rd_more')+' ('+(l.length-D.n)+')</button>':''):'<div class="empty">'+t('rd_nomatch')+'</div>'};
window.draftCmd=function(x,kinds){var sid=String(x.id).replace(/[^a-z0-9-]/gi,'');return 'gh workflow run news-draft.yml -f story_id='+sid+' -f kinds='+kinds+' -f langs='+D.lang}; /* shell text, ids stripped to a safe set */
function detail(x){if(!x)return '<div class="card rd-detail rd-hint"><div class="empty">'+t('rd_pick')+'</div></div>';
 var m=D.made[x.id],p=x.parts||{},bars=['fresh','heat','trust','fit'].map(function(k){var v=Math.round(100*(p[k]||0));return '<div class="rd-bar"><span>'+t('rd_p_'+k)+'</span><i><i style="width:'+v+'%"></i></i><span class="mono">'+v+'</span></div>'}).join('');
 var langs=[['en,vi','EN + VI'],['en','EN'],['vi','VI'],['en,vi,pt-BR,de,fr',t('rd_all5')]];
 var act=!x.draftable?'<div class="alert warn"><b>!</b><span>'+t('rd_one_source')+'</span></div>':
  '<label class="sub" for="rd-lang">'+t('rd_lang')+'</label><select class="inp" id="rd-lang" data-rdsel="lang">'+langs.map(function(o){return '<option value="'+o[0]+'"'+(D.lang===o[0]?' selected':'')+'>'+o[1]+'</option>'}).join('')+'</select>'+
  '<div class="row" style="flex-wrap:wrap;margin-top:8px"><button class="btn pri" data-rdmake="article">'+t('rd_mk_article')+'</button><button class="btn pri" data-rdmake="short,long">'+t('rd_mk_video')+'</button></div>'+
  (D.cmd&&D.cmdFor===x.id?'<div class="alert ok" style="margin-top:10px"><div style="min-width:0;flex:1"><b>'+t('rd_copied')+'</b><textarea class="inp mono" rows="3" readonly style="width:100%;margin:6px 0">'+esc(D.cmd)+'</textarea><a class="btn sm" target="_blank" rel="noopener noreferrer" href="'+GH+'/actions/workflows/news-draft.yml">'+t('rd_open_wf')+' ↗</a><div class="sub" style="margin-top:6px">'+t('rd_how')+'</div></div></div>':'<div class="sub" style="margin-top:6px">'+t('rd_gate')+'</div>');
 return '<div class="card rd-detail"><div class="ch"><span class="pill '+scoreCls(x.score)+'">'+(+x.score)+'/100</span><button class="btn sm rd-close" data-rdopen="">✕ '+t('rd_close')+'</button></div><h3>'+esc(x.title)+'</h3><p>'+esc(note(x))+'</p>'+bars+
  '<h4>'+t('rd_sources')+'</h4><ul class="rd-src">'+(x.sources||[]).map(function(u){return '<li><a target="_blank" rel="noopener noreferrer" href="'+su(u)+'">'+esc(u.replace(/^https?:\/\//,''))+'</a></li>'}).join('')+'</ul>'+
  (x.license!==undefined?'<p class="sub">'+t('rd_license')+': '+esc(x.license||t('rd_nolicense'))+'</p>':'')+
  '<h4>'+t('rd_channels')+'</h4><div class="rd-tags">'+((x.channels||[]).length?x.channels.map(function(c){return '<span class="pill">'+esc(c)+'</span>'}).join(''):'<span class="sub">'+t('rd_nochannel')+'</span>')+'</div>'+
  '<h4>'+t('rd_make')+'</h4>'+(m?'<div class="alert ok" style="margin-bottom:8px"><div>'+t('rd_made')+' <b>'+esc(m.state)+'</b> <button class="btn sm" data-rdreview="'+esc(x.id)+'">'+t('rd_review')+'</button></div></div>':'')+act+'</div>'}
R.radar=function(){
 if(!D.d&&!D.loading&&!D.err)window.loadRadar();
 var head='<div class="ch"><span class="sub">'+t('rd_sub')+(D.d&&D.d.repos_at?' · '+t('rd_repos_at')+' '+window.fmtDT(D.d.repos_at):'')+'</span><button class="btn sm" data-rdreload="1">'+t('x076')+'</button></div>';
 if(D.err)return head+'<div class="alert bad"><b>✕</b><span>'+t('rd_err')+' <span class="mono">'+esc(D.err)+'</span></span></div>';
 if(!D.d)return head+'<div class="card"><div class="empty">'+t('rd_loading')+'</div></div>';
 var all=D.d.items||[];
 if(!all.length)return head+'<div class="card"><div class="empty">'+t('rd_empty')+'</div></div>';
 var topics={};all.forEach(function(x){(x.topics||[]).forEach(function(k){topics[k]=1})});
 return head+'<div class="rd-filters"><div class="seg" role="group">'+chip('type','',D.type,t('rd_all')+' '+all.length)+TYPES.map(function(k){return chip('type',k,D.type,t('rd_t_'+k)+' '+all.filter(function(x){return x.type===k}).length)}).join('')+'</div>'+
  '<input class="inp" id="rd-q" type="search" placeholder="'+esc(t('rd_search'))+'" aria-label="'+esc(t('rd_search'))+'" value="'+esc(D.q)+'">'+
  sel('topic',D.topic,Object.keys(topics).sort().map(function(k){return [k,k]}),t('rd_topic'))+sel('ch',D.ch,(D.d.channels||[]).map(function(c){return [c,c]}),t('rd_channel'))+
  sel('sort',D.sort==='score'?'':D.sort,[['new',t('rd_s_new')],['stars',t('rd_s_stars')]],t('rd_s_score'))+'</div>'+
  '<div class="rd-grid'+(D.sel?' open':'')+'"><div class="rd-list" id="rd-list">'+window.radarList()+'</div>'+detail(all.find(function(x){return x.id===D.sel}))+'</div>'};
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-rdtype],[data-rdopen],[data-rdmore],[data-rdreload],[data-rdmake],[data-rdreview]');if(!b)return;var d=b.dataset;
 if(d.rdtype!==undefined){D.type=d.rdtype;D.n=30}else if(d.rdopen!==undefined){D.sel=d.rdopen}else if(d.rdmore){D.n+=30}else if(d.rdreload){D.d=null;D.err=null}
 else if(d.rdreview){var v=window.REVIEW4;if(v){v.tab='blog';v.bsel=d.rdreview}window.go('review');return}
 else{var x=D.d.items.find(function(i){return i.id===D.sel});if(!x||!x.draftable)return;D.cmd=window.draftCmd(x,d.rdmake);D.cmdFor=x.id;if(navigator.clipboard)navigator.clipboard.writeText(D.cmd).catch(function(){});if(window.toast)window.toast(t('rd_copied'))}
 window.rerender()});
document.addEventListener('change',function(e){var s=e.target.dataset&&e.target.dataset.rdsel;if(!s)return;D[s]=e.target.value||(s==='sort'?'score':'');if(s==='lang')D.cmd='';D.n=30;window.rerender()});
/* typing filters only the list, so the search box keeps focus */
document.addEventListener('input',function(e){if(e.target.id!=='rd-q')return;D.q=e.target.value;D.n=30;var l=document.getElementById('rd-list');if(l)l.innerHTML=window.radarList()});
})();
