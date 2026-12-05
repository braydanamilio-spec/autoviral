(function(){var K=AppKit,$=K.$,T=K.t,D,M,rowsCur=[];
var PEERS=['claude-opus-5-5','claude-sonnet-5-5','claude-haiku-5-5','gpt-6.2-astra','gpt-6.2-sol','gpt-6-luna','gemini-4-carbon','gemini-4-hydrogen','gemini-3.8-flash','gemini-3.5-flash-lite'];
var P={chat:[3000,500,1000],rag:[150000,800,200],agent:[60000,2000,500],bulk:[1500,200,20000]};
var f={tin:$('#tin'),tout:$('#tout'),rpd:$('#rpd')},flt={};
function v(e){return Math.max(0,+e.value||0)}
function ctxL(m){return m.ctxl||K.num(m.ctx)}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function all(){var muse=M.models.map(function(m){var o={};for(var k in m)o[k]=m[k];o.muse=true;o.maker='Meta';return o});
 var peers=D.models.filter(function(m){return !m.dep&&(flt.all||PEERS.indexOf(m.id)>=0)}).map(function(m){var o={};for(var k in m)o[k]=m[k];o.api=true;o.open=false;o.maker=D.providers[m.p].name.replace(/\s*\(.*\)/,'');return o});
 return muse.concat(peers)}
function run(){if(!D||!M)return;var tin=v(f.tin),tout=v(f.tout),rpd=v(f.rpd),req=rpd*30;
 var list=all().filter(function(m){return (!flt.muse||m.muse)&&(!flt.open||m.open)&&(!flt.api||m.api)&&(!flt.m1||m.ctx>=1e6)});
 list.forEach(function(m){m.fits=!m.ctx||tin+tout<=m.ctx;m.cost=(m.in!=null&&m.api)?K.calc.cost(m,tin,tout,req).total:null;m.eff=m.in!=null?K.eff(m,tin):null});
 list.sort(function(a,b){var x=a.cost==null||!a.fits?1e18:a.cost,y=b.cost==null||!b.fits?1e18:b.cost;return x-y||a.n.localeCompare(b.n)});
 var best=list.filter(function(m){return m.cost!=null&&m.fits})[0],bm=list.filter(function(m){return m.muse&&m.cost!=null&&m.fits})[0];
 $('#kBest').textContent=best?K.usd(best.cost):'–';$('#kBestN').textContent=T('k_best')+(best?': '+best.n:'');
 $('#kMuse').textContent=bm?K.usd(bm.cost):'–';$('#kMuseN').textContent=T('k_muse')+(bm?': '+bm.n:'');
 $('#kOpen').textContent=K.num(list.filter(function(m){return m.open}).length);
 rowsCur=list;
 $('#rows').innerHTML=list.length?list.map(function(m){
  var acc=m.open?'<a href="'+esc(m.weights)+'" rel="noopener">'+T('a_open')+'</a>':m.preview?T('a_preview'):T('a_api');if(m.train)acc+=' · '+T('a_train');
  var lic=m.open?'<a href="'+esc(m.lic_url)+'" rel="noopener">'+esc(m.lic)+'</a>':T('a_closed');
  var pr=m.eff?K.usd(m.eff.in)+' / '+K.usd(m.eff.out)+(m.long&&tin>m.long.over?' *':''):(m.open?T('a_self'):'–');
  var mo=!m.fits?T('no_fit'):m.cost==null?'–':K.usd(m.cost);
  var src=m.psrc||m.src||(D.providers[m.p]&&D.providers[m.p].price_src);
  return '<tr class="'+(m.muse?'muse':'')+'"><td><a href="'+esc(src)+'" rel="noopener">'+esc(m.n)+'</a><br><span class="small">'+esc(m.maker)+(m.size?' · '+esc(m.size):'')+(m.use?' · '+esc(T('u_'+m.use)):'')+'</span></td><td>'+acc+'</td><td>'+lic+'</td><td>'+(m.ctx?ctxL(m):'–')+'</td><td>'+pr+'</td><td class="'+(m===best?'best':'')+'">'+mo+'</td><td>'+(m.rel||'–')+'</td></tr>'}).join(''):'<tr><td colspan="7">'+T('empty')+'</td></tr>';
 K.state.set({i:f.tin.value,o:f.tout.value,r:f.rpd.value,f:Object.keys(flt).filter(function(k){return flt[k]}).join('.')})}
function fam(){$('#fam').innerHTML=M.family.map(function(x){return '<div class="card"><h4>'+esc(x.n)+'</h4><span class="st '+x.st+'">'+esc(T('st_'+x.st))+'</span> <span class="small">'+(x.rel||T('no_date'))+'</span><p>'+esc(T('fam_'+x.k,{p:x.price||''}))+'</p><a class="small" href="'+esc(x.src)+'" rel="noopener">'+T('src')+'</a></div>'}).join('');
 var L=M.limits;$('#notes').innerHTML=['n_contrib','n_ember','n_open','n_api','n_video'].map(function(k){return '<li>'+esc(T(k,{rpm:K.num(L.rpm),tpm:K.num(L.tpm),s:K.usd(L.search_per_1k)}))+'</li>'}).join('');
 K.fresh($('#upd'),{date:K.oldest([M.verified].concat(D.models.map(function(m){return m.verified}))),src:[[M.api.pricing,'Meta Model API'],[D.providers.anthropic.price_src,'Anthropic'],[D.providers.openai.price_src,'OpenAI'],[D.providers.google.price_src,'Google']]})}
function md(){var h='| '+[T('c_model'),T('c_access'),T('c_ctx'),T('c_price'),T('c_month')].join(' | ')+' |\n|---|---|---|---|---|\n';
 return T('rep_title',{i:f.tin.value,o:f.tout.value,r:f.rpd.value})+'\n\n'+h+rowsCur.map(function(m){return '| '+[m.n+K.ov.mark(m),m.open?T('a_open')+' ('+m.lic+')':m.preview?T('a_preview'):T('a_api'),m.ctx?ctxL(m):'–',m.eff?'$'+m.eff.in+' / $'+m.eff.out:'–',!m.fits?T('no_fit'):m.cost==null?'–':K.usd(m.cost)].join(' | ')+' |'}).join('\n')+'\n\n'+T('verified',{d:M.verified})+' · '+location.href.split('#')[0]}
function csv(){var q=function(s){s=String(s==null?'':s);return /[",\n]/.test(s)?'"'+s.replace(/"/g,'""')+'"':s};
 return ['model,maker,open_weights,licence,context_tokens,usd_in_per_1m,usd_out_per_1m,usd_per_month,released,source'].concat(rowsCur.map(function(m){return [m.n+(m.ovr?' (user override)':''),m.maker,m.open?'yes':'no',m.lic||'',m.ctx||'',m.eff?m.eff.in:'',m.eff?m.eff.out:'',m.fits&&m.cost!=null?m.cost.toFixed(2):'',m.rel||'',m.psrc||m.src||(D.providers[m.p]&&D.providers[m.p].price_src)].map(q).join(',')})).join('\n')}
Promise.all([K.models(),K.data('muse')]).then(function(r){D=r[0];M=r[1];K.ov.apply(M.models);K.ovPanel($('#upd').parentNode,M.models.filter(function(m){return m.in!=null}).concat(D.models.filter(function(m){return !m.dep&&!M.models.some(function(x){return x.id===m.id})})));var s=K.state.get();if(s.i!=null)f.tin.value=s.i;if(s.o!=null)f.tout.value=s.o;if(s.r!=null)f.rpd.value=s.r;
 (s.f||'').split('.').forEach(function(k){if(k){flt[k]=true;var b=$('[data-f="'+k+'"]');if(b)b.setAttribute('aria-pressed','true')}});fam();run()});
window.addEventListener('apps:ov',run);
var rd=K.debounce(run,80);Object.keys(f).forEach(function(k){f[k].addEventListener('input',rd)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-p]');if(b){var q=P[b.getAttribute('data-p')];f.tin.value=q[0];f.tout.value=q[1];f.rpd.value=q[2];run();return}
 var c=e.target.closest('[data-f]');if(c){var k=c.getAttribute('data-f');flt[k]=!flt[k];c.setAttribute('aria-pressed',String(!!flt[k]));run()}});
$('#cpy').addEventListener('click',function(){K.copy(md(),this)});
$('#dl').addEventListener('click',function(){K.download('muse-vs-claude-gpt-gemini.csv',csv(),'text/csv;charset=utf-8')});
})();
