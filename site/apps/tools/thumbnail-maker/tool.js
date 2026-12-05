(function(){
/* ---- pure logic (tested by tests/test_thumbnail-maker.cjs) ---- */
var CJK=/[\u2E80-\u30FF\u3400-\u9FFF\uF900-\uFAFF\uFF00-\uFFEF]/,SEA=/[\u0E00-\u0EFF\u1000-\u109F\u1780-\u17FF]/;
var CLOSE=/^[\s.,!?;:%)\]}»”’、。，．！？；：）」』】〉》ー々ぁぃぅぇぉっゃゅょァィゥェォッャュョ…ๆฯ]+$/,OPEN=/[(\[{«“‘（「『【〈《]$/;
var YT=null;try{YT=JSON.parse(document.getElementById('data-platform-limits').textContent).limits[0]}catch(e){}
var T={SIZES:{yt:[1280,720],short:[1080,1920]},LIMIT:YT&&YT.target_bytes,/* the tool's own small-file target (data/platform-limits.json), not YouTube's limit */
 /* line-break units of one paragraph: [{t:text, sp:space before}] */
 tokens:function(s,seg){var out=[];String(s).normalize('NFC').split(/\s+/).filter(Boolean).forEach(function(word){
   var parts;
   if(SEA.test(word)&&seg)parts=Array.from(seg.segment(word),function(x){return x.segment});
   else if(SEA.test(word))parts=word.match(/[\u0E40-\u0E44\u0EC0-\u0EC4]*[\s\S][\u0E30-\u0E3A\u0E45\u0E47-\u0E4E\u0EB0-\u0EBC\u0EC8-\u0ECD\p{M}]*/gu);
   else if(CJK.test(word))parts=word.match(/[\u2E80-\u30FF\u3400-\u9FFF\uF900-\uFAFF\uFF00-\uFFEF]\p{M}*|[^\u2E80-\u30FF\u3400-\u9FFF\uF900-\uFAFF\uFF00-\uFFEF]+/gu);
   else parts=[word];
   var m=[];parts.forEach(function(p){var n=m.length;if(n&&(CLOSE.test(p)||OPEN.test(m[n-1])))m[n-1]+=p;else m.push(p)});
   m.forEach(function(p,i){out.push({t:p,sp:i===0&&out.length>0})})});return out},
 graphemes:function(s){return String(s).match(/[\s\S]\p{M}*/gu)||[]},
 /* greedy wrap; over=true when a single unit is wider than the box (it is split only if brk) */
 wrap:function(text,max,measure,seg,brk){var lines=[],over=false;String(text).split('\n').forEach(function(par){var line='';T.tokens(par,seg).forEach(function(k){
    var next=line?line+(k.sp?' ':'')+k.t:k.t;if(measure(next)<=max){line=next;return}
    if(line){lines.push(line);line=''}
    if(measure(k.t)<=max){line=k.t;return}
    over=true;if(!brk){line=k.t;return}
    T.graphemes(k.t).forEach(function(g){if(line&&measure(line+g)>max){lines.push(line);line=g}else line+=g})});lines.push(line)});return {lines:lines,over:over}},
 /* largest size <= maxSize at which the wrapped text fits the box; measure(str,size) */
 fit:function(text,w,h,maxSize,minSize,lh,measure,seg){var lo=minSize,hi=Math.max(minSize,Math.floor(maxSize)),best=null;
   while(lo<=hi){var mid=(lo+hi)>>1,r=T.wrap(text,w,function(s){return measure(s,mid)},seg,false);
    if(!r.over&&r.lines.length*mid*lh<=h){best={size:mid,lines:r.lines,fits:true};lo=mid+1}else hi=mid-1}
   if(best)return best;
   var f=T.wrap(text,w,function(s){return measure(s,minSize)},seg,true);return {size:minSize,lines:f.lines,fits:f.lines.length*minSize*lh<=h}},
 dir:function(s){var m=String(s).match(/[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF]|[A-Za-z\u00C0-\u024F\u0370-\u052F\u0900-\u0E7F\u1E00-\u1EFF\u3040-\u9FFF\uAC00-\uD7AF]/);return m&&/[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFF]/.test(m[0])?'rtl':'ltr'},
 /* source scale and offset for a background that always covers the canvas */
 cover:function(iw,ih,W,H,zoom,px,py){var s=Math.max(W/iw,H/ih)*Math.max(1,zoom),w=iw*s,h=ih*s;return {x:(W-w)*px,y:(H-h)*py,w:w,h:h}},
 /* encode(q)->Promise<{size}>; step quality down until strictly under the limit */
 under:function(encode,limit){var qs=[.92,.86,.8,.72,.64,.56,.48,.4,.3,.2,.1],i=0;return (function next(){var q=qs[i++];return Promise.resolve(encode(q)).then(function(b){if(b&&b.size<limit)return {blob:b,q:q};return i<qs.length?next():null})})()},
 /* layout presets (fractions of the canvas): x,y = centre */
 preset:function(name,mode){var s=mode==='short',t=function(o){return Object.assign({type:'text',text:'',font:'sans',align:'center',dir:'auto',color:'#ffffff',ow:8,oc:'#000000',shadow:false,box:false,bc:'#facc15',size:20,x:.5,y:.5,w:.9,h:.4},o)},
   r=function(o){return Object.assign({type:'rect',color:'#000000',op:100,rot:0,x:.5,y:.5,w:.5,h:.2},o)};
  if(name==='band')return {c1:'#0f766e',c2:'#082f49',layers:[r({y:s?.78:.8,w:1,h:s?.3:.4,op:80}),t({role:'title',y:s?.75:.75,h:s?.16:.22,size:s?14:16,ow:0}),t({role:'sub',y:s?.88:.92,h:s?.06:.1,size:s?6:8,color:'#facc15',ow:0})]};
  if(name==='centre')return {c1:'#4c1d95',c2:'#be185d',layers:[t({role:'title',y:.45,h:s?.34:.52,size:s?18:24,shadow:true}),t({role:'sub',y:s?.7:.82,w:.8,h:s?.07:.12,size:s?7:9,color:'#111111',ow:0,box:true})]};
  if(name==='panel')return {c1:'#334155',c2:'#0f172a',layers:[r(s?{y:.25,w:1,h:.5,color:'#facc15'}:{x:.27,w:.54,h:1,color:'#facc15'}),t(s?{role:'title',y:.22,h:.3,size:16,color:'#111111',ow:0}:{role:'title',x:.27,y:.43,w:.48,h:.6,size:20,color:'#111111',ow:0,align:'left'}),t(s?{role:'sub',y:.43,h:.07,size:6,color:'#111111',ow:0}:{role:'sub',x:.27,y:.85,w:.48,h:.14,size:8,color:'#111111',ow:0,align:'left'})]};
  if(name==='number')return {c1:'#111827',c2:'#7f1d1d',layers:[r({type:'ellipse',x:s?.5:.22,y:s?.24:.5,w:s?.62:.34,h:s?.35:.6,color:'#facc15'}),t({role:'num',text:'5',x:s?.5:.22,y:s?.24:.5,w:s?.45:.24,h:s?.24:.45,size:40,color:'#111111',ow:0}),t({role:'title',x:s?.5:.69,y:s?.57:.45,w:s?.9:.54,h:s?.24:.55,size:s?15:20}),t({role:'sub',x:s?.5:.69,y:s?.76:.83,w:s?.9:.54,h:s?.07:.12,size:s?6:8,color:'#facc15'})]};
  return {c1:'#1e1b4b',c2:'#0e7490',layers:[t({role:'title',x:s?.5:.38,y:s?.34:.43,w:s?.9:.68,h:s?.34:.62,size:s?17:22,align:s?'center':'left'}),t({role:'sub',x:s?.5:.38,y:s?.6:.85,w:s?.84:.68,h:s?.07:.13,size:s?7:9,color:'#111111',ow:0,box:true,align:s?'center':'left'})]}}
};
if(typeof module!=='undefined'&&module.exports)module.exports.Thumb=T;
if(typeof document==='undefined')return;

/* ---- page ---- */
/* before any early return: the unsupported state still shows where the official limit comes from */
if(YT)AppKit.fresh(document.getElementById('limFresh'),{label:AppKit.t('lim_label',{n:YT.max_bytes/1e6}),date:YT.verified,src:[[YT.src]]});
var K=AppKit,$=K.$,cv=$('#cv'),st=$('#st'),out=$('#out'),sel=$('#sel'),LS='apps:thumbnail-maker',
 FONTS={sans:[900,'system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Arial,sans-serif'],condensed:[700,'"Roboto Condensed","Arial Narrow","Helvetica Neue Condensed",sans-serif-condensed,sans-serif'],serif:[700,'Georgia,"Times New Roman","Noto Serif",serif'],rounded:[800,'ui-rounded,"Arial Rounded MT Bold","Varela Round",system-ui,sans-serif'],mono:[700,'ui-monospace,Menlo,Consolas,monospace']},
 EXAMPLE='example-background.png',seg=null,clean=document.createElement('canvas'),layers=[],cur=-1,bg={img:null},urls=[],mode='yt';
if(!clean.getContext||!clean.getContext('2d')||!clean.toBlob){$('#unsup').hidden=false;K.$$('.tm-c input,.tm-c select,.tm-c button,.tm-c textarea').forEach(function(e){e.disabled=true});return}
try{if(window.Intl&&Intl.Segmenter)seg=new Intl.Segmenter(undefined,{granularity:'word'})}catch(e){}
if(!seg)$('#noseg').hidden=false;
function el(id){return document.getElementById(id)}
function save(){try{localStorage.setItem(LS,JSON.stringify({mode:mode,preset:el('preset').value,guide:el('guide').checked}))}catch(e){}}
try{var s=JSON.parse(localStorage.getItem(LS)||'{}');if(T.SIZES[s.mode])mode=s.mode;if(s.preset&&el('preset').querySelector('[value="'+s.preset.replace(/\W/g,'')+'"]'))el('preset').value=s.preset;if(s.guide===false)el('guide').checked=false}catch(e){}
el('mode').value=mode;

function drawText(x,l,W,H){var bw=l.w*W,bh=l.h*H,f=FONTS[l.font]||FONTS.sans,lh=1.3,font=function(n){return f[0]+' '+n+'px '+f[1]};
 if(!l.text.trim())return;
 var r=T.fit(l.text,bw*.94,bh,l.size/100*Math.min(W,H),10,lh,function(s,n){x.font=font(n);return x.measureText(s).width},seg),n=r.size,
  dir=l.dir==='auto'?T.dir(l.text):l.dir,left=l.x*W-bw/2,ax=l.align==='left'?left+bw*.03:l.align==='right'?left+bw*.97:l.x*W,y=l.y*H-r.lines.length*n*lh/2+n*lh/2;
 x.save();x.font=font(n);x.textAlign=l.align;x.textBaseline='middle';x.direction=dir;x.lineJoin='round';
 r.lines.forEach(function(t,i){var ly=y+i*n*lh;if(!t)return;
  if(l.box){var tw=x.measureText(t).width,bx=l.align==='left'?ax:l.align==='right'?ax-tw:ax-tw/2;x.fillStyle=l.bc;x.fillRect(bx-n*.2,ly-n*lh/2,tw+n*.4,n*lh+1)}
  function shade(on){x.shadowColor=on?'rgba(0,0,0,.75)':'transparent';x.shadowBlur=on?n*.14:0;x.shadowOffsetX=x.shadowOffsetY=on?n*.07:0}
  if(l.ow>0){shade(l.shadow);x.strokeStyle=l.oc;x.lineWidth=n*l.ow/50;x.strokeText(t,ax,ly);shade(false)}else shade(l.shadow);
  x.fillStyle=l.color;x.fillText(t,ax,ly);shade(false)});x.restore()}
function size(l,W,H){var w=l.w*W;return [w,l.type==='image'?w*l.img.height/l.img.width:l.h*H]}
function drawLayer(x,l,W,H){if(l.type==='text')return drawText(x,l,W,H);var d=size(l,W,H),w=d[0],h=d[1];x.save();x.globalAlpha=l.op/100;x.translate(l.x*W,l.y*H);x.rotate(l.rot*Math.PI/180);x.fillStyle=l.color;
 if(l.type==='image')x.drawImage(l.img,-w/2,-h/2,w,h);
 else if(l.type==='rect')x.fillRect(-w/2,-h/2,w,h);
 else{x.beginPath();if(l.type==='ellipse')x.ellipse(0,0,w/2,h/2,0,0,Math.PI*2);else{var hx=w/2-Math.min(w*.45,h*.8);[[-w/2,-h*.22],[hx,-h*.22],[hx,-h/2],[w/2,0],[hx,h/2],[hx,h*.22],[-w/2,h*.22]].forEach(function(p,i){x[i?'lineTo':'moveTo'](p[0],p[1])});x.closePath()}x.fill()}
 x.restore()}
function render(){var D=T.SIZES[mode],W=D[0],H=D[1];if(clean.width!==W||clean.height!==H){clean.width=cv.width=W;clean.height=cv.height=H}
 var x=clean.getContext('2d'),t=el('bgt').value,c1=el('c1').value,c2=el('c2').value;
 if(t==='grad'){var a=el('ang').value*Math.PI/180,dx=Math.cos(a),dy=Math.sin(a),h=(Math.abs(dx)*W+Math.abs(dy)*H)/2,g=x.createLinearGradient(W/2-dx*h,H/2-dy*h,W/2+dx*h,H/2+dy*h);g.addColorStop(0,c1);g.addColorStop(1,c2);x.fillStyle=g}else x.fillStyle=c1;
 x.fillRect(0,0,W,H);
 if(t==='image'&&bg.img){var r=T.cover(bg.img.width,bg.img.height,W,H,el('zoom').value/100,el('px').value/100,el('py').value/100);x.imageSmoothingQuality='high';x.drawImage(bg.img,r.x,r.y,r.w,r.h)}
 if(+el('dark').value){x.fillStyle='rgba(0,0,0,'+el('dark').value/100+')';x.fillRect(0,0,W,H)}
 layers.forEach(function(l){drawLayer(x,l,W,H)});
 var m=cv.getContext('2d');m.drawImage(clean,0,0);var s=layers[cur];
 if(s){var d=size(s,W,H);m.save();m.translate(s.x*W,s.y*H);m.rotate((s.rot||0)*Math.PI/180);m.lineWidth=W/200;m.strokeStyle='#000';m.strokeRect(-d[0]/2,-d[1]/2,d[0],d[1]);m.setLineDash([W/60,W/60]);m.strokeStyle='#22d3ee';m.strokeRect(-d[0]/2,-d[1]/2,d[0],d[1]);m.restore()}
 previews();
 el('empty').hidden=layers.length>0;
 if(t==='image'&&!bg.img)st.textContent=K.t('need_image');else if(st.textContent===K.t('need_image'))st.textContent=''}
/* CSS-pixel sizes at which a thumbnail is commonly shown small; approximations, labelled as such */
var PV={yt:[[360,202],[168,94],[120,68]],short:[[270,480],[124,220],[90,160]]},PN=['pv_large','pv_list','pv_small'];
function previews(){var dpr=Math.min(3,window.devicePixelRatio||1);PV[mode].forEach(function(d,i){var c=el('pv'+i),w=d[0],h=d[1];c.width=Math.round(w*dpr);c.height=Math.round(h*dpr);c.style.width=w+'px';c.style.height='auto';
  var x=c.getContext('2d');x.scale(c.width/w,c.height/h);x.imageSmoothingQuality='high';x.drawImage(clean,0,0,w,h);
  if(el('guide').checked){var bw=Math.max(26,w*.12),bh=Math.max(13,bw*.42),bx=w-bw-4,by=h-bh-4;x.fillStyle='rgba(0,0,0,.8)';x.fillRect(bx,by,bw,bh);x.strokeStyle='#facc15';x.lineWidth=1;x.strokeRect(bx+.5,by+.5,bw-1,bh-1);x.fillStyle='#fff';x.font='600 '+Math.round(bh*.7)+'px system-ui,sans-serif';x.textAlign='center';x.textBaseline='middle';x.direction='ltr';x.fillText('12:34',bx+bw/2,by+bh/2)}
  el('pc'+i).textContent=K.t(PN[i])+' · \u2066'+w+' × '+h+'\u2069'})}
var queued=0;function paint(){if(out.firstChild){clearOut();st.textContent=''}if(queued)return;queued=1;requestAnimationFrame(function(){queued=0;render()})}

/* layers panel */
var NUM={size:1,ow:1,w:100,h:100,op:1,rot:1},KEYS=['text','font','size','align','dir','color','ow','oc','shadow','box','bc','w','h','op','rot'];
function label(l,i){return (i+1)+'. '+K.t('ly_'+l.type)+(l.type==='text'?' · '+l.text.replace(/\s+/g,' ').slice(0,24):'')}
function list(){sel.innerHTML='';layers.forEach(function(l,i){var o=document.createElement('option');o.value=i;o.textContent=label(l,i);sel.appendChild(o)});if(cur>=layers.length)cur=layers.length-1;sel.value=String(cur)}
function panel(){list();var l=layers[cur];el('props').hidden=!l;['up','down','del'].forEach(function(i){el(i).disabled=!l});if(!l)return;
 K.$$('#props [data-for]').forEach(function(d){d.hidden=d.getAttribute('data-for').split(' ').indexOf(l.type)<0});
 KEYS.forEach(function(k){var e=el('p_'+k);if(l[k]===undefined)return;if(e.type==='checkbox')e.checked=l[k];else e.value=NUM[k]?l[k]*NUM[k]:l[k]})}
function pick(i){cur=i;panel();paint()}
KEYS.forEach(function(k){var e=el('p_'+k);function set(){var l=layers[cur];if(!l)return;l[k]=e.type==='checkbox'?e.checked:NUM[k]?e.value/NUM[k]:e.value;if(k==='text')sel.options[cur].textContent=label(l,cur);paint()}e.addEventListener('input',set);e.addEventListener('change',set)});
sel.addEventListener('change',function(){pick(+sel.value)});
function remove(){if(!layers[cur])return;layers.splice(cur,1);pick(Math.min(cur,layers.length-1))}
el('del').addEventListener('click',remove);
function move(d){var j=cur+d;if(!layers[cur]||j<0||j>=layers.length)return;var a=layers[cur];layers[cur]=layers[j];layers[j]=a;pick(j)}
el('up').addEventListener('click',function(){move(1)});el('down').addEventListener('click',function(){move(-1)});
K.$$('[data-add]').forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-add');
 layers.push(k==='text'?Object.assign(T.preset('centre',mode).layers[0],{role:'',text:K.t('new_text'),h:.2}):{type:k,x:.5,y:.5,w:.3,h:k==='arrow'?.14:.2,color:'#facc15',op:100,rot:0});pick(layers.length-1)})});

