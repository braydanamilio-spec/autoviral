(function(){var K=AppKit,$=K.$;
var ids=['name','desc','stack','arch','cmds','style','dont'],E={};ids.forEach(function(i){E[i]=$('#'+i)});
var tgt=$('#tgt'),g=[$('#g1'),$('#g2'),$('#g3')],res=$('#res');
function bullets(v){return v.split('\n').map(function(l){l=l.trim();return l?(/^[-*] /.test(l)?l:'- '+l):''}).filter(Boolean).join('\n')}
function build(){var o=[],v=function(k){return E[k].value.trim()};
 o.push('# '+(v('name')||K.t('untitled')));
 if(v('desc'))o.push(v('desc'));
 if(v('stack'))o.push('## '+K.t('h_stack')+'\n'+v('stack'));
 if(v('cmds')){var c=v('cmds').split('\n').map(function(l){return l.trim()}).filter(Boolean);o.push('## '+K.t('h_cmds')+'\n```bash\n'+c.join('\n')+'\n```')}
 if(v('arch'))o.push('## '+K.t('h_arch')+'\n'+bullets(v('arch')));
 if(v('style'))o.push('## '+K.t('h_style')+'\n'+bullets(v('style')));
 var gl=[];if(g[0].checked)gl.push(K.t('g1_out'));if(g[1].checked)gl.push(K.t('g2_out'));if(g[2].checked)gl.push(K.t('g3_out'));
 if(gl.length)o.push('## '+K.t('h_git')+'\n'+gl.map(function(x){return '- '+x}).join('\n'));
 if(v('dont'))o.push('## '+K.t('h_dont')+'\n'+bullets(v('dont')));
 return o.join('\n\n')+'\n'}
function run(){var t=build();res.textContent=t;$('#fname').textContent=tgt.value;$('#stat').textContent=K.t('stat',{l:t.split('\n').length,t:K.num(K.estimate(t))});
 var s={tg:tgt.value,g:g.map(function(x){return x.checked?1:0}).join('')};ids.forEach(function(i){if(E[i].value)s[i]=E[i].value});K.state.set(s)}
function fill(k){ids.forEach(function(i){E[i].value=k==='clear'?'':K.t('pr_'+k+'_'+i)});run()}
var s=K.state.get();ids.forEach(function(i){if(s[i])E[i].value=s[i]});if(s.tg)tgt.value=s.tg;if(s.g)g.forEach(function(x,i){x.checked=s.g.charAt(i)==='1'});
if(!ids.some(function(i){return E[i].value}))fill('web');else run();
ids.map(function(i){return E[i]}).concat([tgt]).concat(g).forEach(function(e){e.addEventListener('input',run)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-pr]');if(b)fill(b.getAttribute('data-pr'))});
$('#cpy').addEventListener('click',function(){K.copy(build(),this)});
$('#dl').addEventListener('click',function(){K.download(tgt.value,build(),'text/markdown;charset=utf-8')});
})();
