(function(){var K=AppKit,$=K.$,D,cur;
var f={mdl:$('#mdl'),sys:$('#sys'),task:$('#task'),steps:$('#steps'),tool:$('#tool'),out:$('#out'),runs:$('#runs'),cache:$('#cache'),hit:$('#hit')};
var P={code:[12000,600,30,2500,500,40,90],research:[4000,300,12,6000,700,20,80],support:[3000,250,5,800,300,500,95]};
function v(e){return Math.max(0,+e.value||0)}
function bad(){return Object.keys(f).some(function(k){var e=f[k];if(e.type!=='number')return false;return e.validity.badInput||e.value!==''&&(e.min!==''&&+e.value<+e.min||e.max!==''&&+e.value>+e.max)})}
function run(){if(!D)return;var m=D.models.filter(function(x){return x.id===f.mdl.value})[0]||D.models[0];
 var o={sys:v(f.sys),task:v(f.task),steps:Math.min(500,Math.max(1,v(f.steps))),tool:v(f.tool),out:v(f.out),cache:f.cache.checked,h:Math.min(100,v(f.hit))/100},runs=v(f.runs);
 K.freshModels($('#upd'),D,[m.id]);
 var a=K.calc.agent(m,o);
 $('#kRun').textContent=K.usd(a.total);$('#kMonth').textContent=K.usd(a.total*runs*30);
 $('#kSave').textContent=o.cache&&a.no>0?K.num((a.no-a.yes)/a.no*100,1)+'%':'–';
 $('#kCtx').textContent=K.num(a.last);
 $('#detail').textContent=K.t('detail',{n:K.num(o.steps),ti:K.num(a.tin),to:K.num(a.tout),no:K.usd(a.no),yes:K.usd(a.yes)});
 var w=$('#warn'),msg=[];if(bad())msg.push(K.t('w_range'));if(a.last>m.ctx)msg.push(K.t('w_ctx',{c:K.num(m.ctx)}));if(m.long&&a.maxIn>m.long.over)msg.push(K.t('w_long',{o:K.num(m.long.over)}));if(o.cache&&m.min&&o.sys+o.task<m.min)msg.push(K.t('w_min',{m:K.num(m.min)}));if(o.cache&&m.p!=='anthropic')msg.push(K.t('w_auto'));
 w.hidden=!msg.length;w.textContent=msg.join(' ');
 var mx=0;a.steps.forEach(function(s){if(s.c>mx)mx=s.c});var show=a.steps.length>60?a.steps.filter(function(s,i){return i%Math.ceil(a.steps.length/60)===0}):a.steps;
 $('#chart').innerHTML=show.map(function(s){return '<i style="height:'+(mx?Math.max(3,s.c/mx*100):3)+'%" title="'+K.t('step')+' '+s.i+': '+K.usd(s.c)+'"></i>'}).join('');
 var l=a.steps[a.steps.length-1],fst=a.steps[0];$('#chartTxt').textContent=a.steps.length<2?'':K.t('chart_txt',{a:K.usd(fst.c),b:K.usd(l.c),n:l.i});
 K.state.set({m:m.id,s:f.sys.value,t:f.task.value,n:f.steps.value,tl:f.tool.value,o:f.out.value,r:f.runs.value,c:f.cache.checked?1:0,h:f.hit.value});
 cur={m:m,o:o,a:a,runs:runs}}
function rep(){var q=cur;return [K.t('rep_title'),'model: '+q.m.n+K.ov.mark(q.m),'steps: '+q.o.steps+', system+tools '+q.o.sys+', task '+q.o.task+', tool result '+q.o.tool+', output '+q.o.out+' tokens per step','prompt caching: '+(q.o.cache?'on, hit '+Math.round(q.o.h*100)+'%':'off'),'per run: '+K.usd(q.a.total)+' (no cache '+K.usd(q.a.no)+')','per month ('+q.runs+' runs/day x 30): '+K.usd(q.a.total*q.runs*30),'prices verified '+(q.m.verified||D.updated)+', list prices, estimate only',location.href.split('#')[0]].join('\n')}
K.models().then(function(d){D=d;K.fillModels(f.mdl,d.models.filter(function(m){return !m.dep}),d.providers);var s=K.state.get();f.mdl.value=s.m||'claude-sonnet-5-5';if(!f.mdl.value)f.mdl.selectedIndex=0;
 [['sys','s'],['task','t'],['steps','n'],['tool','tl'],['out','o'],['runs','r'],['hit','h']].forEach(function(x){if(s[x[1]]!=null)f[x[0]].value=s[x[1]]});if(s.c!=null)f.cache.checked=String(s.c)==='1';
 K.ovPanel($('#upd').parentNode,d.models.filter(function(m){return !m.dep}));var a=$('#src');a.href=d.providers.anthropic.cache_src;a.textContent=K.t('src');run()});
window.addEventListener('apps:ov',run);
var rd=K.debounce(run,60);Object.keys(f).forEach(function(k){f[k].addEventListener('input',rd);f[k].addEventListener('change',rd)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-p]');if(!b)return;var q=P[b.getAttribute('data-p')];f.sys.value=q[0];f.task.value=q[1];f.steps.value=q[2];f.tool.value=q[3];f.out.value=q[4];f.runs.value=q[5];f.hit.value=q[6];f.cache.checked=true;run()});
$('#cpy').addEventListener('click',function(){K.copy(rep(),this)});
$('#dl').addEventListener('click',function(){K.download('agent-cost-steps.csv',['step,input_tokens,cost_usd'].concat(cur.a.steps.map(function(s){return s.i+','+s.inp+','+s.c.toFixed(6)})).join('\n'),'text/csv;charset=utf-8')});

/* hand current values to the "Continue with" links */
K.next(function(){var q=cur;if(!q||!q.o)return {};return {'prompt-caching-calculator':{m:q.m.id,pre:q.o.sys,out:q.o.out,c:Math.round(q.o.steps*Math.max(1,q.runs))}}});
})();
