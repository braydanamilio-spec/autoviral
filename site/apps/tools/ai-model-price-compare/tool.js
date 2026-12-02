(function(){var K=AppKit,$=K.$,D,sort='month',asc=true,pv='all',cur=[];
var wi=$('#wi'),wo=$('#wo'),wc=$('#wc'),hid=$('#hid');
function rows(){var I=Math.max(0,+wi.value||0),O=Math.max(0,+wo.value||0),C=Math.max(0,+wc.value||0);
 return D.models.filter(function(m){return (pv==='all'||m.p===pv)&&(!hid.checked||!m.dep)&&m.ctx>=C}).map(function(m){var p=K.eff(m,C);return {m:m,p:p,n:m.n,in:p.in,out:p.out,cr:p.cr,ctx:m.ctx,month:I*p.in+O*p.out}})}
function run(){if(!D)return;var r=rows();r.sort(function(a,b){var x=a[sort],y=b[sort];if(typeof x==='string')return asc?x.localeCompare(y):y.localeCompare(x);return asc?x-y:y-x});
 $('#rows').innerHTML=r.map(function(a){return '<tr><td>'+a.n+(a.m.dep?' <span class="badge">'+K.t('deprecated')+'</span>':'')+(a.m.note?'<div class="small">'+a.m.note+'</div>':'')+'</td><td class="n">$'+a.in+'</td><td class="n">$'+a.out+'</td><td class="n">'+(a.cr!=null?'$'+a.cr:'–')+'</td><td class="n">'+K.num(a.ctx)+'</td><td class="n">'+K.usd(a.month)+'</td><td class="n small">'+(a.m.verified||'')+'</td></tr>'}).join('')||'<tr><td colspan="7">'+K.t('none')+'</td></tr>';
 K.state.set({i:wi.value,o:wo.value,c:wc.value,pv:pv,s:sort,a:asc?1:0,h:hid.checked?1:''});cur=r}
K.models().then(function(d){D=d;var s=K.state.get();if(s.i)wi.value=s.i;if(s.o)wo.value=s.o;if(s.c)wc.value=s.c;if(s.pv)pv=s.pv;if(s.s)sort=s.s;if(s.a)asc=s.a==='1';hid.checked=s.h==='1';
 K.$$('[data-pv]').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-pv')===pv)});
 K.badge($('#upd'),d);$('#srcs').innerHTML=K.t('sources')+' '+Object.keys(d.providers).map(function(k){var p=d.providers[k];return '<a href="'+p.price_src+'" rel="noopener">'+p.name+' ('+K.t('price')+')</a> · <a href="'+p.limits_src+'" rel="noopener">'+K.t('limits')+'</a>'}).join(' | ');run()});
[wi,wo,wc,hid].forEach(function(e){e.addEventListener('input',run)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-pv]');if(b){pv=b.getAttribute('data-pv');K.$$('[data-pv]').forEach(function(x){x.setAttribute('aria-pressed',x===b)});run();return}
 b=e.target.closest('[data-s]');if(b){var k=b.getAttribute('data-s');if(sort===k)asc=!asc;else{sort=k;asc=true}run()}});
function cardOpts(){var r=cur.slice().sort(function(a,b){return a.month-b.month}).filter(function(a){return !a.m.dep});if(!r.length)return {};var t=r[0];return {kicker:K.t('card_kick'),title:K.t('cheapest')+': '+wi.value+'M in + '+wo.value+'M out',big:K.usd(t.month),sub:t.n+' · '+K.t('per_month'),rows:r.slice(0,4).map(function(a){return [a.n,K.usd(a.month)]}),foot:K.t('card_foot')+' · '+D.updated}}
$('#cardDl').addEventListener('click',function(){K.cardPng(cardOpts(),'model-price-compare.png')});
$('#cardCp').addEventListener('click',function(){K.cardCopy(cardOpts(),this)});
$('#csv').addEventListener('click',function(){var q=function(s){return '"'+String(s).split('"').join('""')+'"'};
 K.download('ai-model-prices-'+D.updated+'.csv',['model,input_usd_per_1m,output_usd_per_1m,cached_input_usd_per_1m,context_tokens,source,verified'].concat(cur.map(function(a){return [q(a.n),a.in,a.out,a.cr==null?'':a.cr,a.ctx,q(D.providers[a.m.p].price_src),a.m.verified||D.providers[a.m.p].verified].join(',')})).join('\n'),'text/csv;charset=utf-8')});
})();
