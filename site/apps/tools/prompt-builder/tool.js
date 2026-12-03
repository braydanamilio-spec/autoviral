(function(){var K=AppKit,$=K.$;
var ids=['role','task','ctx','cons','fmt','tone','ex'],E={};ids.forEach(function(i){E[i]=$('#'+i)});
var style=$('#style'),ol=$('#ol'),clar=$('#clar'),uns=$('#uns'),res=$('#res');
var LB={en:{role:'Role',task:'Task',ctx:'Context',cons:'Constraints',fmt:'Output format',tone:'Audience and tone',ex:'Example',clar:'If anything is unclear, ask me questions before answering.',uns:'If you are not sure, say so instead of guessing.'},
 page:{}};
['role','task','ctx','cons','fmt','tone','ex','clar','uns'].forEach(function(k){LB.page[k]=K.t('lb_'+k)});
if(K.lang==='en'){var po=ol.querySelector('option[value=page]');if(po)po.remove()}
function build(){var L=LB[ol.value],xml=style.value==='xml',parts=[];
 ['role','task','ctx','cons','fmt','tone','ex'].forEach(function(k){var v=E[k].value.trim();if(!v)return;
  if(k==='cons')v=v.split('\n').map(function(l){l=l.trim();return l?(l.charAt(0)==='-'?l:'- '+l):''}).filter(Boolean).join('\n');
  parts.push(xml?'<'+k+'>\n'+v+'\n</'+k+'>':'## '+L[k]+'\n'+v)});
 var ex=[];if(clar.checked)ex.push(L.clar);if(uns.checked)ex.push(L.uns);
 if(ex.length)parts.push(xml?'<rules>\n'+ex.join('\n')+'\n</rules>':ex.join('\n'));
 return parts.join('\n\n')}
function run(){var t=build();res.textContent=t||K.t('empty');var n=K.estimate(t);$('#stat').textContent=K.t('stat',{c:K.num(t.length),t:K.num(n)});
 var s={s:style.value,l:ol.value,c:clar.checked?1:0,u:uns.checked?1:0};ids.forEach(function(i){if(E[i].value)s[i]=E[i].value});K.state.set(s)}
var TP={summary:['role','task','ctx','cons','fmt','tone'],email:['role','task','ctx','cons','fmt','tone'],review:['role','task','ctx','cons','fmt','tone'],study:['role','task','ctx','cons','fmt','tone']};
function fill(k){if(k==='clear'){ids.forEach(function(i){E[i].value=''});run();return}
 TP[k].forEach(function(f){E[f].value=K.t('tp_'+k+'_'+f)});run()}
var s=K.state.get();ids.forEach(function(i){if(s[i])E[i].value=s[i]});if(s.s)style.value=s.s;ol.value=(s.l==='en'||K.lang==='en')?'en':'page';clar.checked=s.c==='1';if(s.u!=null)uns.checked=s.u==='1';
if(!ids.some(function(i){return E[i].value}))fill('summary');else run();
[].concat(ids.map(function(i){return E[i]}),[style,ol,clar,uns]).forEach(function(e){e.addEventListener('input',run)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-t]');if(b)fill(b.getAttribute('data-t'))});
$('#cpy').addEventListener('click',function(){K.copy(build(),this)});
$('#dl').addEventListener('click',function(){K.download('prompt.txt',build())});

/* hand current values to the "Continue with" links */
K.next(function(){var t=build();return {'ai-token-counter':t&&t.length<1200?{t:t}:{}}});

/* AI mode ✦: improve the built prompt and test-run it with the user's own key */
var aiM=$('#aiM'),D=null,SYS='You are an expert prompt engineer. Rewrite the prompt the user sends so a large language model follows it better: clear task, needed context, constraints, output format. Keep the same language, intent, facts and section style (Markdown headings or XML tags). Do not answer the prompt. Return only the improved prompt, with no preamble or commentary.';
function aiFill(){if(!D||!aiM)return;var v=aiM.value,L=D.models.filter(function(m){return !m.dep&&K.ai&&K.ai.ok(m)});
 aiM.innerHTML=L.map(function(m){return '<option value="'+m.id+'">'+m.n.replace(/</g,'&lt;')+'</option>'}).join('');if(v&&L.some(function(m){return m.id===v}))aiM.value=v}
function aiMod(){return D&&D.models.filter(function(m){return m.id===aiM.value})[0]}
function aiGo(btn,prompt,sys,out,st,box){var m=aiMod();if(!m||!prompt.trim())return;btn.disabled=true;$('#aiSt').textContent=K.t('k_busy');
 K.ai.run(m,prompt,{sys:sys,max:sys?1500:K.ai.cap}).then(function(r){box.hidden=false;out.textContent=r.text||'–';st.textContent=m.n+' · '+K.ai.stat(r)+(r.cut?' · '+K.t('ai_cut'):'');$('#aiSt').textContent=K.t('k_ok')},
  function(e){$('#aiSt').textContent=K.ai.err(e,m)}).then(function(){btn.disabled=false})}
if(aiM){K.models().then(function(d){D=d;aiFill()});window.addEventListener('apps:keys',aiFill);
 $('#aiImp').addEventListener('click',function(){aiGo(this,build(),SYS,$('#aiImpOut'),$('#aiImpSt'),$('#aiImpBox'))});
 $('#aiTry').addEventListener('click',function(){aiGo(this,build(),'',$('#aiAnsOut'),$('#aiAnsSt'),$('#aiAnsBox'))});
 $('#aiImpTry').addEventListener('click',function(){aiGo(this,$('#aiImpOut').textContent,'',$('#aiAnsOut'),$('#aiAnsSt'),$('#aiAnsBox'))});
 $('#aiImpCp').addEventListener('click',function(){K.copy($('#aiImpOut').textContent,this)})}
})();
