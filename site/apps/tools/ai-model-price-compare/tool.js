(function(){var K=AppKit,$=K.$,D,sort='month',asc=true,pv='all',cur=[];
var wi=$('#wi'),wo=$('#wo'),wc=$('#wc'),hid=$('#hid');
function rows(){var I=Math.max(0,+wi.value||0),O=Math.max(0,+wo.value||0),C=Math.max(0,+wc.value||0);
 return D.models.filter(function(m){return (pv==='all'||m.p===pv)&&(!hid.checked||!m.dep)&&m.ctx>=C&&m.n.toLowerCase().indexOf($('#fq').value.trim().toLowerCase())>-1}).map(function(m){var p=K.eff(m,C);return {m:m,p:p,n:m.n,in:p.in,out:p.out,cr:p.cr,ctx:m.ctx,month:I*p.in+O*p.out}})}
function run(){if(!D)return;var r=rows();r.sort(function(a,b){var x=a[sort],y=b[sort];if(typeof x==='string')return asc?x.localeCompare(y):y.localeCompare(x);return asc?x-y:y-x});
 var live=r.filter(function(a){return !a.m.dep}),top=live.slice().sort(function(a,b){return a.month-b.month}),max=Math.max.apply(null,r.map(function(a){return a.month}).concat([0]));
 function bar(v,m){return '<i class="cbar" aria-hidden="true"><b style="width:'+(m>0?Math.max(2,Math.round(v/m*100)):0)+'%"></b></i>'}
 var seen={},per=top.filter(function(a){if(seen[a.m.p])return false;seen[a.m.p]=1;return true}),pmax=per.length?per[per.length-1].month:0;
 $('#sum').innerHTML=top.length?'<p class="sumk">'+esc(K.t('cheapest'))+'</p><p class="sumv">'+K.usd(top[0].month)+' <span>'+esc(K.t('per_month'))+'</span></p><p class="sumn">'+esc(top[0].n)+'</p><ul>'+per.map(function(a){return '<li><span>'+esc(a.n)+'</span><strong>'+K.usd(a.month)+'</strong>'+bar(a.month,pmax)+'</li>'}).join('')+'</ul>':'<p class="sumk">'+esc(K.t('none'))+'</p>';
 $('#rows').innerHTML=r.map(function(a){return '<tr'+(top[0]&&a.m===top[0].m?' class="best"':'')+'><td>'+a.n+(a.m.dep?' <span class="badge">'+K.t('deprecated')+'</span>':'')+(a.m.ovr?' <span class="badge">'+K.t('ov_active')+'</span>':'')+(a.m.note?'<div class="small">'+(K.T['n_'+a.m.id]||a.m.note)+'</div>':'')+'</td><td class="n">$'+a.in+'</td><td class="n">$'+a.out+'</td><td class="n">'+(a.cr!=null?'$'+a.cr:'–')+'</td><td class="n">'+K.num(a.ctx)+'</td><td class="n mc">'+K.usd(a.month)+bar(a.month,max)+'</td></tr>'}).join('')||'<tr><td colspan="6">'+K.t('none')+'</td></tr>';
 K.state.set({i:wi.value,o:wo.value,c:wc.value,pv:pv,s:sort,a:asc?1:0,h:hid.checked?1:''});cur=r}
K.models().then(function(d){D=d;setTimeout(aiChips);var s=K.state.get();if(s.i)wi.value=s.i;if(s.o)wo.value=s.o;if(s.c)wc.value=s.c;if(s.pv)pv=s.pv;if(s.s)sort=s.s;if(s.a)asc=s.a==='1';hid.checked=s.h==='1';
 K.$$('[data-pv]').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-pv')===pv)});
 K.freshModels($('#upd'),d);K.ovPanel($('#upd').parentNode,d.models);$('#srcs').innerHTML=K.t('sources')+' '+Object.keys(d.providers).map(function(k){var p=d.providers[k];return '<a href="'+p.price_src+'" rel="noopener">'+p.name+' ('+K.t('price')+')</a> · <a href="'+p.limits_src+'" rel="noopener">'+K.t('limits')+'</a>'}).join(' | ');run()});
window.addEventListener('apps:ov',run);
[wi,wo,wc,hid,$('#fq')].forEach(function(e){e.addEventListener('input',run)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-pv]');if(b){pv=b.getAttribute('data-pv');K.$$('[data-pv]').forEach(function(x){x.setAttribute('aria-pressed',x===b)});run();return}
 b=e.target.closest('[data-s]');if(b){var k=b.getAttribute('data-s');if(sort===k)asc=!asc;else{sort=k;asc=true}run()}});
function cardOpts(){var r=cur.slice().sort(function(a,b){return a.month-b.month}).filter(function(a){return !a.m.dep});if(!r.length)return {};var t=r[0];return {kicker:K.t('card_kick'),title:K.t('cheapest')+': '+wi.value+'M in + '+wo.value+'M out',big:K.usd(t.month),sub:t.n+' · '+K.t('per_month'),rows:r.slice(0,4).map(function(a){return [a.n,K.usd(a.month)]}),foot:K.t('card_foot')+' · '+D.updated+K.ov.mark(r.map(function(a){return a.m}))}}
$('#cardDl').addEventListener('click',function(){K.cardPng(cardOpts(),'model-price-compare.png')});
$('#cardCp').addEventListener('click',function(){K.cardCopy(cardOpts(),this)});
$('#md').addEventListener('click',function(){K.copy(['| Model | Input $/1M | Output $/1M | Context | '+wi.value+'M in + '+wo.value+'M out |','|---|---:|---:|---:|---:|'].concat(cur.map(function(a){return '| '+a.n+' | $'+a.in+' | $'+a.out+' | '+a.ctx+' | '+K.usd(a.month)+' |'})).join('\n')+'\n\nPrices verified '+D.updated+', list prices'+K.ov.mark(cur.map(function(a){return a.m}))+': '+location.href.split('#')[0],this)});
$('#csv').addEventListener('click',function(){var q=function(s){return '"'+String(s).split('"').join('""')+'"'};
 K.download('ai-model-prices-'+D.updated+'.csv',['model,input_usd_per_1m,output_usd_per_1m,cached_input_usd_per_1m,context_tokens,source,verified'].concat(cur.map(function(a){return [q(a.n),a.in,a.out,a.cr==null?'':a.cr,a.ctx,q(D.providers[a.m.p].price_src),a.m.ovr?'user override':a.m.verified||D.providers[a.m.p].verified].join(',')})).join('\n'),'text/csv;charset=utf-8')});

/* AI mode ✦: run one prompt on up to 3 models side by side (latency, tokens, cost at list price) with the user's own keys */
var aiSel=[],aiP=$('#aiP');
function aiList(){return K.ai?K.ai.models(D):[]}
function aiChips(){var L=aiList(),box=$('#aiMs');if(!box)return;aiSel=aiSel.filter(function(id){return L.some(function(m){return m.id===id})});
 if(!aiSel.length){var seen={};L.slice().sort(function(a,b){return (a.in+a.out)-(b.in+b.out)}).forEach(function(m){if(!seen[m.p]&&aiSel.length<3){seen[m.p]=1;aiSel.push(m.id)}})}
 var h='<span class="small">'+K.t('ai_pick')+':</span>';L.forEach(function(m){h+='<button class="chip" type="button" data-am="'+m.id+'" aria-pressed="'+(aiSel.indexOf(m.id)>-1)+'">'+esc(m.n)+'</button>'});box.innerHTML=h}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
if(aiP){aiP.value=K.t('ai_sample');window.addEventListener('apps:keys',aiChips);
 document.addEventListener('click',function(e){var b=e.target.closest('[data-am]');if(!b)return;var id=b.getAttribute('data-am'),i=aiSel.indexOf(id);
  if(i>-1)aiSel.splice(i,1);else{if(aiSel.length>=3)aiSel.shift();aiSel.push(id)}K.$$('[data-am]').forEach(function(x){x.setAttribute('aria-pressed',aiSel.indexOf(x.getAttribute('data-am'))>-1)})});
 $('#aiGo').addEventListener('click',function(){var pr=aiP.value.trim(),go=this,out=$('#aiOut'),st=$('#aiSt');if(!pr||!aiSel.length){aiP.focus();return}
  var ms=aiSel.map(function(id){return aiList().filter(function(m){return m.id===id})[0]}).filter(Boolean),done=[];go.disabled=true;st.textContent=K.t('k_busy');
  out.innerHTML=ms.map(function(m,i){return '<div class="card" data-r="'+i+'"><b>'+esc(m.n)+'</b><span class="small">'+K.t('k_busy')+'</span><pre class="out" hidden></pre></div>'}).join('');
  Promise.all(ms.map(function(m,i){var c=out.querySelector('[data-r="'+i+'"]');
   return K.ai.run(m,pr).then(function(r){done[i]=r;c.querySelector('.small').textContent=K.ai.stat(r)+(r.cut?' · '+K.t('ai_cut'):'');var p=c.querySelector('pre');p.hidden=false;p.textContent=r.text||'–'},
    function(e){c.querySelector('.small').textContent=K.ai.err(e,m)})})).then(function(){go.disabled=false;
   var ok=done.map(function(r,i){return r&&{r:r,i:i}}).filter(Boolean);st.textContent=ok.length?K.t('k_ok'):'';if(ok.length<2)return;
   var f=ok.slice().sort(function(a,b){return a.r.ms-b.r.ms})[0],ch=ok.slice().sort(function(a,b){return a.r.cost-b.r.cost})[0];
   [[f,'ai_fast'],[ch,'ai_cheap']].forEach(function(x){var c=out.querySelector('[data-r="'+x[0].i+'"]');c.classList.add('best');c.querySelector('b').insertAdjacentHTML('afterend',' <span class="badge free">'+K.t(x[1])+'</span>')})})})}
})();