function applyPreset(texts){var p=T.preset(el('preset').value,mode),old={};layers.forEach(function(l){if(l.type==='text'&&l.role)old[l.role]=l.text});
 var keep=layers.filter(function(l){return !l.pre});
 p.layers.forEach(function(l){l.pre=true});
 p.layers.forEach(function(l){if(l.type!=='text')return;var o=texts&&texts[l.role]!==undefined?texts[l.role]:old[l.role];if(o!==undefined)l.text=o;else if(!l.text)l.text=K.t(l.role==='sub'?'t_sub':'t_title')});
 layers=p.layers.concat(keep);el('c1').value=p.c1;el('c2').value=p.c2;if(el('bgt').value==='solid')el('bgt').value='grad';
 cur=layers.findIndex(function(l){return l.role==='title'});panel();paint()}
el('apply').addEventListener('click',function(){applyPreset();save()});
el('mode').addEventListener('change',function(){mode=el('mode').value;applyPreset();save()});
el('preset').addEventListener('change',function(){applyPreset();save()});
el('guide').addEventListener('change',function(){save();paint()});
['bgt','c1','c2','ang','zoom','px','py','dark'].forEach(function(i){el(i).addEventListener('input',paint);el(i).addEventListener('change',paint)});

/* images: decoded locally, long side capped to keep canvas memory reasonable */
function decode(file){var p=window.createImageBitmap?createImageBitmap(file).catch(viaImg):viaImg();
 function viaImg(){return new Promise(function(res,rej){var u=URL.createObjectURL(file),i=new Image();i.onload=function(){URL.revokeObjectURL(u);i.width&&i.height?res(i):rej(new Error('size'))};i.onerror=function(){URL.revokeObjectURL(u);rej(new Error('decode'))};i.src=u})}
 return p.then(function(im){var s=Math.min(1,4096/Math.max(im.width,im.height)),c=document.createElement('canvas');c.width=Math.max(1,Math.round(im.width*s));c.height=Math.max(1,Math.round(im.height*s));c.getContext('2d').drawImage(im,0,0,c.width,c.height);if(im.close)im.close();return c})}
