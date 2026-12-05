(function(){var K=AppKit,$=K.$;function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
/* pdf-lib (@cantoo fork, MIT) writes, pdf.js (Apache-2.0) renders thumbnails/images, signature_pad (MIT) draws. All self-hosted, loaded on first use. */
var V=K.vb,file=$('#file'),drop=$('#drop'),grid=$('#grid'),warn=$('#warn'),msg=$('#msg'),sigd=$('#sigd'),pad=$('#pad'),imf=$('#imf'),
 docs=[],pages=[],pdfjs=null,libs=null,SP=null,dragI=-1;
function script(src){return new Promise(function(res,rej){var s=document.createElement('script');s.src=src;s.onload=res;s.onerror=rej;document.head.appendChild(s)})}
function lib(){return libs||(libs=Promise.all([script(V+'pdf-lib.min.js'),import(V+'pdfjs/pdf.min.mjs').then(function(m){/* the worker must be same-origin (CSP worker-src 'self'), even when the other libraries come from the media host */m.GlobalWorkerOptions.workerSrc='/apps/assets/vendor/pdfjs/pdf.worker.min.mjs?v=6.5.438';pdfjs=m})]))}
function busy(t){msg.textContent=t||'';['save','split','each','img','selall','rotsel','delsel','sign'].forEach(function(id){$('#'+id).disabled=!!t||!pages.length})}
function sel(){return pages.filter(function(p){return p.sel})}
function upd(){busy('');var s=sel().length;$('#split').disabled=!s;$('#rotsel').disabled=!s;$('#delsel').disabled=!s;$('#sign').disabled=s!==1;
 $('#selall').textContent=s===pages.length&&s?K.t('sel_none'):K.t('sel_all');if(!pages.length)msg.textContent=docs.length?K.t('empty'):''}
function add(fs){fs=[].slice.call(fs).filter(function(f){return /pdf$/i.test(f.type)||/\.pdf$/i.test(f.name)});if(!fs.length)return;
 var big=fs.some(function(f){return f.size>100*1048576});warn.hidden=!big;if(big)warn.textContent=K.t('big');
 var broken=null;busy(K.t('loading'));lib().then(function(){return fs.reduce(function(p,f){return p.then(function(){return f.arrayBuffer().then(function(buf){var d={name:f.name,bytes:new Uint8Array(buf)};
   return pdfjs.getDocument({data:d.bytes.slice(),isEvalSupported:false,enableXfa:false}).promise.then(function(js){d.js=js;docs.push(d);
    for(var i=0;i<js.numPages;i++)pages.push({d:d,i:i,rot:0,sel:false,id:docs.length+'-'+i});})})}).then(null,function(){broken=broken||f.name;K.toast&&K.toast(K.t('bad_pdf',{name:f.name}))})},Promise.resolve())
  /* the message stays on the page: the toast alone disappears after a few seconds */
  .then(function(){draw();upd();thumbs();if(broken)msg.textContent=K.t('bad_pdf',{name:broken})})},function(){libs=null;busy('');msg.textContent=K.t('lib_err')})}
file.addEventListener('change',function(){add(file.files);file.value=''});
K.sample('file',function(){/* a small 3-page PDF written by hand: Helvetica, no library needed */
 var objs=['<< /Type /Catalog /Pages 2 0 R >>','<< /Type /Pages /Kids [4 0 R 6 0 R 8 0 R] /Count 3 >>','<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>'];
 [1,2,3].forEach(function(n){var s='BT /F1 36 Tf 72 740 Td (Sample document) Tj 0 -60 Td /F1 20 Tf (Page '+n+' of 3) Tj ET';
  objs.push('<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 3 0 R >> >> /Contents '+(objs.length+2)+' 0 R >>','<< /Length '+s.length+' >>\nstream\n'+s+'\nendstream')});
 var out='%PDF-1.4\n',off=[];objs.forEach(function(o,i){off.push(out.length);out+=(i+1)+' 0 obj\n'+o+'\nendobj\n'});var x=out.length;
 out+='xref\n0 '+(objs.length+1)+'\n0000000000 65535 f \n'+off.map(function(n){return ('000000000'+n).slice(-10)+' 00000 n \n'}).join('')+'trailer\n<< /Size '+(objs.length+1)+' /Root 1 0 R >>\nstartxref\n'+x+'\n%%EOF\n';
 return new File([out],'sample.pdf',{type:'application/pdf'})});
drop.addEventListener('dragover',function(e){if(dragI<0){e.preventDefault();drop.classList.add('on')}});drop.addEventListener('dragleave',function(){drop.classList.remove('on')});
drop.addEventListener('drop',function(e){e.preventDefault();drop.classList.remove('on');add(e.dataTransfer.files)});
function draw(){grid.innerHTML=pages.map(function(p,k){return '<li class="pg'+(p.sel?' on':'')+'" draggable="true" data-k="'+k+'"><div class="pgt"><canvas data-id="'+p.id+'" width="120" height="160" style="transform:rotate('+p.rot+'deg)" aria-hidden="true"></canvas>'+(p.sig?'<span class="pgs" aria-hidden="true">✍</span>':'')+'</div>'+
 '<label class="small"><input type="checkbox" data-s="'+k+'"'+(p.sel?' checked':'')+'> '+esc(K.t('page_n',{n:k+1}))+'</label><span class="small pgf" title="'+esc(p.d.name)+'">'+esc(p.d.name)+' · '+(p.i+1)+'</span>'+
 '<div class="pgb"><button type="button" class="btn sm" data-m="-1" data-k="'+k+'" aria-label="'+esc(K.t('move_l',{n:k+1}))+'"'+(k?'':' disabled')+'>‹</button><button type="button" class="btn sm" data-r="'+k+'" aria-label="'+esc(K.t('rot_n',{n:k+1}))+'">⟳</button><button type="button" class="btn sm" data-x="'+k+'" aria-label="'+esc(K.t('del_n',{n:k+1}))+'">×</button><button type="button" class="btn sm" data-m="1" data-k="'+k+'" aria-label="'+esc(K.t('move_r',{n:k+1}))+'"'+(k<pages.length-1?'':' disabled')+'>›</button></div></li>'}).join('');
 thumbs()}
var cache={};function thumbs(){pages.forEach(function(p){var c=grid.querySelector('canvas[data-id="'+p.id+'"]');if(!c)return;if(cache[p.id]){paintThumb(c,cache[p.id]);return}
 cache[p.id]=p.d.js.getPage(p.i+1).then(function(pg){var vp=pg.getViewport({scale:1}),k=Math.min(240/vp.width,320/vp.height),v2=pg.getViewport({scale:k}),cv=document.createElement('canvas');cv.width=Math.ceil(v2.width);cv.height=Math.ceil(v2.height);
   return pg.render({canvasContext:cv.getContext('2d'),viewport:v2}).promise.then(function(){return cv})});paintThumb(c,cache[p.id])})}
function paintThumb(c,pr){pr.then(function(cv){c.width=cv.width;c.height=cv.height;c.getContext('2d').drawImage(cv,0,0)},function(){})}
function move(k,d){var j=k+d;if(j<0||j>=pages.length)return;var t=pages[k];pages.splice(k,1);pages.splice(j,0,t);draw();upd();var b=grid.querySelector('[data-m="'+d+'"][data-k="'+j+'"]')||grid.querySelector('[data-k="'+j+'"] button');if(b)b.focus()}
grid.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;
 if(b.hasAttribute('data-m'))move(+b.getAttribute('data-k'),+b.getAttribute('data-m'));
 else if(b.hasAttribute('data-r')){var p=pages[+b.getAttribute('data-r')];p.rot=(p.rot+90)%360;draw()}
 else if(b.hasAttribute('data-x')){pages.splice(+b.getAttribute('data-x'),1);draw();upd()}});
