/* v14: real review queues (video from render-long JSON, blog from news-pipeline), per-channel schedule with quota, site accounts (docs/ACCOUNTS.md) */
(function(){
var R=window.VIEWS,U=window.UI,esc=window.esc,su=window.su,$=function(i){return document.getElementById(i)};
var RAW='https://raw.githubusercontent.com/braydanamilio-spec/autoviral/main/',GH='https://github.com/braydanamilio-spec/autoviral';
var STAGES=['draft_silent','visual_approved','voiced','final_review','approved'];
var LN=['vi','en','pt-BR','de','fr'];
var TTL=6e5;
/* ---------- state ---------- */
var V={tab:'video',vid:null,vidErr:null,rev:null,blog:null,blogErr:null,st:{},sel:null,bsel:null,loading:{},at:{}};
function busy(k){return V.loading[k]}
function stale(k){return !V.at[k]||Date.now()-V.at[k]>TTL}
function rr(){if(window.CURPAGE&&(window.CURPAGE()==='review'||window.CURPAGE()==='users'))window.rerender()}
function getJ(path){return fetch(RAW+path+'?t='+Math.floor(Date.now()/TTL),{cache:'no-store'}).then(function(r){if(r.status===404)return null;if(!r.ok)throw new Error('HTTP '+r.status);return r.json()})}
function loadVid(force){if(busy('vid')||(!force&&!stale('vid')))return;V.loading.vid=1;
 Promise.all([getJ('pipeline/data/review/videos.json').then(function(j){return j||window.__DEV_REVIEW||null},function(e){if(window.__DEV_REVIEW)return window.__DEV_REVIEW;throw e}),S.live?window.fsList('reviews',200).catch(function(e){return []}):Promise.resolve([])]).then(function(a){
  V.vid=(a[0]&&a[0].items)||[];V.vidMissing=!a[0];V.rev={};(a[1]||[]).forEach(function(d){V.rev[d.id]=d});V.vidErr=null}).catch(function(e){V.vidErr=String(e.message||e);V.vid=V.vid||[]}).then(function(){V.loading.vid=0;V.at.vid=Date.now();mergeReview();if(window.CURPAGE&&['overview','pipeline','calendar'].indexOf(window.CURPAGE())>=0)window.rerender();rr()})}
function loadBlog(force){if(busy('blog')||(!force&&!stale('blog')))return;V.loading.blog=1;
 getJ('pipeline/data/index.json').then(function(j){V.blog=(j&&j.stories)||[];V.blogErr=null}).catch(function(e){V.blogErr=String(e.message||e);V.blog=V.blog||[]}).then(function(){V.loading.blog=0;V.at.blog=Date.now();rr()})}
function loadStory(id){if(V.st[id]||busy('st'+id))return;V.loading['st'+id]=1;
 getJ('pipeline/data/items/'+encodeURIComponent(id)+'/state.json').then(function(j){V.st[id]=j||{artifacts:{}}}).catch(function(){V.st[id]={artifacts:{},err:1}}).then(function(){V.loading['st'+id]=0;rr()})}
/* ---------- helpers ---------- */
function stageOf(x){var r=V.rev&&V.rev[x.id];return (r&&r.stage)||x.stage||'draft_silent'}
function qcB(q,k){if(!q)return '<span class="pill">'+k+' —</span>';var ok=q.pass!==false&&(+q.score>=92)&&!q.critical;return '<span class="pill '+(ok?'ok':'bad')+'" title="'+esc(k+' '+q.score+(q.critical?' · critical '+q.critical:''))+'">'+k+' '+esc(q.score==null?'—':(+q.score).toFixed(1))+'</span>'}
function stPill4(s,fx){if(fx)return '<span class="pill bad">'+esc(t('st4_fix'))+'</span>';var i=STAGES.indexOf(s);return '<span class="pill '+(s==='approved'?'ok':s==='fix_requested'?'bad':i>=3?'warn':'')+'">'+esc(t('st4_'+s))+'</span>'}
function ago(iso){return iso?window.fmtDT(iso):'—'}
function lanes(){var ch=(S.ch||[]).filter(function(c){return c.platform==='youtube'||c.platform==='facebook'});
 if(!ch.length)ch=[].concat(LN.map(function(l){return{id:'yt-'+l,name:'YouTube '+l,platform:'youtube',lang:l}}),LN.map(function(l){return{id:'fb-'+l,name:'Facebook '+l,platform:'facebook',lang:l}}));return ch}
function limits(){var c=(U.cfg&&U.cfg())||{},l=c.limits||{},yu=(S.meters&&S.meters.ytUploads)||{};return{yt:+(l.yt_per_day||yu.limit||6),fb:+(l.fb_per_page_day||10)}}
function dayKey(iso){var d=new Date(iso);return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
function schedAll(){var out=[];Object.keys(V.rev||{}).forEach(function(id){var s=(V.rev[id].sched)||{};Object.keys(s).forEach(function(ch){if(s[ch])out.push({id:id,ch:ch,at:s[ch]})})});return out}
function load(t1,arr){return '<div class="card"><div class="skel" style="height:14px;width:40%"></div><div class="skel" style="height:14px;width:70%;margin-top:10px"></div><div class="sub" style="margin-top:10px">'+t1+'</div></div>'}
/* ---------- Review page ---------- */
var oldReview=R.review;
R.review=function(){if(V.tab==='video')loadVid();else if(V.tab==='blog')loadBlog();
 var tabs='<div class="row" style="margin-bottom:12px"><div class="seg" role="tablist">'+[['video','rv4_video'],['blog','rv4_blog'],['sched','rv4_sched'],['shorts','rv4_shorts']].map(function(x){return '<button role="tab" aria-selected="'+(V.tab===x[0])+'" class="'+(V.tab===x[0]?'on':'')+'" data-v4tab="'+x[0]+'">'+t(x[1])+'</button>'}).join('')+'</div><button class="btn sm" data-v4="reload" title="'+t('rv4_reload')+'" aria-label="'+t('rv4_reload')+'" style="margin-left:auto">⟳</button></div>';
 var body=V.tab==='video'?vidView():V.tab==='blog'?blogView():V.tab==='sched'?schedView():oldReview();
 return tabs+body};
function vidView(){if(V.vid===null)return load(t('rv4_loading'));
 if(V.vidErr&&!V.vid.length)return '<div class="card"><div class="empty">'+t('rv4_err')+' ('+esc(V.vidErr)+')</div></div>';
 var q=V.vid.slice().sort(function(a,b){return STAGES.indexOf(stageOf(a))-STAGES.indexOf(stageOf(b))});
 if(!q.length)return '<div class="card"><div class="empty"><b>'+t('rv4_vempty')+'</b><div class="sub" style="margin-top:6px">'+t(V.vidMissing?'rv4_vmissing':'rv4_vnone')+'</div><code class="mono sub">pipeline/data/review/videos.json</code></div></div>';
 if(!V.sel||!q.find(function(x){return x.id===V.sel}))V.sel=q[0].id;
 var cnt={};q.forEach(function(x){var s=stageOf(x);cnt[s]=(cnt[s]||0)+1});
 var kp='<div class="ktiles k5" style="margin:0 0 12px">'+STAGES.map(function(s){return '<div class="kt"><div class="l">'+esc(t('st4_'+s))+'</div><div class="v mono">'+(cnt[s]||0)+'</div></div>'}).join('')+'</div>';
 var list='<div class="rlist"><div class="sub">'+t('rv4_queue')+' · '+q.length+'</div>'+q.map(function(x){var s=stageOf(x);return '<button class="ri '+(x.id===V.sel?'on':'')+'" data-v4sel="'+esc(x.id)+'"><div class="tt">'+esc(x.title||x.slug||x.id)+'</div><div class="row"><span class="mono sub">'+esc(x.lang||'')+'</span>'+stPill4(s,V.rev&&V.rev[x.id]&&V.rev[x.id].fix)+qcB(x.qc&&x.qc.post,'POST')+'</div></button>'}).join('')+'</div>';
 var x=q.find(function(v){return v.id===V.sel}),r=(V.rev&&V.rev[x.id])||{},s=stageOf(x),i=STAGES.indexOf(s),next=STAGES[i+1];
 var fixes=(x.fixes||[]).length?'<ul class="fix">'+x.fixes.slice(0,12).map(function(f){return '<li>'+esc(typeof f==='string'?f:(f.msg||JSON.stringify(f)))+'</li>'}).join('')+'</ul>':'<div class="sub">'+t('rv4_nofix')+'</div>';
 var hist=(r.history||[]).slice(-6).reverse().map(function(h){return '<li><span class="mono sub">'+esc(ago(h.at))+'</span> '+stPill4(h.stage)+(h.note?' '+esc(h.note):'')+(h.fix?' <span class="pill bad">'+esc(t('st4_fix'))+'</span>':'')+'</li>'}).join('');
 var thumb=x.thumb?'<img class="vthumb" src="'+su(x.thumb)+'" alt="" loading="lazy" referrerpolicy="no-referrer">':'<div class="vthumb ph">16:9</div>';
 var gate=(x.qc&&x.qc.post&&+x.qc.post.score>=92&&!x.qc.post.critical)||(s!=='final_review');
 var det='<div class="card"><div class="rdet"><div>'+thumb+'<div class="row" style="margin-top:8px;flex-wrap:wrap">'+(x.mp4?'<a class="btn sm" href="'+su(x.mp4)+'" target="_blank" rel="noopener noreferrer">▶ '+t('rv4_mp4')+'</a>':'<span class="sub">'+t('rv_nofile')+'</span>')+(x.run_url||x.run_id?'<a class="btn sm" href="'+su(x.run_url||GH+'/actions/runs/'+x.run_id)+'" target="_blank" rel="noopener noreferrer">'+t('rv4_run')+' ↗</a>':'')+'</div></div>'+
  '<div class="form"><div class="tt" style="font:600 17px var(--hd)">'+esc(x.title||x.id)+'</div><div class="row" style="flex-wrap:wrap">'+stPill4(s,r.fix)+qcB(x.qc&&x.qc.pre,'PRE')+qcB(x.qc&&x.qc.post,'POST')+'<span class="mono sub">'+esc(x.lang||'')+(x.duration_s?' · '+Math.round(x.duration_s/60)+' min':'')+'</span><span class="sub">'+t('rv4_upd')+' '+esc(ago(x.updated||r.at))+'</span></div>'+
  '<div><div class="sub" style="margin-bottom:4px">'+t('rv4_fixes')+'</div>'+fixes+'</div>'+
  (r.note?'<div class="note warn">'+t('rv4_lastnote')+': '+esc(r.note)+'</div>':'')+
  '<label>'+t('rv4_note')+'<textarea class="inp" id="v4-note" rows="2" placeholder="'+t('rv4_note_ph')+'"></textarea></label>'+
  (gate?'':'<div class="note bad">'+t('rv4_gate')+'</div>')+
  '<div class="dact" style="justify-content:flex-start;flex-wrap:wrap">'+(next?'<button class="btn pri" data-v4="adv"'+(gate&&can('write')?'':' disabled')+'>'+t('rv4_adv')+' → '+esc(t('st4_'+next))+'</button>':'<span class="pill ok">'+t('rv4_done')+'</span>')+'<button class="btn bad" data-v4="fix"'+(can('write')?'':' disabled')+'>'+t('rv4_fix')+'</button>'+(i>0?'<button class="btn sm" data-v4="back">← '+esc(t('st4_'+STAGES[i-1]))+'</button>':'')+'</div>'+
  (hist?'<div><div class="sub">'+t('rv4_hist')+'</div><ul class="hist">'+hist+'</ul></div>':'')+'</div></div></div>';
 return kp+'<div class="rev">'+list+det+'</div>'}
function blogView(){if(V.blog===null)return load(t('rv4_loading'));
 if(V.blogErr&&!V.blog.length)return '<div class="card"><div class="empty">'+t('rv4_err')+' ('+esc(V.blogErr)+')</div></div>';
 var q=V.blog.slice().sort(function(a,b){var o={needs_review:0,drafted:1,queued:2};return ((o[a.state]!=null?o[a.state]:5)-(o[b.state]!=null?o[b.state]:5))||(b.score||0)-(a.score||0)});
 if(!q.length)return '<div class="card"><div class="empty">'+t('rv4_bempty')+'</div></div>';
 if(!V.bsel||!q.find(function(x){return x.story_id===V.bsel}))V.bsel=q[0].story_id;
 var x=q.find(function(s){return s.story_id===V.bsel});loadStory(x.story_id);var st=V.st[x.story_id];
 var list='<div class="rlist"><div class="sub">'+t('rv4_stories')+' · '+q.length+'</div>'+q.map(function(s){return '<button class="ri '+(s.story_id===V.bsel?'on':'')+'" data-v4bsel="'+esc(s.story_id)+'"><div class="tt">'+esc(s.title)+'</div><div class="row"><span class="pill '+(s.state==='needs_review'?'warn':s.state==='published'||s.state==='approved'?'ok':'')+'">'+esc(t('bs_'+s.state)||s.state)+'</span><span class="mono sub">'+esc(s.score==null?'':'★'+s.score)+'</span>'+(s.breaking?'<span class="pill bad">breaking</span>':'')+'</div></button>'}).join('')+'</div>';
 var arts=st?Object.keys(st.artifacts||{}).sort().map(function(k){var a=st.artifacts[k];return '<tr><td class="mono">'+esc(k)+'</td><td><span class="pill '+(a.state==='needs_review'?'warn':a.state==='approved'||a.state==='published'?'ok':a.state==='rejected'||a.state==='failed'?'bad':'')+'">'+esc(t('bs_'+a.state)||a.state)+'</span></td><td>'+(a.gates_ok===true?'<span class="pill ok">✓</span>':a.gates_ok===false?'<span class="pill bad">✗</span>':'—')+'</td><td><button class="btn sm" data-v4copy="'+esc(cmd(x.story_id,k,'approve'))+'">'+t('rv4_approve')+'</button> <button class="btn sm" data-v4copy="'+esc(cmd(x.story_id,k,'reject'))+'">'+t('rv4_reject')+'</button></td></tr>'}).join(''):'';
 var det='<div class="card"><div class="tt" style="font:600 17px var(--hd)">'+esc(x.title)+'</div><div class="row" style="margin:6px 0 10px;flex-wrap:wrap"><span class="mono sub">'+esc(x.story_id)+'</span><span class="sub">'+t('rv4_upd')+' '+esc(ago(x.updated))+'</span>'+(x.url?'<a href="'+su(x.url)+'" target="_blank" rel="noopener noreferrer">'+t('rv4_src')+' ↗</a>':'')+'</div>'+
  (st?'<table class="dtable"><thead><tr><th>'+t('rv4_art')+'</th><th>'+t('rv4_state')+'</th><th>'+t('rv4_gates')+'</th><th></th></tr></thead><tbody>'+(arts||'<tr><td colspan="4" class="sub">—</td></tr>')+'</tbody></table>':'<div class="skel" style="height:60px"></div>')+
  '<div class="row" style="margin-top:12px;flex-wrap:wrap"><button class="btn pri" data-v4copy="'+esc(cmd(x.story_id,'*','approve'))+'">'+t('rv4_approve_all')+'</button><a class="btn" href="'+GH+'/actions/workflows/news-approve.yml" target="_blank" rel="noopener noreferrer">'+t('rv4_open_wf')+' ↗</a></div><div class="sub" style="margin-top:8px">'+t('rv4_bhow')+'</div></div>';
 return '<div class="rev">'+list+det+'</div>'}
function cmd(id,pat,act){return 'gh workflow run news-approve.yml -f story_id='+id+' -f pattern="'+pat+'" -f action='+act}
function schedView(){if(V.vid===null)loadVid();var L=lanes(),lim=limits(),all=schedAll(),days=[];for(var d=0;d<7;d++){var x=new Date();x.setDate(x.getDate()+d);x.setHours(12,0,0,0);days.push(x)}
 var head='<tr><th>'+t('rv4_ch')+'</th>'+days.map(function(d){return '<th class="mono">'+d.toLocaleDateString(window.LANG==='vi'?'vi-VN':'en-US',{weekday:'short',day:'numeric'})+'</th>'}).join('')+'</tr>';
 var ytDay={};all.forEach(function(s){var c=L.find(function(l){return l.id===s.ch});if(c&&c.platform==='youtube'){var k=dayKey(s.at);ytDay[k]=(ytDay[k]||0)+1}});
 var rows=L.map(function(c){return '<tr><td><span class="dot '+(c.platform==='youtube'?'yt':'fb')+'"></span>'+esc(c.name||c.id)+'</td>'+days.map(function(d){var k=dayKey(d),n=all.filter(function(s){return s.ch===c.id&&dayKey(s.at)===k}),over=c.platform==='youtube'?(ytDay[k]||0)>lim.yt:n.length>lim.fb;return '<td class="'+(over?'over':n.length?'has':'')+'">'+(n.length?n.map(function(s){return '<div class="chip" title="'+esc(s.id)+'">'+esc(new Date(s.at).toTimeString().slice(0,5))+' '+esc(s.id.split('.')[0].slice(0,14))+'</div>'}).join(''):'')+'</td>'}).join('')+'</tr>'}).join('');
 var ready=(V.vid||[]).filter(function(x){return stageOf(x)==='approved'});
 var form=ready.length?'<div class="card"><h3>'+t('rv4_plan')+'</h3><div class="form" style="grid-template-columns:repeat(auto-fit,minmax(180px,1fr));display:grid;gap:10px"><label>'+t('rv4_video')+'<select class="inp" id="v4-sv">'+ready.map(function(x){return '<option value="'+esc(x.id)+'">'+esc(x.title||x.id)+'</option>'}).join('')+'</select></label><label>'+t('rv4_ch')+'<select class="inp" id="v4-sc">'+L.map(function(c){return '<option value="'+esc(c.id)+'">'+(c.platform==='youtube'?'YT · ':'FB · ')+esc(c.name||c.id)+'</option>'}).join('')+'</select></label><label>'+t('rv_publish_at')+'<input type="datetime-local" class="inp" id="v4-sa"></label></div><div class="row" style="margin-top:10px"><button class="btn pri" data-v4="sched"'+(can('write')?'':' disabled')+'>'+t('rv4_sched_btn')+'</button><span class="sub">'+t('rv4_lim').replace('{yt}',lim.yt).replace('{fb}',lim.fb)+'</span></div></div>':'<div class="card"><div class="empty">'+t('rv4_noready')+'</div></div>';
 return form+'<div class="card" style="overflow:auto"><h3>'+t('rv4_week')+'</h3><table class="dtable sched">'+head+rows+'</table><div class="sub" style="margin-top:8px">'+t('rv4_lim').replace('{yt}',lim.yt).replace('{fb}',lim.fb)+'</div></div>'}
/* ---------- actions ---------- */
function now(){return new Date().toISOString()}
async function setStage(x,stage,note,fix){var r=V.rev[x.id]||{id:x.id},h=(r.history||[]).concat([{stage:stage,note:note||'',by:S.user||'',at:now()}]).slice(-30);
 var patch={fix:!!fix,stage:stage,note:note||'',by:S.user||'',at:now(),history:h,slug:x.slug||'',lang:x.lang||''};
 if(!S.live){V.rev[x.id]=Object.assign(r,patch);return}
 await window.fsSet('reviews',x.id,patch,true);V.rev[x.id]=Object.assign(r,patch);mergeReview();window.logAct&&window.logAct(x.id+' → '+stage,'review',x.id)}
function toast(m){var e=document.createElement('div');e.className='toast';e.setAttribute('role','status');e.textContent=m;document.body.appendChild(e);setTimeout(function(){e.remove()},3200)}
document.addEventListener('click',async function(e){var b=e.target.closest('[data-v4tab],[data-v4sel],[data-v4bsel],[data-v4copy],[data-v4],[data-u4]');if(!b)return;
 if(b.dataset.v4tab){V.tab=b.dataset.v4tab;return rr()}
 if(b.dataset.v4sel){V.sel=b.dataset.v4sel;return rr()}
 if(b.dataset.v4bsel){V.bsel=b.dataset.v4bsel;return rr()}
 if(b.dataset.v4copy){var c=b.dataset.v4copy;try{await navigator.clipboard.writeText(c);toast(t('rv4_copied'))}catch(err){window.prompt(t('rv4_copy'),c)}return}
 if(b.dataset.u4)return uAct(b);
 var a=b.dataset.v4,x=(V.vid||[]).find(function(v){return v.id===V.sel});
 try{
  if(a==='reload'){V.at={};V.st={};V.tab==='blog'?loadBlog(true):loadVid(true);return rr()}
  if(a==='adv'&&x){var i=STAGES.indexOf(stageOf(x));if(STAGES[i+1]){b.disabled=true;await setStage(x,STAGES[i+1],($('v4-note')||{}).value);toast(t('rv4_saved'))}}
  if(a==='back'&&x){var j=STAGES.indexOf(stageOf(x));if(j>0)await setStage(x,STAGES[j-1],($('v4-note')||{}).value)}
  if(a==='fix'&&x){var n=(($('v4-note')||{}).value||'').trim();if(!n){toast(t('rv4_need_note'));$('v4-note')&&$('v4-note').focus();return}await setStage(x,stageOf(x),n,true);toast(t('rv4_saved'))}
  if(a==='sched'){var id=$('v4-sv').value,ch=$('v4-sc').value,at=$('v4-sa').value;if(!at){toast(t('rv4_need_time'));return}var iso=new Date(at).toISOString(),L=lanes(),c=L.find(function(l){return l.id===ch}),lim=limits(),k2=dayKey(iso),same=schedAll().filter(function(s){var cc=L.find(function(l){return l.id===s.ch});return dayKey(s.at)===k2&&(c.platform==='youtube'?cc&&cc.platform==='youtube':s.ch===ch)}).length;
   if(same>=(c.platform==='youtube'?lim.yt:lim.fb)&&!confirm(t('rv4_over')))return;
   var r=V.rev[id]||{id:id},sc=Object.assign({},r.sched||{});sc[ch]=iso;if(S.live)await window.fsSet('reviews',id,{sched:sc},true);V.rev[id]=Object.assign(r,{sched:sc});mergeReview();toast(t('rv4_saved'))}
 }catch(err){toast(t('rv4_fail')+': '+(err.message||err))}
 rr()});
/* ---------- Site accounts (Users tab) ---------- */
var A={c:null,list:null,cur:null,more:true,err:null,at:0,q:'',found:null,blocked:{},cfg:null,loading:0};
function F(){return window.__fb}
async function aLoad(force){if(A.loading||(!force&&A.at&&Date.now()-A.at<TTL))return;if(!S.live){A.c={};A.list=[];A.at=Date.now();return rr()}A.loading=1;var f=F(),Q=f.F,db=f.db,col=Q.collection(db,'users');
 try{var wk=Q.Timestamp.fromDate(new Date(Date.now()-7*864e5)),td=new Date();td.setHours(0,0,0,0);
  var cs=await Promise.all([Q.getCountFromServer(col),Q.getCountFromServer(Q.query(col,Q.where('createdAt','>=',wk))),Q.getCountFromServer(Q.query(col,Q.where('prefs.news','==',true))),Q.getCountFromServer(Q.collection(db,'blocklist')),Q.getCountFromServer(Q.query(col,Q.where('updatedAt','>=',Q.Timestamp.fromDate(td)))).catch(function(){return null})]);
  A.c={total:cs[0].data().count,week:cs[1].data().count,news:cs[2].data().count,blocked:cs[3].data().count,active:cs[4]?cs[4].data().count:null};window.cnt&&window.cnt('r',5);
  var pc=await Q.getDoc(Q.doc(db,'publicConfig','accounts')).catch(function(){return null});A.cfg=pc&&pc.exists()?pc.data():{};
  A.list=null;A.cur=null;A.more=true;await aPage();A.err=null}catch(e){A.err=String(e.code||e.message||e);A.c=A.c||{};A.list=A.list||[]}
 A.loading=0;A.at=Date.now();rr()}
async function aPage(){var f=F(),Q=f.F,col=Q.collection(f.db,'users'),q=A.cur?Q.query(col,Q.orderBy('createdAt','desc'),Q.startAfter(A.cur),Q.limit(50)):Q.query(col,Q.orderBy('createdAt','desc'),Q.limit(50));
 var s=await Q.getDocs(q);window.cnt&&window.cnt('r',s.size||1);A.cur=s.docs[s.docs.length-1]||A.cur;A.more=s.size===50;var rows=s.docs.map(function(d){return Object.assign({id:d.id},d.data())});A.list=(A.list||[]).concat(rows);
 var ids=rows.map(function(r){return r.id});for(var i=0;i<ids.length;i+=30){var part=ids.slice(i,i+30);var b=await Q.getDocs(Q.query(Q.collection(f.db,'blocklist'),Q.where(Q.documentId(),'in',part)));window.cnt&&window.cnt('r',b.size||1);b.docs.forEach(function(d){A.blocked[d.id]=d.data()})}}
function tsS(v){if(!v)return '—';var d=v.toDate?v.toDate():new Date(v);return isNaN(d)?'—':window.fmtDT(d.toISOString())}
function uRow(u){var bl=!!A.blocked[u.id],p=u.prefs||{};return '<tr><td>'+esc(u.email||'—')+'</td><td>'+esc(u.name||'')+'</td><td class="mono sub">'+esc(tsS(u.createdAt))+'</td><td class="mono">'+esc(p.lang||'')+'</td><td>'+(p.news?'<span class="pill ok">✓</span>':'')+'</td><td>'+(bl?'<span class="pill bad">'+t('ua_blocked')+'</span>':'')+'</td><td style="white-space:nowrap">'+(can('admin')?'<button class="btn sm '+(bl?'':'bad')+'" data-u4="'+(bl?'unblock':'block')+'" data-id="'+esc(u.id)+'">'+t(bl?'ua_unblock':'ua_block')+'</button> <button class="btn sm" data-u4="del" data-id="'+esc(u.id)+'" title="'+t('ua_del_t')+'">🗑</button>':'')+'</td></tr>'}
function accounts(){aLoad();var c=A.c;
 if(!c)return '<div class="card"><h3>'+t('ua_title')+'</h3><div class="skel" style="height:80px"></div></div>';
 var tile=function(k,v,h){return '<div class="kt"><div class="l">'+t(k)+'</div><div class="v mono">'+(v==null?'—':window.fmtNum?window.fmtNum(v):v)+'</div><div class="d">'+(h||'&nbsp;')+'</div></div>'};
 var est=c.active!=null?t('ua_est').replace('{r}',Math.round(c.active*4.5)).replace('{w}',Math.round(c.active*1.5)):'';
 var rows=(A.found||A.list||[]).map(uRow).join('');
 var cfg=A.cfg||{};
 return '<div class="card focus"><div class="row" style="justify-content:space-between;flex-wrap:wrap"><h3>'+t('ua_title')+'</h3><span class="sub">'+t('ua_cache')+'</span></div>'+(A.err?'<div class="note bad">'+t('rv4_err')+' ('+esc(A.err)+')</div>':'')+
  '<div class="ktiles k5">'+tile('ua_total',c.total)+tile('ua_week',c.week)+tile('ua_news',c.news)+tile('ua_blk',c.blocked)+tile('ua_active',c.active,est)+'</div>'+
  '<div class="row" style="margin:12px 0;flex-wrap:wrap"><input class="inp" id="u4-q" type="email" placeholder="'+t('ua_search')+'" value="'+esc(A.q)+'" style="max-width:320px"><button class="btn sm" data-u4="find">'+t('ua_find')+'</button>'+(A.found?'<button class="btn sm" data-u4="clear">✕</button>':'')+
  '<span style="flex:1"></span>'+(can('admin')?'<label class="chk"><input type="checkbox" data-u4="cfg" data-k="signIn"'+(cfg.signIn===false?'':' checked')+'><span>'+t('ua_signin')+'</span></label><label class="chk"><input type="checkbox" data-u4="cfg" data-k="sync"'+(cfg.sync===false?'':' checked')+'><span>'+t('ua_sync')+'</span></label>':'')+'</div>'+
  '<div style="overflow:auto"><table class="sticky dtable"><thead><tr><th>Email</th><th>'+t('ua_name')+'</th><th>'+t('ua_created')+'</th><th>'+t('ua_lang')+'</th><th>'+t('ua_newsl')+'</th><th>'+t('ua_status')+'</th><th></th></tr></thead><tbody>'+(rows||'<tr><td colspan="7"><div class="empty">'+t('ua_empty')+'</div></td></tr>')+'</tbody></table></div>'+
  (!A.found&&A.more&&(A.list||[]).length?'<div class="row" style="margin-top:10px"><button class="btn sm" data-u4="more">'+t('ua_more')+'</button><span class="sub">'+(A.list||[]).length+' / '+(c.total==null?'?':c.total)+'</span></div>':'')+
  '<div class="sub" style="margin-top:10px">'+t('ua_auth_hint')+' <a href="https://console.firebase.google.com/project/autoviral-studio-qk/authentication/users" target="_blank" rel="noopener noreferrer">Firebase Console ↗</a></div></div>'}
async function uAct(b){var a=b.dataset.u4,id=b.dataset.id,f=F();if(!f||!S.live)return;var Q=f.F,db=f.db;
 try{
  if(a==='more'){b.disabled=true;await aPage()}
  if(a==='find'){var q=($('u4-q').value||'').trim().toLowerCase();A.q=q;if(!q){A.found=null}else{var s=await Q.getDocs(Q.query(Q.collection(db,'users'),Q.where('email','==',q),Q.limit(5)));window.cnt&&window.cnt('r',s.size||1);A.found=s.docs.map(function(d){return Object.assign({id:d.id},d.data())})}}
  if(a==='clear'){A.found=null;A.q=''}
  if(a==='block'){var why=prompt(t('ua_why'),'');if(why===null)return;await window.fsSet('blocklist',id,{at:new Date().toISOString(),reason:why||''});A.blocked[id]={reason:why};A.c.blocked=(A.c.blocked||0)+1;window.logAct&&window.logAct('block '+id,'user',id);toast(t('ua_done_block'))}
  if(a==='unblock'){await window.fsDel('blocklist',id);delete A.blocked[id];A.c.blocked=Math.max(0,(A.c.blocked||1)-1);window.logAct&&window.logAct('unblock '+id,'user',id);toast(t('rv4_saved'))}
  if(a==='del'){if(!confirm(t('ua_del_c')))return;await window.fsDel('users/'+id+'/data','main').catch(function(){});await window.fsDel('users',id);A.list=(A.list||[]).filter(function(u){return u.id!==id});A.c.total=Math.max(0,(A.c.total||1)-1);window.logAct&&window.logAct('delete user data '+id,'user',id);toast(t('ua_done_del'))}
  if(a==='cfg'){var o={};o[b.dataset.k]=b.checked;await window.fsSet('publicConfig','accounts',o,true);A.cfg=Object.assign(A.cfg||{},o);toast(t('rv4_saved'))}
 }catch(err){toast(t('rv4_fail')+': '+(err.code||err.message||err))}
 rr()}
document.addEventListener('keydown',function(e){if(e.key==='Enter'&&e.target&&e.target.id==='u4-q'){var b=document.querySelector('[data-u4="find"]');b&&b.click()}});
var oldUsers=R.users;R.users=function(){return accounts()+'<h3 style="margin:22px 0 8px">'+t('ua_admins')+'</h3>'+oldUsers()};

/* ---------- v15: feed Today / Video studio / Calendar from the review JSON (Firestore `videos` is not written by CI) ---------- */
var CORE={draft_silent:'voice',visual_approved:'voice',voiced:'render',final_review:'review',approved:'review'};
function mergeReview(){if(!S.live||!V.vid)return;var keep=(S.vid||[]).filter(function(v){return v.src!=='review'}),out=[];
 V.vid.forEach(function(x){var r=(V.rev&&V.rev[x.id])||{},st=stageOf(x),sc=r.sched||{},chs=Object.keys(sc).filter(function(k){return sc[k]});
  var base={id:x.id,rid:x.id,src:'review',title:x.title||x.slug||x.id,lang:x.lang||'',platform:'youtube',channel:'yt-'+(x.lang||''),format:'long',duration_s:x.duration_s||0,file:x.mp4||'',updated_at:x.updated||r.at||'',stage:r.fix?'render':CORE[st]||'render',qc:x.qc};
  if(st==='approved'&&chs.length)chs.forEach(function(ch){var L=lanes().find(function(l){return l.id===ch})||{};out.push(Object.assign({},base,{id:x.id+'@'+ch,channel:ch,platform:L.platform||(ch.indexOf('fb')===0?'facebook':'youtube'),stage:'scheduled',scheduled_at:sc[ch]}))});
  else out.push(base)});
 var seen={};keep.forEach(function(v){seen[v.id]=1});S.vid=keep.concat(out.filter(function(v){return !seen[v.id]}))}
var _pv=window.patchVideo;window.patchVideo=async function(v,patch){if(!v||v.src!=='review')return _pv.apply(this,arguments);
 var x=(V.vid||[]).find(function(y){return y.id===v.rid});if(!x)return;Object.assign(v,patch);
 if(patch.scheduled_at!==undefined){var r=V.rev[x.id]||{id:x.id},sc=Object.assign({},r.sched||{});if(patch.scheduled_at)sc[v.channel]=patch.scheduled_at;else delete sc[v.channel];if(S.live)await window.fsSet('reviews',x.id,{sched:sc},true);V.rev[x.id]=Object.assign(r,{sched:sc})}
 if(patch.stage==='scheduled'&&stageOf(x)!=='approved')await setStage(x,'approved','');
 else if(patch.stage==='failed')await setStage(x,stageOf(x),'failed',true);
 mergeReview()};
var _la=window.loadAll;window.loadAll=async function(force){await _la.apply(this,arguments);if(force){V.at.vid=0}loadVid(force);mergeReview()};
window.REVIEW4=V;window.mergeReview=mergeReview;
})();