function take(input,done){input.addEventListener('change',function(){var f=input.files[0];if(!f)return;st.textContent=K.t('loading');decode(f).then(function(im){st.textContent='';done(im,f)},function(){st.textContent=K.t('err_image')});input.value=''})}
take(el('bgfile'),function(im,f){bg.img=im;el('bgt').value='image';el('zoom').value=100;el('px').value=el('py').value=50;
 if(f.name===EXAMPLE){el('preset').value='left';el('dark').value=25;layers=[];applyPreset({title:K.t('ex_title'),sub:K.t('ex_sub')})}else paint()});
take(el('imfile'),function(im){layers.push({type:'image',img:im,x:.75,y:.5,w:mode==='short'?.6:.3,op:100,rot:0});pick(layers.length-1)});
K.sample('bgfile',function(){return K.canvasFile(1600,900,function(x,w,h){var g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#1d4ed8');g.addColorStop(.65,'#f97316');g.addColorStop(1,'#7c2d12');x.fillStyle=g;x.fillRect(0,0,w,h);
 x.fillStyle='#fde68a';x.beginPath();x.arc(w*.76,h*.5,h*.17,0,7);x.fill();
 ['#4c1d95','#312e81','#111827'].forEach(function(c,k){x.fillStyle=c;x.beginPath();x.moveTo(0,h);for(var i=0;i<=8;i++)x.lineTo(i*w/8,h*(.62+k*.11)+((i*37+k*53)%7-3)*h*.022);x.lineTo(w,h);x.fill()})},EXAMPLE)});

