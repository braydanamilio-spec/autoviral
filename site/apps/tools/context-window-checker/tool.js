(function(){var K=AppKit,$=K.$,D,cur=[];
var ta=$('#txt'),tk=$('#tk'),rsv=$('#rsv'),cu=$('#cust');
function need(){return tk.value!==''?+tk.value:K.estimate(ta.value)}
function run(){if(!D)return;var n=need(),r=Math.max(0,+rsv.value||0),tot=n+r;
 var list=D.models.map(function(m){return {n:m.n,ctx:m.ctx,p:m.p,ovr:m.ovr}});if(+cu.value>0)list.push({n:K.t('custom_name'),ctx:+cu.value,p:'custom'});
 list.sort(function(a,b){return a.ctx-b.ctx||a.n.localeCompare(b.n)});
 var fit=0,html='';cur=[];
 list.forEach(function(m){var pct=tot/m.ctx*100,ok=pct<=100;if(ok)fit++;
  html+='<div style="margin:10px 0"><div class="row" style="justify-content:space-between"><b>'+m.n+(m.ovr?' <span class="badge">'+K.t('ov_active')+'</span>':'')+'</b><span class="small">'+K.num(m.ctx)+' · '+(ok?'✓ '+K.t('fits'):'✗ '+K.t('nofit'))+' · '+(pct<0.1?'<0.1':K.num(pct,1))+'%</span></div><div class="bar'+(pct>100?' over':pct>80?' warn':'')+'" role="img" aria-label="'+m.n+' '+K.num(Math.min(pct,999),1)+'%"><i style="width:'+Math.min(100,pct)+'%"></i></div></div>';
  cur.push(m.n+K.ov.mark(m)+': '+(ok?'fits':'does not fit')+' ('+K.num(pct,1)+'% of '+K.num(m.ctx)+')')});
 $('#list').innerHTML=html;$('#kNeed').textContent=(tk.value!==''?'':'≈ ')+K.num(tot);$('#kPages').textContent='≈ '+K.num(n*0.75/500,0);$('#kFit').textContent=fit+' / '+list.length;
 K.state.set({n:tk.value,r:rsv.value,c:cu.value,t:ta.value.length<1200?ta.value:''})}
K.models().then(function(d){D=d;var s=K.state.get();if(s.n)tk.value=s.n;if(s.r)rsv.value=s.r;if(s.c)cu.value=s.c;ta.value=s.t||'';K.freshModels($('#upd'),d);K.ovPanel($('#upd').parentNode,d.models,['ctx']);run()});
window.addEventListener('apps:ov',run);
[ta,tk,rsv,cu].forEach(function(e){e.addEventListener('input',run)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-n]');if(b){tk.value=b.getAttribute('data-n');run()}});
$('#cpy').addEventListener('click',function(){K.copy(K.t('rep_title')+'\n'+K.t('need_is',{n:K.num(need()+(+rsv.value||0))})+'\n'+cur.join('\n')+'\n'+location.href.split('#')[0],this)});

/* hand current values to the "Continue with" links */
K.next(function(){var n=need();return {'ai-token-counter':ta.value&&ta.value.length<1200?{t:ta.value}:{},'ai-model-price-compare':{c:n}}});

/* AI mode ✦: exact input tokens from Anthropic / Gemini count endpoints with the user's own key; fills the token field */
var aiBox=$('#aiCtx'),aiMsg=$('#aiCtxMsg');
function aiPick(p){return D&&D.models.filter(function(m){return m.p===p&&!m.dep&&K.ai&&K.ai.ok(m)})[0]}
function aiPaint(){if(!aiBox||!K.ai)return;K.$$('[data-ac]',aiBox).forEach(function(b){b.parentNode.removeChild(b)});var n=0;
 [['anthropic','Anthropic'],['google','Gemini']].forEach(function(x){var m=aiPick(x[0]);if(!m)return;n++;var b=document.createElement('button');b.className='btn sm';b.type='button';b.setAttribute('data-ac',x[0]);b.textContent=K.t('k_exact',{p:x[1]});aiBox.insertBefore(b,aiMsg)});
 aiBox.hidden=!n}
if(aiBox){window.addEventListener('apps:keys',aiPaint);K.models().then(function(){setTimeout(aiPaint)});
 aiBox.addEventListener('click',function(e){var b=e.target.closest('[data-ac]');if(!b)return;var m=aiPick(b.getAttribute('data-ac'));if(!m)return;
  if(!ta.value.trim()){ta.focus();aiMsg.textContent=K.t('ai_need_text');return}b.disabled=true;aiMsg.textContent=K.t('k_busy');
  K.ai.count(m,ta.value).then(function(n){if(typeof n!=='number')throw 0;tk.value=n;run();aiMsg.textContent=K.t('k_ok')+' · '+m.n+': '+K.num(n)},function(e){aiMsg.textContent=K.ai.err(e,m)}).then(function(){b.disabled=false})})}
})();
