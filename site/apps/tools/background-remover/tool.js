(function(){var K=AppKit,$=K.$;
var MODEL='Xenova/modnet',MB=7,file=$('#file'),go=$('#go'),bg=$('#bg'),bgc=$('#bgc'),img=$('#inp'),cv=$('#outc'),dl=$('#dl'),bar=$('#bar'),msg=$('#msg'),note=$('#note'),src=$('#src'),list=$('#list'),dlall=$('#dlall'),clr=$('#clr'),MAX=20,items=[],sel=null,gen=0,busy=false,seq=0;
if(K.ml)K.ml.note(note,MODEL,MB);else{msg.textContent=K.t('ml_err')}
/* batch: up to MAX images; picking or dropping replaces the list, pasting adds to it. Rows are built with textContent only. */
function isImg(f){return !!f&&/^image\//.test(f.type)}
function uniq(n){var m=/^(.*?)(\.[^.]*)?$/.exec(n),k=1,r=n;function used(x){return items.some(function(i){return i.name===x})}while(used(r))r=m[1]+'-'+(++k)+(m[2]||'');return r}
function status(it,s,more){it.status=s;it.st.textContent=K.t({wait:'batch_wait',run:'ml_busy',ok:'ml_ready',err:'batch_err'}[s])+(more?' · '+more:'');it.st.className=s==='ok'?'small b ok':'small'}
function row(it){var li=document.createElement('li'),n=document.createElement('button'),s=document.createElement('span');n.type='button';n.className='lnk';n.textContent=it.name;n.addEventListener('click',function(){show(it)});s.className='small';li.appendChild(n);li.appendChild(s);it.li=li;it.nb=n;it.st=s;
 var d=document.createElement('button');d.type='button';d.className='btn sm';d.textContent=K.t('download');d.setAttribute('aria-label',K.t('download')+' '+it.name);d.disabled=true;d.addEventListener('click',function(){save(it)});li.appendChild(d);it.db=d;
 list.appendChild(li);status(it,'wait')}
function show(it){sel=it;if(img.src)URL.revokeObjectURL(img.src);if(it){img.src=URL.createObjectURL(it.f);img.hidden=false}else{img.removeAttribute('src');img.hidden=true}
 items.forEach(function(i){i.nb.setAttribute('aria-current',i===it?'true':'false');i.nb.style.fontWeight=i===it?'700':''});src.textContent=it?(items.length>1?it.name+' ('+(items.indexOf(it)+1)+' / '+items.length+')':it.name):'';
 paint()}
function sync(){var many=items.length>1,done=items.filter(function(i){return i.cut}).length;list.hidden=!many;dlall.hidden=!many;clr.hidden=!many;dlall.textContent=K.t('batch_all')+(done?' ('+done+')':'');dlall.disabled=!done||busy;go.disabled=busy||!items.length||!K.ml}
function reset(){gen++;items=[];sel=null;list.textContent='';dl.disabled=true;cv.hidden=true}
function add(files,append){var fs=[].filter.call(files||[],isImg);if(!fs.length)return;if(!append)reset();var first=null,over=false;
 fs.forEach(function(f){if(items.length>=MAX){over=true;return}var it={f:f,name:uniq(f.name||'image.png')};items.push(it);row(it);first=first||it});
 show(first||sel);sync();if(over)src.textContent=K.t('batch_max',{n:MAX})}
file.addEventListener('change',function(){add(file.files)});
document.addEventListener('paste',function(e){var fs=[].filter.call((e.clipboardData||{}).items||[],function(i){return /^image\//.test(i.type)}).map(function(i){return i.getAsFile()});if(fs.length){e.preventDefault();add(fs,true)}});
clr.addEventListener('click',function(){reset();file.value='';var z=file.parentNode.querySelector('.dzn');if(z)z.textContent='';show(null);sync();file.focus()});
/* can the browser decode this file as a picture at all? A damaged file must not be blamed on the model */
function readable(f){return new Promise(function(res){var i=new Image(),u=URL.createObjectURL(f);i.onload=function(){URL.revokeObjectURL(u);res(true)};i.onerror=function(){URL.revokeObjectURL(u);res(false)};i.src=u})}
function colour(){return bg.value==='custom'?bgc.value:bg.value}
/* cut-out + chosen background colour, drawn into canvas c */
function compose(cut,c,done){var im=new Image(),u=URL.createObjectURL(cut);im.onload=function(){URL.revokeObjectURL(u);done(function(){c.width=im.naturalWidth;c.height=im.naturalHeight;var x=c.getContext('2d');x.clearRect(0,0,c.width,c.height);
 var col=colour();if(col){x.fillStyle=col;x.fillRect(0,0,c.width,c.height)}x.drawImage(im,0,0)})};im.onerror=function(){URL.revokeObjectURL(u);done(null)};im.src=u}
function paint(){var n=++seq,it=sel;dl.disabled=true;if(!it||!it.cut){cv.hidden=true;return}
 compose(it.cut,cv,function(draw){if(n!==seq||!draw)return;draw();cv.hidden=false;dl.disabled=false})}
function saveCanvas(c,name,then){c.toBlob(function(b){if(b){var a=document.createElement('a'),u=URL.createObjectURL(b);a.href=u;a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(u);a.remove()},500)}if(then)then()},'image/png')}
function outName(it){return items.length>1?it.name.replace(/\.[^.]*$/,'')+'-no-background.png':'no-background.png'}
function save(it,then){var c=document.createElement('canvas'),name=outName(it);compose(it.cut,c,function(draw){if(!draw){if(then)then();return}draw();saveCanvas(c,name,then)})}
bg.addEventListener('change',function(){bgc.hidden=bg.value!=='custom';paint()});bgc.addEventListener('input',paint);
go.addEventListener('click',function(){if(!items.length||busy)return;var g=gen,unread=null;
 if(items.every(function(i){return i.cut}))items.forEach(function(i){i.cut=null;i.db.disabled=true;status(i,'wait')});
 else items.forEach(function(i){if(!i.cut)status(i,'wait')});
 busy=true;sync();paint();
 function end(){busy=false;sync();if(unread&&g===gen)msg.textContent=K.t('bad_img',{name:unread.name})}
 function next(){if(g!==gen)return end();var it=items.filter(function(i){return i.status==='wait'})[0];if(!it)return end();status(it,'run');
  readable(it.f).then(function(ok){if(g!==gen)return end();if(!ok){unread=unread||it;status(it,'err');sync();return next()}
  K.ml.run({task:'background-removal',model:MODEL,opts:{dtype:'q8'},input:it.f,bar:bar,msg:msg,mb:MB}).then(function(o){if(g!==gen)return;it.cut=o&&o.blob;status(it,it.cut?'ok':'err');it.db.disabled=!it.cut;
    if(sel===it)paint();else if(it.cut&&(!sel||sel.status==='err'))show(it);K.ml.note(note,MODEL,MB)},function(){if(g===gen)status(it,'err')}).then(function(){sync();next()})})}
 next()});
dl.addEventListener('click',function(){if(sel)saveCanvas(cv,outName(sel))});
/* one after another, with a pause so the browser keeps every download */
dlall.addEventListener('click',function(){var q=items.filter(function(i){return i.cut});dlall.disabled=true;(function next(){var it=q.shift();if(!it){sync();return}save(it,function(){setTimeout(next,400)})})()});
})();
