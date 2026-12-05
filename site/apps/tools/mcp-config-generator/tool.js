(function(){var K=AppKit,$=K.$,$$=K.$$,D,cl='claude-code',out='',fname='';
/* add the new server into a config the visitor already has: other servers and settings are kept. Never saved or shared. */
function merge(c,txt){var el=$('#old'),old=el.value.trim(),msg=$('#mgMsg');msg.textContent='';if(!old)return txt;
 if(c.format==='toml'){var first=old.split('\n').map(function(l){return l.trim()}).filter(function(l){return l&&l.charAt(0)!=='#'})[0]||'';if(!/^(\[\[?\s*("[^"]*"|'[^']*'|[A-Za-z0-9_-]+)(\s*\.\s*("[^"]*"|'[^']*'|[A-Za-z0-9_-]+))*\s*\]\]?\s*(#.*)?$|[A-Za-z0-9_."'-]+\s*=)/.test(first)){msg.textContent=K.t('mg_bad');return ''}
  var head='[mcp_servers.'+f.nm.value.trim(),skip=false,keep=[];old.split('\n').forEach(function(l){var t=l.trim();if(t.charAt(0)==='[')skip=t===head+']'||t.indexOf(head+'.')===0;if(!skip)keep.push(l)});
  return keep.join('\n').trim()+'\n\n'+txt}
 function obj(x){return !!x&&typeof x==='object'&&!Array.isArray(x)}
 try{var o=JSON.parse(old);if(!obj(o)||o[c.root]!==undefined&&!obj(o[c.root]))throw 0;var add=JSON.parse(txt)[c.root];o[c.root]=Object.assign({},o[c.root],add);msg.textContent=K.t('mg_ok',{n:Object.keys(o[c.root]).length});return JSON.stringify(o,null,2)+'\n'}
 catch(e){msg.textContent=K.t('mg_bad');return ''}}
var f={nm:$('#nm'),cmd:$('#cmd'),args:$('#args'),url:$('#url'),hdr:$('#hdr'),env:$('#env')};
function ty(){var r=$('input[name=ty]:checked');return r?r.value:'stdio'}
function lines(s){return s.split(/\r?\n/).map(function(x){return x.trim()}).filter(Boolean)}
function kv(s,sep){var o={},n=0;lines(s).forEach(function(l){var i=l.indexOf(sep);if(i>0){o[l.slice(0,i).trim()]=l.slice(i+1).trim();n++}});return n?o:null}
function sh(a){return /^[A-Za-z0-9_@%+=:,.\/-]+$/.test(a)?a:"'"+a.replace(/'/g,"'\\''")+"'"}
function tq(s){return JSON.stringify(s)}
function check(){var e=[],n=f.nm.value.trim();if(!/^[A-Za-z0-9_-]{1,60}$/.test(n))e.push(K.t('e_name'));
 if(ty()==='stdio'){if(!f.cmd.value.trim())e.push(K.t('e_cmd'))}else{var u=f.url.value.trim();if(!/^https:\/\/[^\s]+$/.test(u)&&!/^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?\//.test(u))e.push(K.t('e_url'))}
 if(/(sk-[A-Za-z0-9_-]{16,}|ghp_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{20,}|xox[baprs]-)/.test(f.env.value+f.hdr.value))e.push(K.t('e_secret'));return e}
function gen(c){var n=f.nm.value.trim(),t=ty(),env=kv(f.env.value,'='),s={};
 if(t==='http'&&!c.http_url_key)return {un:true};
 if(c.format==='toml'){var L=['[mcp_servers.'+n+']'];
  if(t==='stdio'){L.push('command = '+tq(f.cmd.value.trim()));var a=lines(f.args.value);if(a.length)L.push('args = ['+a.map(tq).join(', ')+']')}
  else{L.push('url = '+tq(f.url.value.trim()));var h=kv(f.hdr.value,':');if(h)L.push('http_headers = { '+Object.keys(h).map(function(k){return tq(k)+' = '+tq(h[k])}).join(', ')+' }')}
  if(env){L.push('','[mcp_servers.'+n+'.env]');Object.keys(env).forEach(function(k){L.push(k+' = '+tq(env[k]))})}
  return {txt:L.join('\n')+'\n'}}
 if(t==='stdio'){if(c.stdio_type)s.type=c.stdio_type;s.command=f.cmd.value.trim();var a2=lines(f.args.value);if(a2.length)s.args=a2}
 else{if(c.http_type)s.type=c.http_type;s[c.http_url_key]=f.url.value.trim();var h2=kv(f.hdr.value,':');if(h2)s[c.headers_key]=h2}
 if(env)s.env=env;var root={};root[c.root]={};root[c.root][n]=s;return {txt:JSON.stringify(root,null,2)+'\n'}}
function cli(c){if(!c.cli)return '';var n=f.nm.value.trim();
 if(ty()==='stdio')return 'claude mcp add --transport stdio '+sh(n)+' -- '+[f.cmd.value.trim()].concat(lines(f.args.value)).map(sh).join(' ');
 var h=kv(f.hdr.value,':'),x='claude mcp add --transport http '+sh(n)+' '+sh(f.url.value.trim());if(h)Object.keys(h).forEach(function(k){x+=' --header '+sh(k+': '+h[k])});return x}
function tabs(){$('#tabs').innerHTML=D.clients.map(function(c){return '<button class="chip" type="button" role="tab" id="tab-'+c.id+'" aria-controls="panel" aria-selected="'+(c.id===cl)+'" tabindex="'+(c.id===cl?0:-1)+'" data-c="'+c.id+'">'+c.name+'</button>'}).join('')}
function run(){if(!D)return;var t=ty();$('#boxStdio').hidden=t!=='stdio';$('#boxHttp').hidden=t!=='http';
 var c=D.clients.filter(function(x){return x.id===cl})[0]||D.clients[0],e=check(),er=$('#err');er.hidden=!e.length;er.textContent=e.join(' ');
 $('#where').textContent=K.t('where')+' '+c.files.map(function(x){return x[0]+' ('+K.t('sc_'+x[1])+')'}).join(' · ');
 var g=e.length?{txt:''}:gen(c);out=g.un?'':g.txt;var mbad=false;if(out){out=merge(c,out);mbad=!out}if(mbad){er.hidden=false;er.textContent=K.t('mg_bad')}fname=c.format==='toml'?'config.toml':(c.id==='claude-desktop'?'claude_desktop_config.json':c.id==='gemini-cli'?'settings.json':c.id==='vscode'?'mcp-config.json':'.mcp.json');
 $('#res').textContent=mbad?'':g.un?K.t('no_http',{c:c.name}):(e.length?K.t('fix_first'):out);
 var cx=e.length?'':cli(c);$('#cliBox').hidden=!cx;$('#cliRes').textContent=cx;
 $('#cnote').innerHTML=K.t('verified_on')+' '+c.verified+' · <a href="'+c.src+'" rel="noopener">'+K.t('docs')+'</a>'+' · '+K.t('n_'+c.id).replace(/</g,'&lt;');
 $('#cpy').disabled=$('#dl').disabled=!out;
 var st={c:cl,n:f.nm.value,t:t,cm:f.cmd.value,a:f.args.value,u:f.url.value};K.state.set(st)}
function preset(p){if(p==='clear'){Object.keys(f).forEach(function(k){f[k].value=''});}
 else if(p==='fs'){f.nm.value='filesystem';$('input[value=stdio]').checked=true;f.cmd.value='npx';f.args.value='-y\n@modelcontextprotocol/server-filesystem\n'+K.t('ph_path');f.env.value='';f.url.value='';f.hdr.value=''}
 else{f.nm.value='my-remote';$('input[value=http]').checked=true;f.url.value='https://example.com/mcp';f.hdr.value='Authorization: Bearer ${API_TOKEN}';f.env.value='';f.cmd.value='';f.args.value=''}run()}
K.data('mcp-clients').then(function(d){D=d;var s=K.state.get();if(s.c&&d.clients.some(function(c){return c.id===s.c}))cl=s.c;
 if(s.n!=null||s.cm||s.u){f.nm.value=s.n||'';f.cmd.value=s.cm||'';f.args.value=s.a||'';f.url.value=s.u||'';if(s.t==='http')$('input[value=http]').checked=true}else preset('fs');
 $('#upd').textContent=K.t('verified_on')+': '+d.updated;$('#srcs').textContent=K.t('data_note');tabs();run()}).catch(function(){$('#err').hidden=false;$('#err').textContent=K.t('load_err')});
var rd=K.debounce(run,80);Object.keys(f).forEach(function(k){f[k].addEventListener('input',rd)});$$('input[name=ty]').forEach(function(r){r.addEventListener('change',run)});
document.addEventListener('click',function(e){var b=e.target.closest('[data-c]');if(b){cl=b.getAttribute('data-c');tabs();run();$('#tab-'+cl).focus();return}b=e.target.closest('[data-p]');if(b)preset(b.getAttribute('data-p'))});
$('#tabs').addEventListener('keydown',function(e){if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;var ids=D.clients.map(function(c){return c.id}),i=ids.indexOf(cl);cl=ids[(i+(e.key==='ArrowRight'?1:ids.length-1))%ids.length];tabs();run();$('#tab-'+cl).focus();e.preventDefault()});
$('#old').addEventListener('input',rd);
$('#cpy').addEventListener('click',function(){if(out)K.copy(out,this)});
$('#dl').addEventListener('click',function(){if(out)K.download(fname,out,fname.slice(-4)==='toml'?'application/toml':'application/json')});
})();
