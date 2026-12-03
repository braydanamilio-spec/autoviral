(function(){var K=AppKit,$=K.$;
var MODEL='Xenova/modnet',MB=7,file=$('#file'),go=$('#go'),bg=$('#bg'),bgc=$('#bgc'),img=$('#inp'),cv=$('#outc'),dl=$('#dl'),bar=$('#bar'),msg=$('#msg'),note=$('#note'),src=$('#src'),blob=null,cut=null;
if(K.ml)K.ml.note(note,MODEL,MB);else{msg.textContent=K.t('ml_err')}
function take(f){if(!f||!/^image\//.test(f.type))return;blob=f;cut=null;dl.disabled=true;cv.hidden=true;if(img.src)URL.revokeObjectURL(img.src);img.src=URL.createObjectURL(f);img.hidden=false;src.textContent=f.name||'';go.disabled=!K.ml}
file.addEventListener('change',function(){take(file.files[0])});
document.addEventListener('paste',function(e){var it=[].filter.call((e.clipboardData||{}).items||[],function(i){return /^image\//.test(i.type)})[0];if(it)take(it.getAsFile())});
function paint(){if(!cut)return;var im=new Image();im.onload=function(){cv.width=im.naturalWidth;cv.height=im.naturalHeight;var x=cv.getContext('2d');x.clearRect(0,0,cv.width,cv.height);
 var c=bg.value==='custom'?bgc.value:bg.value;if(c){x.fillStyle=c;x.fillRect(0,0,cv.width,cv.height)}x.drawImage(im,0,0);cv.hidden=false;dl.disabled=false;URL.revokeObjectURL(im.src)};im.src=URL.createObjectURL(cut)}
bg.addEventListener('change',function(){bgc.hidden=bg.value!=='custom';paint()});bgc.addEventListener('input',paint);
go.addEventListener('click',function(){if(!blob)return;go.disabled=true;
 K.ml.run({task:'background-removal',model:MODEL,opts:{dtype:'q8'},input:blob,bar:bar,msg:msg,mb:MB}).then(function(o){cut=o&&o.blob;paint();K.ml.note(note,MODEL,MB)},function(){}).then(function(){go.disabled=!blob})});
dl.addEventListener('click',function(){cv.toBlob(function(b){if(!b)return;var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='no-background.png';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)},'image/png')});
})();