grid.addEventListener('change',function(e){var k=e.target.getAttribute('data-s');if(k!=null){pages[+k].sel=e.target.checked;e.target.closest('li').classList.toggle('on',e.target.checked);upd()}});
grid.addEventListener('dragstart',function(e){var li=e.target.closest('li[data-k]');if(!li)return;dragI=+li.getAttribute('data-k');e.dataTransfer.effectAllowed='move';try{e.dataTransfer.setData('text/plain',String(dragI))}catch(x){}});
grid.addEventListener('dragover',function(e){if(dragI>=0)e.preventDefault()});
grid.addEventListener('drop',function(e){var li=e.target.closest('li[data-k]');if(dragI<0||!li)return;e.preventDefault();var j=+li.getAttribute('data-k');if(j!==dragI){var t=pages.splice(dragI,1)[0];pages.splice(j,0,t);draw();upd()}dragI=-1});
grid.addEventListener('dragend',function(){dragI=-1});
$('#selall').addEventListener('click',function(){var all=sel().length!==pages.length;pages.forEach(function(p){p.sel=all});draw();upd()});
$('#rotsel').addEventListener('click',function(){sel().forEach(function(p){p.rot=(p.rot+90)%360});draw()});
$('#delsel').addEventListener('click',function(){pages=pages.filter(function(p){return !p.sel});draw();upd()});
/* build a new PDF from a list of page records (keeps order, rotation, signatures) */
function build(list){var L=window.PDFLib,out,src={};return L.PDFDocument.create().then(function(o){out=o;
 return list.reduce(function(pr,p){return pr.then(function(){var key=docs.indexOf(p.d);return (src[key]||(src[key]=L.PDFDocument.load(p.d.bytes,{ignoreEncryption:true}))).then(function(s){return out.copyPages(s,[p.i])}).then(function(cp){var pg=out.addPage(cp[0]);
   var r=((pg.getRotation().angle||0)+p.rot)%360;pg.setRotation(L.degrees(r));if(p.sig)return stamp(out,pg,p.sig,r)})})},Promise.resolve())}).then(function(){out.setProducer('AI Step Guide PDF Toolkit (pdf-lib)');return out.save()})}