/* drag and keyboard on the canvas */
var drag=null;
function point(e){var r=cv.getBoundingClientRect();return [(e.clientX-r.left)/r.width,(e.clientY-r.top)/r.height]}
function hit(p){var W=cv.width,H=cv.height;for(var i=layers.length-1;i>=0;i--){var l=layers[i],d=size(l,W,H),a=-(l.rot||0)*Math.PI/180,dx=(p[0]-l.x)*W,dy=(p[1]-l.y)*H;
  if(Math.abs(dx*Math.cos(a)-dy*Math.sin(a))<=d[0]/2&&Math.abs(dx*Math.sin(a)+dy*Math.cos(a))<=d[1]/2)return i}return -1}
function clamp(v){return Math.max(0,Math.min(1,v))}
cv.addEventListener('pointerdown',function(e){var p=point(e),i=hit(p);pick(i);if(i<0)return;e.preventDefault();cv.focus({preventScroll:true});drag={dx:layers[i].x-p[0],dy:layers[i].y-p[1]};try{cv.setPointerCapture(e.pointerId)}catch(x){}});
cv.addEventListener('pointermove',function(e){if(!drag||!layers[cur])return;var p=point(e);layers[cur].x=clamp(p[0]+drag.dx);layers[cur].y=clamp(p[1]+drag.dy);paint()});
['pointerup','pointercancel'].forEach(function(t){cv.addEventListener(t,function(){drag=null})});
cv.addEventListener('keydown',function(e){if(e.ctrlKey||e.metaKey||e.altKey)return;
 if(e.key==='PageUp'||e.key==='PageDown'){if(layers.length){e.preventDefault();pick((cur+(e.key==='PageUp'?1:-1)+layers.length)%layers.length)}return}
 var l=layers[cur];if(!l)return;var d={ArrowLeft:[-1,0],ArrowRight:[1,0],ArrowUp:[0,-1],ArrowDown:[0,1]}[e.key],n=e.shiftKey?10:1;
 if(d){e.preventDefault();l.x=clamp(l.x+d[0]*n/cv.width);l.y=clamp(l.y+d[1]*n/cv.height);paint()}else if(e.key==='Delete'||e.key==='Backspace'){e.preventDefault();remove()}});

