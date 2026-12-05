/* Muse API request builder: writes server-side code for Meta's Model API. Never sends a request and never asks for a key. */
(function(){'use strict';var W0=window,K=W0.AppKit;
/* ---- pure core (tests/test_muse.cjs) ---- */
var PATH={responses:'/responses',chat:'/chat/completions',messages:'/messages'};
var EFF={responses:['minimal','low','medium','high','xhigh','max'],chat:['minimal','low','medium','high','xhigh','max'],messages:['low','medium','high','xhigh']};
function body(o){var b={model:o.model},t=o.temp===''||o.temp==null?null:+o.temp,e=o.effort||'';
 if(o.proto==='responses'){if(o.sys)b.instructions=o.sys;b.input=o.usr;if(o.max)b.max_output_tokens=+o.max;if(t!=null)b.temperature=t;if(o.stream)b.stream=true;if(e)b.reasoning={effort:e}}
 else if(o.proto==='chat'){var ms=[];if(o.sys)ms.push({role:'developer',content:o.sys});ms.push({role:'user',content:o.usr});b.messages=ms;if(o.max)b.max_completion_tokens=+o.max;if(t!=null)b.temperature=t;if(o.stream)b.stream=true;if(e)b.reasoning_effort=e}
 else{b.max_tokens=+o.max||1024;if(o.sys)b.system=o.sys;b.messages=[{role:'user',content:o.usr}];if(t!=null)b.temperature=Math.min(1,t);if(o.stream)b.stream=true;if(e){b.thinking={type:'adaptive'};b.output_config={effort:e}}}
 return b}
function warns(o){var w=[],t=o.temp===''||o.temp==null?null:+o.temp;
 if(o.proto==='responses'&&o.max&&+o.max<16)w.push(['w_min16']);
 if(o.proto==='messages'&&!o.max)w.push(['w_req_max']);
 if(t!=null&&(t<0||t>2))w.push(['w_temp_range']);
 if(o.proto==='messages'&&t!=null&&t>1)w.push(['w_temp_clamp']);
 if(t!=null&&t!==1)w.push(['w_temp_default']);
 if(/-contributor$/.test(o.model))w.push(['w_contrib']);
 if(/-contributor$/.test(o.model)&&o.effort==='max')w.push(['w_contrib_max']);
 if(o.effort&&EFF[o.proto].indexOf(o.effort)<0)w.push(['w_effort']);
 if(o.proto==='messages')w.push(['w_stateless']);else if(o.proto==='responses'&&o.sys)w.push(['w_instr']);
 if(o.max&&+o.max<2048)w.push(['w_reason_budget']);
 return w}
function pyLit(v,ind){ind=ind||'';var n=ind+'    ';if(v===null)return 'None';if(v===true)return 'True';if(v===false)return 'False';if(typeof v==='number')return String(v);if(typeof v==='string')return JSON.stringify(v);
 if(Array.isArray(v))return '['+v.map(function(x){return pyLit(x,ind)}).join(', ')+']';
 var ks=Object.keys(v);return '{\n'+ks.map(function(k){return n+JSON.stringify(k)+': '+pyLit(v[k],n)}).join(',\n')+'\n'+ind+'}'}
function code(o,lang,base){var b=body(o),url=base+PATH[o.proto],js=JSON.stringify(b,null,2);
 if(lang==='json')return js;
 if(lang==='curl')return 'curl '+url+(o.stream?' -N':'')+' \\\n  -H "Authorization: Bearer $MODEL_API_KEY" \\\n  -H "Content-Type: application/json" \\\n  -d \''+js.replace(/'/g,"'\\''")+'\'';
 if(lang==='py')return ['# pip install requests  ·  export MODEL_API_KEY=...  (server side only)','import os, requests','','r = requests.post(','    "'+url+'",','    headers={"Authorization": f"Bearer {os.environ[\'MODEL_API_KEY\']}"},','    json='+pyLit(b,'    ')+',','    timeout=300,'+(o.stream?'\n    stream=True,':''),')','r.raise_for_status()',o.stream?'for line in r.iter_lines():\n    if line:\n        print(line.decode())':'print(r.json())'].join('\n');
 return ['// Node.js 18+ (server side only): MODEL_API_KEY=... node call.mjs','const res = await fetch("'+url+'", {','  method: "POST",','  headers: {','    "Authorization": `Bearer ${process.env.MODEL_API_KEY}`,','    "Content-Type": "application/json",','  },','  body: JSON.stringify('+js.replace(/\n/g,'\n  ')+'),','});','if (!res.ok) throw new Error(`${res.status} ${await res.text()}`);',o.stream?'for await (const chunk of res.body) process.stdout.write(chunk);':'console.log(JSON.stringify(await res.json(), null, 2));'].join('\n')}
W0.MRB={body:body,warns:warns,code:code,pyLit:pyLit,EFF:EFF,PATH:PATH};
if(!document.getElementById('mrb')||!K)return;
/* ---- UI ---- */
var $=K.$,T=K.t,M,proto='responses',out='curl';
var f={mdl:$('#mdl'),sys:$('#sys'),usr:$('#usr'),max:$('#max'),temp:$('#temp'),eff:$('#eff'),calls:$('#calls'),stream:$('#stream')};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function fillEff(){var cur=f.eff.value;f.eff.innerHTML='<option value="">'+esc(T('eff_default'))+'</option>'+EFF[proto].map(function(e){return '<option>'+e+'</option>'}).join('');if(EFF[proto].indexOf(cur)>=0)f.eff.value=cur}
function opts(){return {proto:proto,model:f.mdl.value,sys:f.sys.value.trim(),usr:f.usr.value.trim()||'Hello',max:f.max.value,temp:f.temp.value.trim(),effort:f.eff.value,stream:f.stream.checked}}
function run(){if(!M)return;var o=opts(),m=M.models.filter(function(x){return x.id===o.model})[0];
 $('#code').textContent=code(o,out,M.api.base);
 $('#protoNote').textContent=T('pn_'+proto);
 var ws=warns(o);$('#warn').innerHTML=ws.length?ws.map(function(w){return '<li>'+esc(T(w[0]))+'</li>'}).join(''):'<li class="ok">'+esc(T('w_none'))+'</li>';
 var tin=K.estimate(o.sys+'\n'+o.usr)+8,c=m?K.calc.cost(m,tin,+o.max||0,1).total:0,calls=Math.max(0,+f.calls.value||0);
 if(m)K.fresh($('#upd'),{date:M.verified,src:[[m.psrc,M.api.name+' · '+T('s_price')],[M.api.protocols,T('s_proto')],[M.api.docs,T('s_docs')]]});
 $('#kIn').textContent='~'+K.num(tin);$('#kCall').textContent=K.usd(c);$('#kMonth').textContent=K.usd(c*calls*30);$('#kMonthL').textContent=T('k_month',{n:K.num(calls)});
 K.state.set({p:proto,o:out,m:o.model,x:f.max.value,t:f.temp.value,e:f.eff.value,s:o.stream?1:0,c:f.calls.value})}
K.data('muse').then(function(d){M=d;K.ov.apply(M.models);K.ovPanel($('#upd').parentNode,M.models.filter(function(m){return m.api}),['in','out','cr']);var s=K.state.get();
 f.mdl.innerHTML=M.models.filter(function(m){return m.api}).map(function(m){return '<option value="'+m.id+'">'+esc(m.n)+' · '+m.id+'</option>'}).join('');
 if(s.p&&PATH[s.p])proto=s.p;if(s.o)out=s.o;if(s.m)f.mdl.value=s.m;if(!f.mdl.value)f.mdl.selectedIndex=0;if(s.x)f.max.value=s.x;if(s.t!=null)f.temp.value=s.t;if(s.c)f.calls.value=s.c;f.stream.checked=s.s==='1';
 K.$$('[data-pr]').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-pr')===proto))});K.$$('[data-o]').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-o')===out))});
 fillEff();if(s.e)f.eff.value=s.e;
 $('#authL').href=M.api.auth;run()});
window.addEventListener('apps:ov',run);
var rd=K.debounce(run,80);Object.keys(f).forEach(function(k){f[k].addEventListener('input',rd);f[k].addEventListener('change',rd)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-pr]');if(b){proto=b.getAttribute('data-pr');K.$$('[data-pr]').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});fillEff();run();return}
 var c=e.target.closest('[data-o]');if(c){out=c.getAttribute('data-o');K.$$('[data-o]').forEach(function(x){x.setAttribute('aria-pressed',String(x===c))});run()}});
$('#cpy').addEventListener('click',function(){K.copy($('#code').textContent,this)});
$('#dl').addEventListener('click',function(){var ext={curl:'sh',py:'py',node:'mjs',json:'json'}[out];K.download('muse-'+proto+'.'+ext,$('#code').textContent+'\n')});
})();