/* signature: placed in the page's visual corner whatever its rotation */
function stamp(doc,pg,sig,r){return doc.embedPng(sig.png).then(function(img){var mb=pg.getMediaBox(),W=mb.width,H=mb.height,vw=r%180?H:W,vh=r%180?W:H,w=vw*sig.size/100,h=w*img.height/img.width,m=vw*0.06,X,Y;
 X=sig.pos==='bl'?m:sig.pos==='bc'?(vw-w)/2:vw-w-m;Y=sig.pos==='tr'?vh-h-m:m;var x,y;
 if(r===90){x=W-Y;y=X}else if(r===180){x=W-X;y=H-Y}else if(r===270){x=Y;y=H-X}else{x=X;y=Y}
 pg.drawImage(img,{x:mb.x+x,y:mb.y+y,width:w,height:h,rotate:window.PDFLib.degrees(r)})})}
function base(){return (docs[0]&&docs[0].name.replace(/\.pdf$/i,''))||'document'}
function dl(name,blob){var a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},800)}
function run(list,name){busy(K.t('working'));return build(list).then(function(b){dl(name,new Blob([b],{type:'application/pdf'}));busy('');msg.textContent=K.t('done_pdf',{n:list.length,kb:K.num(b.length/1024,0)});if(K.snap)K.snap(msg.textContent);return b},function(e){busy('');msg.textContent=K.t('err')+' '+(e&&e.message||'')})}
$('#save').addEventListener('click',function(){run(pages,base()+(docs.length>1?'-merged':'-edited')+'.pdf')});
$('#split').addEventListener('click',function(){run(sel(),base()+'-pages.pdf')});
$('#each').addEventListener('click',function(){var list=sel().length?sel():pages,k=0;(function next(){if(k>=list.length)return;var p=list[k++];run([p],base()+'-p'+k+'.pdf').then(function(){setTimeout(next,300)})})()});
$('#img').addEventListener('click',function(){var list=sel().length?sel():pages,k=0,f=imf.value;busy(K.t('working'));
 (function next(){if(k>=list.length){busy('');msg.textContent=K.t('done_img',{n:list.length});return}var p=list[k++];
  p.d.js.getPage(p.i+1).then(function(pg){var vp=pg.getViewport({scale:2,rotation:(pg.rotate+p.rot)%360}),c=document.createElement('canvas');c.width=Math.ceil(vp.width);c.height=Math.ceil(vp.height);var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,c.width,c.height);
   return pg.render({canvasContext:x,viewport:vp}).promise.then(function(){return new Promise(function(res){c.toBlob(res,'image/'+f,0.9)})})}).then(function(b){dl(base()+'-p'+k+'.'+(f==='jpeg'?'jpg':'png'),b);setTimeout(next,250)},function(){next()})})()});
/* signature dialog */
function padReady(){if(SP)return Promise.resolve(SP);return script(V+'signature_pad.umd.min.js').then(function(){var r=Math.max(1,window.devicePixelRatio||1),w=pad.offsetWidth||600;pad.width=w*r;pad.height=pad.offsetHeight*r||220*r;pad.getContext('2d').scale(r,r);
 SP=new window.SignaturePad(pad,{penColor:$('#scol').value,minWidth:0.8,maxWidth:2.6});return SP})}
$('#sign').addEventListener('click',function(){if(sel().length!==1)return;if(sigd.showModal)sigd.showModal();else sigd.setAttribute('open','');padReady()});
$('#sclr').addEventListener('click',function(){if(SP)SP.clear()});$('#scol').addEventListener('input',function(){if(SP)SP.penColor=this.value});
sigd.addEventListener('close',function(){if(sigd.returnValue!=='ok'||!SP||SP.isEmpty())return;var p=sel()[0];if(!p)return;
 var u=SP.toDataURL('image/png'),b=atob(u.split(',')[1]),a=new Uint8Array(b.length);for(var i=0;i<b.length;i++)a[i]=b.charCodeAt(i);
 p.sig={png:a,pos:$('#spos').value,size:+$('#ssz').value};draw();msg.textContent=K.t('sig_placed',{n:pages.indexOf(p)+1})});
})();
