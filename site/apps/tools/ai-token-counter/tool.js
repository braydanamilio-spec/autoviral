(function(){var K=AppKit,$=K.$,D,cur;
var ta=$('#txt'),mdl=$('#mdl'),outT=$('#outTok'),req=$('#reqs'),ex=$('#exact');
function est(){var o=ex.value!==''?+ex.value:K.estimate(ta.value);return {n:o,exact:ex.value!==''}}
function calc(m,tok,o,r){var p=K.eff(m,tok);return {p:p,cin:tok/1e6*p.in*r,cout:o/1e6*p.out*r}}
function run(){
 if(!D)return;var m=D.models.filter(function(x){return x.id===mdl.value})[0]||D.models[0];
 K.freshModels($('#upd'),D);
 var e=est(),o=Math.max(0,+outT.value||0),r=Math.max(1,+req.value||1),c=calc(m,e.n,o,r);
 $('#kTok').textContent=(e.exact?'':'≈ ')+K.num(e.n);
 $('#kRange').textContent=e.exact?K.t('exact_used'):K.num(Math.round(e.n*.8))+' – '+K.num(Math.round(e.n*1.3));
 $('#kCW').textContent=K.num(ta.value.length)+' / '+K.num(K.words(ta.value));
 $('#kCost').textContent=K.usd(c.cin+c.cout);
 $('#costDetail').textContent=K.t('detail',{i:K.usd(c.cin),o:K.usd(c.cout),r:K.num(r),pi:c.p.in,po:c.p.out});
 var used=e.n+o,pct=m.ctx?used/m.ctx*100:0,bar=$('#fitBar');bar.className='bar'+(pct>100?' over':pct>80?' warn':'');bar.firstElementChild.style.width=Math.min(100,pct)+'%';
 $('#fitTxt').textContent=K.t('fit_txt',{u:K.num(used),c:K.num(m.ctx),p:pct<0.1?'<0.1':K.num(pct,1)})+(pct>100?' '+K.t('fit_over'):'');
 var rows=D.models.map(function(x){var q=calc(x,e.n,o,r);return {x:x,c:q.cin+q.cout,p:q.p}}).sort(function(a,b){return a.c-b.c});
 $('#cmp').innerHTML=rows.map(function(a){return '<tr'+(a.x.id===m.id?' style="background:var(--s2)"':'')+'><td>'+a.x.n+'</td><td class="n">$'+a.p.in+'</td><td class="n">$'+a.p.out+'</td><td class="n">'+K.usd(a.c)+'</td></tr>'}).join('');
 var s={m:m.id,o:o,r:r,x:ex.value};if(ta.value.length<1200)s.t=ta.value;K.state.set(s);
 $('#agentHint').hidden=r<5;cur={m:m,e:e,o:o,r:r,c:c}}
function report(){var q=cur;return [K.t('rep_title'),'model: '+q.m.n+' ('+q.m.id+')','input tokens: '+(q.e.exact?'':'~')+q.e.n+(q.e.exact?' (exact, user supplied)':' (heuristic estimate)'),'output tokens: '+q.o,'requests: '+q.r,'cost: '+K.usd(q.c.cin+q.c.cout)+' (input '+K.usd(q.c.cin)+', output '+K.usd(q.c.cout)+')','prices: $'+q.c.p.in+' in / $'+q.c.p.out+' out per 1M tokens, verified '+D.updated+K.ov.mark(q.m),location.href.split('#')[0]].join('\n')}
K.models().then(function(d){D=d;K.fillModels(mdl,d.models,d.providers);
 var s=K.state.get();mdl.value=s.m||'claude-sonnet-5-5';if(s.o)outT.value=s.o;if(s.r)req.value=s.r;if(s.x)ex.value=s.x;ta.value=s.t||K.t(K.lang==='en'?'pre1_text':'pre2_text');
 var a=$('#srcLink');if(a)a.parentNode.removeChild(a);K.ovPanel($('#upd').parentNode,d.models);run()});
window.addEventListener('apps:ov',run);
var runD=K.debounce(run,80);[ta,mdl,outT,req,ex].forEach(function(el){el.addEventListener('input',function(e){if(e.isTrusted===false)run();else runD()})/* a loaded file updates at once */});
document.addEventListener('click',function(e){var b=e.target.closest('[data-pre]');if(b){var pn=b.getAttribute('data-pre');ta.value=K.t('pre'+pn+'_text');if(pn==='4'){outT.value=600;req.value=25}run()}
 if(e.target.closest('[data-clear]')){ta.value='';run();ta.focus()}});
$('#cpy').addEventListener('click',function(){K.copy(report(),this)});
function cardOpts(){var q=cur;if(!q)return {};return {kicker:K.t('card_kick'),title:K.t('rep_title'),big:K.usd(q.c.cin+q.c.cout),sub:q.m.n+' · '+(q.e.exact?'':'≈ ')+K.num(q.e.n)+' → '+K.num(q.o)+' tokens × '+K.num(q.r),rows:[[K.t('k_tokens'),(q.e.exact?'':'≈ ')+K.num(q.e.n)],[K.t('in_price'),'$'+q.c.p.in+' / 1M'],[K.t('out_price'),'$'+q.c.p.out+' / 1M'],[K.t('updated'),D.updated]],foot:K.t('card_foot')+K.ov.mark(q.m)}}
$('#cardDl').addEventListener('click',function(){K.cardPng(cardOpts(),'token-cost.png')});
$('#cardCp').addEventListener('click',function(){K.cardCopy(cardOpts(),this)});
$('#dl').addEventListener('click',function(){K.download('token-estimate.txt',report())});

/* AI mode ✦ (optional): exact count from the provider's own count-tokens endpoint with the user's key (AI connections) */
var aiB=$('#aiBox'),aiC=$('#aiCount'),aiM=$('#aiMsg');
function aiProv(){var m=D&&D.models.filter(function(x){return x.id===mdl.value})[0];if(!m||!K.keys)return null;var id=m.p==='anthropic'?'anthropic':m.p==='google'?'gemini':null;return id&&K.keys.has(id)?{id:id,m:m}:null}
function aiPaint(){var a=aiProv();aiB.hidden=!a;aiM.textContent='';if(a)aiC.textContent=K.t('k_exact',{p:a.id==='gemini'?'Gemini':'Anthropic'})}
function aiJson(r,f){if(!r.ok)return Promise.reject(r.status);return r.json().then(function(j){return f(j)})}
aiC.addEventListener('click',function(){var a=aiProv();if(!a||!ta.value.trim())return;aiM.textContent=K.t('k_busy');aiC.disabled=true;
 var req=a.id==='anthropic'
  ?K.keys.fetch('anthropic','/v1/messages/count_tokens',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({model:a.m.id,messages:[{role:'user',content:ta.value}]})}).then(function(r){return aiJson(r,function(j){return j.input_tokens})})
  :K.keys.fetch('gemini','/v1beta/models/'+encodeURIComponent(a.m.id)+':countTokens',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({contents:[{parts:[{text:ta.value}]}]})}).then(function(r){return aiJson(r,function(j){return j.totalTokens})});
 req.then(function(n){if(typeof n!=='number')throw new Error('?');ex.value=n;var d=ex.closest('details');if(d)d.open=true;aiM.textContent=K.t('k_ok')+' · '+a.m.n;run()},function(e){aiM.textContent=typeof e==='number'?K.t('k_bad')+' ('+e+')':K.t('k_err',{host:a.id==='gemini'?'generativelanguage.googleapis.com':'api.anthropic.com'})}).then(function(){aiC.disabled=false})});
mdl.addEventListener('change',aiPaint);window.addEventListener('apps:keys',aiPaint);K.models().then(aiPaint);

/* hand current values to the "Continue with" links */
K.next(function(){var q=cur;if(!q||!q.e)return {};return {'context-window-checker':{n:q.e.n,r:q.o},'ai-model-price-compare':{c:q.e.n+q.o},'prompt-caching-calculator':{m:q.m.id,pre:q.e.n,out:q.o,c:q.r}}});
})();
