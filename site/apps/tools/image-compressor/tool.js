(function(){var K=AppKit,$=K.$;function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;")}
var MAX=20,file=$('#file'),drop=$('#drop'),pre=$('#pre'),fmt=$('#fmt'),q=$('#q'),qv=$('#qv'),mw=$('#mw'),mh=$('#mh'),go=$('#go'),all=$('#all'),sum=$('#sum'),bar=$('#bar'),list=$('#list'),
 cmp=$('#cmp'),ba=$('#ba'),bb=$('#bb'),cs=$('#cs'),cap=$('#cap'),items=[],W=null,seq=0,cb={};
var YT=null;try{YT=JSON.parse(document.getElementById('data-platform-limits').textContent).limits[0]}catch(e){}
if(YT)K.fresh($('#limFresh'),{label:K.t('lim_label',{n:YT.max_bytes/1e6}),date:YT.verified,src:[[YT.src]]});
var PRE={yt:{fmt:'jpeg',q:85,w:1280,h:720,cover:1,max:YT?YT.target_bytes:0},web:{fmt:'webp',q:75,w:1920,h:1920},social:{fmt:'jpeg',q:82,w:1080,h:1350}};
var st=K.state.get();if(st.f)fmt.value=st.f;if(st.q)q.value=st.q;if(st.p&&PRE[st.p])pre.value=st.p;qv.textContent=q.value;
function mbs(n){return n>=1e6?K.num(n/1e6,2)+' MB':K.num(n/1e3,0)+' KB'}
function worker(){if(!W){var v=(document.querySelector('script[data-imv]')||{}).getAttribute;v=v?document.querySelector('script[data-imv]').getAttribute('data-imv'):'1';
 W=new Worker('/apps/assets/img-worker.js?v='+v+'&vb='+encodeURIComponent(K.vb),{type:'module'});W.onmessage=function(e){var d=e.data||{},c=cb[d.id];if(c){delete cb[d.id];c(d)}};W.onerror=function(){Object.keys(cb).forEach(function(k){cb[k]({type:'error',msg:'worker'})});cb={};W=null}}return W}
function job(o){return new Promise(function(res,rej){var id=++seq;cb[id]=function(d){d.type==='done'?res(d):rej(new Error(d.msg))};worker().postMessage(Object.assign({id:id},o))})}
function opts(){var p=PRE[pre.value];if(p)return {fmt:p.fmt,q:p.q,w:p.w,h:p.h,cover:!!p.cover,maxBytes:p.max||0};return {fmt:fmt.value,q:+q.value,w:+mw.value||0,h:+mh.value||0,cover:false,maxBytes:0}}
function sync(){var p=PRE[pre.value];[fmt,q,mw,mh].forEach(function(e){e.disabled=!!p});if(p){fmt.value=p.fmt;q.value=p.q;mw.value=p.w;mh.value=p.h}qv.textContent=q.value;K.state.set({f:fmt.value,q:q.value,p:pre.value})}
sync();[pre,fmt].forEach(function(e){e.addEventListener('change',sync)});q.addEventListener('input',sync);
function add(fs){[].slice.call(fs).filter(function(f){return /^image\//.test(f.type)}).forEach(function(f){if(items.length<MAX)items.push({f:f})});if(fs.length&&items.length>=MAX)K.toast&&K.toast(K.t('max20'));paint();go.disabled=!items.length}
file.addEventListener('change',function(){add(file.files);file.value=''});
drop.addEventListener('dragover',function(e){e.preventDefault();drop.classList.add('on')});drop.addEventListener('dragleave',function(){drop.classList.remove('on')});
drop.addEventListener('drop',function(e){e.preventDefault();drop.classList.remove('on');add(e.dataTransfer.files)});
document.addEventListener('paste',function(e){var fs=[].filter.call((e.clipboardData||{}).items||[],function(i){return /^image\//.test(i.type)}).map(function(i){return i.getAsFile()});if(fs.length)add(fs)});
function ext(f){return {webp:'webp',jpeg:'jpg',png:'png'}[f]}
function name(it){return it.f.name.replace(/\.[^.]+$/,'')+'.'+ext(it.fmt)}
function paint(){var tin=0,tout=0;list.innerHTML=items.map(function(it,i){tin+=it.f.size;if(it.out)tout+=it.out.size;
  var r=it.out?'<span class="b'+(it.out.size<it.f.size?' ok':'')+'">'+(it.out.size<it.f.size?'−'+K.num((1-it.out.size/it.f.size)*100,0)+'%':'+'+K.num((it.out.size/it.f.size-1)*100,0)+'%')+'</span> '+mbs(it.f.size)+' → '+mbs(it.out.size)+' · '+it.w+'×'+it.h
   :it.err?'<span class="b">'+esc(K.t('err'))+'</span>':it.busy?esc(K.t('busy')):mbs(it.f.size);
  return '<li><button type="button" class="lnk" data-v="'+i+'"'+(it.out?'':' disabled')+'>'+esc(it.f.name)+'</button><span class="small">'+r+'</span>'+(it.out?'<button type="button" class="btn sm" data-d="'+i+'">'+esc(K.t('download'))+'</button>':'')+'<button type="button" class="btn sm" data-x="'+i+'" aria-label="'+esc(K.t('remove'))+'">×</button></li>'}).join('');
 var done=items.filter(function(i){return i.out}).length;all.disabled=!done;
 sum.textContent=items.length?(done?K.t('saved',{n:done,a:mbs(tin),b:mbs(tout),p:K.num(Math.max(0,(1-tout/Math.max(1,items.filter(function(i){return i.out}).reduce(function(a,i){return a+i.f.size},0)))*100),0)}):K.t('count',{n:items.length,max:MAX})):''}
list.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
 if(b.hasAttribute('data-x')){items.splice(+b.getAttribute('data-x'),1);paint();go.disabled=!items.length;if(!items.length)cmp.hidden=true}
 else if(b.hasAttribute('data-d')){var it=items[+b.getAttribute('data-d')];save(it)}
 else if(b.hasAttribute('data-v'))show(items[+b.getAttribute('data-v')])});
function save(it){var a=document.createElement('a');a.href=URL.createObjectURL(it.out);a.download=name(it);document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},800)}
all.addEventListener('click',function(){items.filter(function(i){return i.out}).forEach(function(it,k){setTimeout(function(){save(it)},k*350)})});
function show(it){if(!it||!it.out)return;[ba,bb].forEach(function(im){if(im.src)URL.revokeObjectURL(im.src)});ba.src=URL.createObjectURL(it.f);bb.src=URL.createObjectURL(it.out);ba.width=bb.width=it.w;ba.height=bb.height=it.h;
 cmp.hidden=false;cap.textContent=it.f.name+' · '+mbs(it.f.size)+' → '+mbs(it.out.size);clip()}
function clip(){bb.style.clipPath='inset(0 0 0 '+cs.value+'%)';if(document.dir==='rtl')bb.style.clipPath='inset(0 '+cs.value+'% 0 0)'}cs.addEventListener('input',clip);
K.sample('file',function(){return K.canvasFile(1600,1000,function(x,w,h){var g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,'#0ea5e9');g.addColorStop(.5,'#7c3aed');g.addColorStop(1,'#f59e0b');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(var i=0;i<9000;i++){x.fillStyle='hsla('+(i*37%360)+',70%,'+(35+i%40)+'%,.5)';x.beginPath();x.arc((i*7919)%w,(i*104729)%h,2+i%9,0,7);x.fill()}x.fillStyle='#fff';x.font='700 96px system-ui,sans-serif';x.fillText('Sample image 1600 × 1000',80,520)},'sample.png')});
go.addEventListener('click',function(){if(!items.length)return;var o=opts(),i=0,first=null;go.disabled=true;bar.hidden=false;bar.max=items.length;bar.value=0;
 items.forEach(function(it){it.out=null;it.err=0});
 (function next(){if(i>=items.length){bar.hidden=true;go.disabled=false;paint();show(first);if(K.snap)K.snap(sum.textContent);return}var it=items[i++];it.busy=1;paint();
  job(Object.assign({blob:it.f},o)).then(function(d){it.out=d.blob;it.w=d.w;it.h=d.h;it.fmt=o.fmt;if(!first)first=it},function(){it.err=1}).then(function(){it.busy=0;bar.value=i;next()})})()});
})();
