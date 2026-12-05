(function(){var K=AppKit,$=K.$,D,rules={};
var ln=$('#lname'),ls=$('#lsum'),ll=$('#llinks'),sm=$('#smap');
function llms(){var o=[],n=ln.value.trim();if(!n)return K.t('llms_empty');
 o.push('# '+n);if(ls.value.trim())o.push('> '+ls.value.trim().replace(/\n+/g,' '));
 var cur=null,secs=[],sec=null;
 ll.value.split('\n').forEach(function(l){l=l.trim();if(!l)return;
  if(l.slice(0,2)==='##'){sec={h:l.replace(/^#+\s*/,''),items:[]};secs.push(sec);return}
  var p=l.split('|').map(function(x){return x.trim()});if(p.length<2||!p[1])return;
  if(!sec){sec={h:K.t('default_sec'),items:[]};secs.push(sec)}
  sec.items.push('- ['+p[0]+']('+p[1]+')'+(p[2]?': '+p[2]:''))});
 secs.forEach(function(s){if(s.items.length)o.push('## '+s.h+'\n\n'+s.items.join('\n'))});
 return o.join('\n\n')+'\n'}
function robots(){var o=[];D.crawlers.forEach(function(c){var r=rules[c.ua];if(r==='allow')o.push('User-agent: '+c.ua+'\nAllow: /');else if(r==='block')o.push('User-agent: '+c.ua+'\nDisallow: /')});
 var s=sm.value.trim();if(s)o.push('Sitemap: '+s);
 return o.length?'# '+K.t('rob_head')+'\n'+o.join('\n\n')+'\n':K.t('rob_empty')}
function run(){$('#lout').textContent=llms();if(D)$('#rout').textContent=robots();
 var s={n:ln.value,s:ls.value,l:ll.value,m:sm.value};if(D)s.r=D.crawlers.map(function(c){return rules[c.ua]?rules[c.ua].charAt(0):'-'}).join('');K.state.set(s)}
function table(){$('#bots').innerHTML=D.crawlers.map(function(c,i){return '<tr><td><b>'+c.ua+'</b></td><td>'+c.org+'</td><td>'+K.t('pu_'+c.purpose)+(c.note?'<div class="small">'+(K.T['n_'+c.ua]||c.note)+' · <a href="'+c.src+'" rel="noopener">'+K.t('source')+'</a></div>':' <div class="small"><a href="'+c.src+'" rel="noopener">'+K.t('source')+'</a></div>')+'</td><td><select aria-label="'+c.ua+'" data-b="'+c.ua+'"><option value="">'+K.t('r_skip')+'</option><option value="allow">'+K.t('r_allow')+'</option><option value="block">'+K.t('r_block')+'</option></select></td></tr>'}).join('');
 K.$$('[data-b]').forEach(function(s){s.value=rules[s.getAttribute('data-b')]||''})}
function preset(k){D.crawlers.forEach(function(c){rules[c.ua]=k==='none'?'':k==='all'?'block':((c.purpose==='training'||c.purpose==='dataset')?'block':'')});table();run()}
K.data('crawlers').then(function(d){D=d;var s=K.state.get();if(s.r){d.crawlers.forEach(function(c,i){var ch=s.r.charAt(i);rules[c.ua]=ch==='a'?'allow':ch==='b'?'block':''})}table();K.fresh($('#upd'),{date:d.updated,src:d.crawlers.map(function(c){return [c.src,c.org]})});run()});
var st=K.state.get();ln.value=st.n||'';ls.value=st.s||'';ll.value=st.l||'';sm.value=st.m||'';
if(!ln.value&&!ls.value&&!ll.value)ex(1);
function ex(k){ln.value=k?K.t('ex_name'):'';ls.value=k?K.t('ex_sum'):'';ll.value=k?K.t('ex_links'):'';run()}
[ln,ls,ll,sm].forEach(function(e){e.addEventListener('input',run)});
document.addEventListener('change',function(e){var b=e.target.closest('[data-b]');if(b){rules[b.getAttribute('data-b')]=b.value;run()}});
document.addEventListener('click',function(e){var b=e.target.closest('[data-ex]');if(b)ex(+b.getAttribute('data-ex'));b=e.target.closest('[data-rp]');if(b&&D)preset(b.getAttribute('data-rp'))});
$('#lcpy').addEventListener('click',function(){K.copy(llms(),this)});$('#ldl').addEventListener('click',function(){K.download('llms.txt',llms())});
$('#rcpy').addEventListener('click',function(){K.copy(robots(),this)});$('#rdl').addEventListener('click',function(){K.download('robots.txt',robots())});
})();
