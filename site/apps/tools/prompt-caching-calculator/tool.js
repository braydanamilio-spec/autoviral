(function(){var K=AppKit,$=K.$,D,cur;
var f={mdl:$('#mdl'),pre:$('#pre'),dyn:$('#dyn'),out:$('#out'),calls:$('#calls'),hit:$('#hit'),ttl:$('#ttl'),hrs:$('#hrs')};
var P={chat:[8000,300,400,50,80],rag:[30000,800,500,500,90],agent:[15000,2000,600,1000,95]};
function v(e){return Math.max(0,+e.value||0)}
function bad(){return Object.keys(f).some(function(k){var e=f[k];if(e.type!=='number'||e.closest('[hidden]'))return false;return e.validity.badInput||e.value!==''&&(e.min!==''&&+e.value<+e.min||e.max!==''&&+e.value>+e.max)})}
function money(x){return x<0?'−'+K.usd(-x):K.usd(x)}
function run(){if(!D)return;var m=D.models.filter(function(x){return x.id===f.mdl.value})[0]||D.models[0];
 K.freshModels($('#upd'),D,[m.id]);
 var pre=v(f.pre),dyn=v(f.dyn),out=v(f.out),N=Math.max(1,v(f.calls)),h=Math.min(100,v(f.hit))/100,hrs=v(f.hrs);
 var C=K.calc.cache(m,{pre:pre,dyn:dyn,out:out,N:N,h:h,ttl:f.ttl.value,hrs:hrs}),p=C.p,wr=C.wr,no=C.no,yes=C.yes,W=C.W,R=C.R;
 var sv=no-yes;$('#kNo').textContent=K.usd(no);$('#kYes').textContent=K.usd(yes);$('#kSave').textContent=money(sv);$('#kPct').textContent=no>0?K.num(sv/no*100,1)+'%':'–';
 $('#hrsBox').hidden=!p.stor;
 $('#detail').textContent=K.t('detail',{w:K.num(W,1),r:K.num(R,1),pw:wr,pr:p.cr,pi:p.in});
 var wn=$('#warn');if(m.min&&pre<m.min){wn.hidden=false;wn.textContent=K.t('warn_min',{m:K.num(m.min),n:m.n})}else if(m.p==='openai'||m.p==='google'){wn.hidden=false;wn.textContent=K.t('warn_other')}else wn.hidden=true;
 if(bad()){wn.textContent=K.t('w_range')+(wn.hidden?'':' '+wn.textContent);wn.hidden=false}
 K.state.set({m:m.id,pre:f.pre.value,dyn:f.dyn.value,out:f.out.value,c:f.calls.value,h:f.hit.value,t:f.ttl.value,hr:f.hrs.value});cur={m:m,no:no,yes:yes,sv:sv,N:N,pre:pre}}
function rep(){return [K.t('rep_title'),cur.m.n+K.ov.mark(cur.m)+': prefix '+cur.pre+' tokens, '+cur.N+' calls','without cache '+K.usd(cur.no),'with cache '+K.usd(cur.yes),'saved '+money(cur.sv),location.href.split('#')[0]].join('\n')}
K.models().then(function(d){D=d;K.fillModels(f.mdl,d.models,d.providers);var s=K.state.get();f.mdl.value=s.m||'claude-sonnet-5-5';
 [['pre','pre'],['dyn','dyn'],['out','out'],['calls','c'],['hit','h'],['ttl','t'],['hrs','hr']].forEach(function(a){if(s[a[1]])f[a[0]].value=s[a[1]]});
 K.ovPanel($('#upd').parentNode,d.models);var a=$('#src');a.href=d.providers.anthropic.cache_src;a.textContent=K.t('src_cache');run()});
window.addEventListener('apps:ov',run);
Object.keys(f).forEach(function(k){f[k].addEventListener('input',run)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-p]');if(!b)return;var q=P[b.getAttribute('data-p')];f.pre.value=q[0];f.dyn.value=q[1];f.out.value=q[2];f.calls.value=q[3];f.hit.value=q[4];run()});
$('#cpy').addEventListener('click',function(){K.copy(rep(),this)});

/* hand current values to the "Continue with" links */
K.next(function(){return {'agent-cost-estimator':{m:f.mdl.value}}});
})();