/* export */
function clearOut(){out.textContent='';urls.forEach(function(u){URL.revokeObjectURL(u)});urls=[]}
function blob(type,q){return new Promise(function(res,rej){clean.toBlob(function(b){b?res(b):rej(new Error('blob'))},type,q)})}
function mb(n){return n>=1e6?K.num(n/1e6,2)+' MB':K.num(n/1e3,0)+' KB'}
function link(b,ext){var a=document.createElement('a'),u=URL.createObjectURL(b);urls.push(u);a.className='btn sm';a.href=u;a.download='thumbnail-'+clean.width+'x'+clean.height+'.'+ext;a.textContent=K.t('save_as',{f:ext.toUpperCase(),s:mb(b.size)});a.setAttribute('data-bytes',b.size);out.appendChild(a);return a}
el('png').addEventListener('click',function(){var b=el('png');b.disabled=true;clearOut();render();st.textContent=K.t('exporting');
 blob('image/png').then(function(p){var a=link(p,'png');a.click();
  if(p.size<T.LIMIT){st.textContent=K.t('ok_png',{s:mb(p.size)});return}
  return T.under(function(q){return blob('image/jpeg',q)},T.LIMIT).then(function(j){
   if(!j||j.blob.type!=='image/jpeg'){st.textContent=K.t('err_jpeg',{s:mb(p.size)});return}
   link(j.blob,'jpg');st.textContent=K.t('big_png',{s:mb(p.size),j:mb(j.blob.size)})})})
 .catch(function(){st.textContent=K.t('err_export')}).then(function(){b.disabled=false;if(K.snap)K.snap(clean.width+' × '+clean.height)})});

applyPreset();
})();
