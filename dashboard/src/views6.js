/* v18: honest states and safety guards. QC on video cards, QC gate on approve, safe rules snippet, setup checklists, "why is this empty". */
(function(){
var R=window.VIEWS,esc=window.esc,su=window.su,GH='https://github.com/braydanamilio-spec/autoviral';
function V4(){return window.REVIEW4||{}}
function item(id){return (V4().vid||[]).find(function(x){return x.id===id})}
function stageOf(x){var r=V4().rev&&V4().rev[x.id];return (r&&r.stage)||x.stage||'draft_silent'}
window.qcPass=function(q){return !!(q&&q.pass!==false&&+q.score>=75&&!q.critical)};
function qcPill(q,k){if(!q||q.score==null)return '<span class="pill">'+k+' —</span>';return '<span class="pill '+(window.qcPass(q)?'ok':'bad')+'">'+k+' '+esc((+q.score).toFixed(1))+'</span>'}
/* what happens next, in plain words */
window.nextStep=function(x){var r=(V4().rev&&V4().rev[x.id])||{},s=stageOf(x),post=x.qc&&x.qc.post;
 if(r.fix)return 'z_next_fix';if(post&&!window.qcPass(post))return 'z_next_qc';
 if(s==='approved')return Object.keys(r.sched||{}).length?'z_next_publish':'z_next_sched';
 return {draft_silent:'z_next_visual',visual_approved:'z_next_voice',voiced:'z_next_final',final_review:'z_next_approve'}[s]||'z_next_visual'};
window.cardExtra=function(v){if(v.src!=='review')return '';var x=item(v.rid);if(!x)return '';var r=(V4().rev&&V4().rev[x.id])||{},q=x.qc||{};
 var why=r.fix?r.note:(q.post&&!window.qcPass(q.post)?((x.fixes||[])[0]&&((x.fixes[0].msg)||x.fixes[0])):'');
 return '<div class="m">'+qcPill(q.post,'QC')+'<span class="sub">'+esc(t('st4_'+stageOf(x)))+'</span>'+(x.mp4?'<span class="pill ok">▶ '+t('z_has_preview')+'</span>':'<span class="pill">'+t('z_no_preview')+'</span>')+'</div>'+
  (why?'<div class="sub">'+esc(String(why).slice(0,120))+'</div>':'')+'<div class="sub"><b>'+t('z_next')+':</b> '+t(window.nextStep(x))+'</div>'};
window.openReview=function(rid){var s=V4();s.tab='video';s.sel=rid;window.go('review')};
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-openrev]');if(b)window.openReview(b.dataset.openrev)});
/* approving from the board, list or bulk bar must pass the same QC gate as the review screen */
var pv=window.patchVideo;window.patchVideo=function(v,patch){
 if(v&&v.src==='review'&&patch&&patch.stage&&patch.stage!==v.stage){
  var x=item(v.rid);
  if(patch.stage==='scheduled'||patch.stage==='published'){if(!x||patch.stage==='published'||(stageOf(x)!=='approved'&&!(stageOf(x)==='final_review'&&window.qcPass(x.qc&&x.qc.post))))return Promise.reject(Object.assign(new Error(t('z_gate')),{code:t('z_gate')}))}
  else if(patch.stage!=='failed')return Promise.reject(Object.assign(new Error(t('z_move_review')),{code:t('z_move_review')}))}
 return pv.apply(this,arguments)};
var rv=R.review;R.review=function(){var h=rv.apply(this,arguments),s=V4(),x=s.tab==='video'&&item(s.sel),top='';
 if(x)top='<div class="alert ok"><div><b>'+t('z_next')+':</b> '+t(window.nextStep(x))+(x.mp4?'':'<div class="sub">'+t('z_no_preview_how')+'</div>')+'</div></div>';
 if(s.tab==='video'||s.tab==='sched')top+='<div class="alert warn" style="margin:8px 0"><b>!</b><span>'+t('z_publish_manual')+'</span></div>';
 return top+h};
/* ---- admins: never generate a rules line that locks the owner out ---- */
function me(){return String(window.S.user||'').toLowerCase()}
function live(a){return a.status!=='revoked'}
window.lastOwner=function(id){var o=window.S.admins.filter(function(a){return a.role==='owner'&&live(a)});return o.length===1&&o[0].id===id};
window.rulesList=function(){var S=window.S,l=S.admins.filter(live).map(function(a){return String(a.email||a.id).toLowerCase()});
 return !S.bootstrap&&l.length&&l.indexOf(me())>=0?l:null};
window.rulesCard=function(){var l=window.rulesList();
 return '<details class="card more"><summary>'+t('z_rules_title')+'</summary>'+(l?'<div class="alert warn" style="margin:8px 0"><b>!</b><span>'+t('z_rules_merge')+'</span></div><textarea class="inp mono" id="rules-out" rows="4" readonly>'+esc('request.auth.token.email in ['+l.map(function(e){return JSON.stringify(e)}).join(', ')+']')+'</textarea><div class="dact" style="justify-content:flex-start;margin-top:8px"><button class="btn sm" data-copyrules="1">'+t('x170')+'</button></div>':'<div class="alert bad" style="margin-top:8px"><b>✕</b><span>'+t('z_rules_block')+'</span></div>')+'</details>'};
/* ---- why is this empty ---- */
function note(h){return '<div class="alert warn" style="margin-bottom:12px"><b>i</b><div style="flex:1">'+h+'</div></div>'}
window.sourceNote=function(k){return note(t(k==='inbox'?'z_inbox_why':'z_reports_why')+' <a href="https://aistepguide.com/contact/" target="_blank" rel="noopener">'+t('z_open_contact')+' ↗</a>')};
/* accounts feature switch: /account/config.js only exists when the site was built with accounts enabled */
var ACC=null;
function probeAccounts(){if(ACC!==null||!window.S.live)return;ACC='?';fetch('/account/config.js',{method:'HEAD',cache:'no-store'}).then(function(r){ACC=r.ok?'on':r.status===404?'off':'?';if(window.CURPAGE()==='users')window.rerender()}).catch(function(){})}
var ru=R.users;R.users=function(){probeAccounts();return (ACC==='off'?note(t('z_acc_off')):'')+ru.apply(this,arguments)};
/* ---- Cloudflare Web Analytics setup, step by step (secret names match .github/workflows/metrics.yml) ---- */
function ext(u,l){return '<a href="'+u+'" target="_blank" rel="noopener">'+l+' ↗</a>'}
window.cfGuide=function(){if(window.MET&&window.MET.web&&window.MET.web.status==='ok')return '';var off=true;
 var steps=[t('z_cf_0'),t('z_cf_1')+' '+ext('https://dash.cloudflare.com/profile/api-tokens','Cloudflare API Tokens'),t('z_cf_2'),t('z_cf_3')+' '+ext(GH+'/settings/secrets/actions','GitHub Secrets'),t('z_cf_4')+' '+ext(GH+'/actions/workflows/metrics.yml','metrics.yml'),t('z_cf_5')];
 return '<details class="more"'+(off?' open':'')+'><summary>'+t('z_cf_title')+'</summary><ol class="steps">'+steps.map(function(s){return '<li>'+s+'</li>'}).join('')+'</ol><button class="btn sm" data-v3="metrefresh">'+t('z_cf_check')+'</button></details>'};
var rc=R.channels;R.channels=function(){return (window.S.live&&!window.S.ch.length?note(t('z_ch_why')):'')+rc.apply(this,arguments)};
})();
