(function(){var K=AppKit,$=K.$;function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;')}
/* Generator: qr-code-styling (MIT). Scanner: BarcodeDetector, with the barcode-detector polyfill on zxing-wasm (MIT) where the
   browser has none (Safari, Firefox, desktop Windows). Everything is self-hosted and loaded on first use; nothing is uploaded. */
var V=K.vb,tg=$('#tg'),ts=$('#ts'),pg=$('#pg'),ps=$('#ps'),kind=$('#kind'),wf=$('#wf'),txt=$('#txt'),txtl=$('#txtl'),dots=$('#dots'),fg=$('#fg'),bg=$('#bg'),logo=$('#logo'),size=$('#size'),cw=$('#cw'),box=$('#qr'),gm=$('#gm'),
 cam=$('#cam'),img=$('#img'),vid=$('#vid'),sm=$('#sm'),res=$('#res'),QR=null,qr=null,logoUrl='',det=null,stream=null,loop=0,seen={};
function script(src){return new Promise(function(r,j){var s=document.createElement('script');s.src=src;s.onload=r;s.onerror=j;document.head.appendChild(s)})}
var st=K.state.get();if(st.k)kind.value=st.k;if(st.t!=null&&st.t!=='')txt.value=st.t;if(st.d)dots.value=st.d;if(st.c)fg.value=st.c;
function tab(scan){tg.setAttribute('aria-selected',!scan);ts.setAttribute('aria-selected',!!scan);pg.hidden=!!scan;ps.hidden=!scan;if(!scan)stop()}
tg.addEventListener('click',function(){tab(false)});ts.addEventListener('click',function(){tab(true)});
/* --- generator --- */
function wifiEsc(s){return String(s).replace(/([\;,:"])/g,'\\$1')}
function data(){var k=kind.value,t=txt.value.trim();if(k==='wifi')return 'WIFI:T:'+$('#wenc').value+';S:'+wifiEsc($('#ssid').value)+';'+($('#wenc').value==='nopass'?'':'P:'+wifiEsc($('#wpw').value)+';')+';';
 if(k==='email')return t?'mailto:'+t:'';if(k==='tel')return t?'tel:'+t.replace(/[^\d+]/g,''):'';return t}
/* the QR library writes each character as one byte; give it UTF-8 bytes so Vietnamese, Arabic etc. survive */
function utf8(s){return unescape(encodeURIComponent(s))}
function lum(h){h=h.replace('#','');var c=[0,2,4].map(function(i){var v=parseInt(h.substr(i,2),16)/255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)});return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]}
function opts(){var n=+size.value;return {width:n,height:n,type:'canvas',data:utf8(data())||' ',margin:Math.round(n/32),image:logoUrl||undefined,qrOptions:{errorCorrectionLevel:logoUrl?'H':'M'},
 dotsOptions:{type:dots.value,color:fg.value},cornersSquareOptions:{type:dots.value==='square'?'square':'extra-rounded',color:fg.value},cornersDotOptions:{type:dots.value==='square'?'square':'dot',color:fg.value},
 backgroundOptions:{color:bg.value},imageOptions:{margin:Math.round(n/100),imageSize:0.3,hideBackgroundDots:true}}}
function lib(){return QR?Promise.resolve(QR):script(V+'qr-code-styling.js').then(function(){QR=window.QRCodeStyling;return QR})}
function render(){wf.hidden=kind.value!=='wifi';txt.hidden=txtl.hidden=kind.value==='wifi';K.state.set({k:kind.value,t:txt.value,d:dots.value,c:fg.value});
 var L=lum(fg.value);cw.hidden=bg.value==='transparent'?L<0.5:1.05/(L+0.05)>=3;/* scanners need dark modules on a light background */
 lib().then(function(Q){/* the library throws when the data does not fit in the largest QR code */
  try{if(!qr){var n=new Q(opts());box.innerHTML='';n.append(box);qr=n}else qr.update(opts())}catch(e){qr=null;box.innerHTML='';usable(false);gm.textContent='! '+K.t(/overflow/i.test(String(e&&e.message||e))?'too_long':'lib_err');return}
  usable(true);var c=box.querySelector('canvas,svg');if(c){c.style.width='min(100%,320px)';c.style.height='auto'}gm.textContent=''},function(){gm.textContent=K.t('lib_err')})}
function usable(on){['#png','#svg','#chk'].forEach(function(s){$(s).disabled=!on})}
var deb=K.debounce?K.debounce(render,200):render;[txt,$('#ssid'),$('#wpw')].forEach(function(e){e.addEventListener('input',deb)});[kind,dots,fg,bg,size,$('#wenc')].forEach(function(e){e.addEventListener('change',render)});fg.addEventListener('input',deb);
logo.addEventListener('change',function(){var f=logo.files[0];if(logoUrl)URL.revokeObjectURL(logoUrl);logoUrl=f&&/^image\//.test(f.type)?URL.createObjectURL(f):'';render()});
function save(ext){if(!qr)return;var o=opts();o.type=ext==='svg'?'svg':'canvas';var q2=new QR(o);q2.getRawData(ext).then(function(b){var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='qr-code.'+ext;document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},800)})}
$('#png').addEventListener('click',function(){save('png')});$('#svg').addEventListener('click',function(){save('svg')});
/* test the code you made: decode it back with the scanner engine */
$('#chk').addEventListener('click',function(){if(!qr)return;gm.textContent=K.t('testing');qr.getRawData('png').then(function(b){return detector().then(function(d){return createImageBitmap(b).then(function(bm){return d.detect(bm)})})})
 .then(function(r){var ok=r&&r.length&&r[0].rawValue===data();gm.textContent=ok?'✓ '+K.t('test_ok'):'! '+K.t('test_bad')},function(){gm.textContent='! '+K.t('test_bad')})});
render();
/* --- scanner --- */
function detector(){if(det)return Promise.resolve(det);var nat=window.BarcodeDetector;
 return (nat&&nat.getSupportedFormats?nat.getSupportedFormats().then(function(f){return f.indexOf('qr_code')>-1?nat:null},function(){return null}):Promise.resolve(null)).then(function(N){if(N){det=new N();return det}
  return script(V+'barcode-detector.js').then(function(){var A=window.BarcodeDetectionAPI;A.setZXingModuleOverrides({locateFile:function(p,prefix){return /\.wasm$/.test(p)?V+'zxing/zxing_reader.wasm':prefix+p}});det=new A.BarcodeDetector();return det})})}
function show(list){list.forEach(function(r){var v=r.rawValue;if(seen[v])return;seen[v]=1;var url=/^https?:\/\//i.test(v),li=document.createElement('li');
 li.innerHTML='<span class="b">'+esc(r.format.replace(/_/g,' '))+'</span> <code>'+esc(v)+'</code> <button type="button" class="btn sm">'+esc(K.t('copy'))+'</button>'+(url?' <a class="btn sm" href="'+esc(v)+'" target="_blank" rel="noopener noreferrer nofollow">'+esc(K.t('open'))+'</a>':'');
 li.querySelector('button').addEventListener('click',function(){K.copy(v,this)});res.insertBefore(li,res.firstChild);sm.textContent=K.t('found',{n:Object.keys(seen).length})})}
img.addEventListener('change',function(){var f=img.files[0];img.value='';if(!f)return;sm.textContent=K.t('reading');
 detector().then(function(d){return createImageBitmap(f).then(function(bm){return d.detect(bm)})}).then(function(r){if(r.length)show(r);else sm.textContent=K.t('none')},function(){sm.textContent=K.t('scan_err')})});
function stop(){cancelAnimationFrame(loop);loop=0;if(stream){stream.getTracks().forEach(function(t){t.stop()});stream=null}vid.hidden=true;cam.setAttribute('aria-pressed','false');cam.textContent=K.t('cam_on')}
cam.addEventListener('click',function(){if(stream){stop();return}if(!navigator.mediaDevices||!navigator.mediaDevices.getUserMedia){sm.textContent=K.t('no_cam');return}
 Promise.all([detector(),navigator.mediaDevices.getUserMedia({video:{facingMode:'environment'},audio:false})]).then(function(x){var d=x[0];stream=x[1];vid.srcObject=stream;vid.hidden=false;cam.setAttribute('aria-pressed','true');cam.textContent=K.t('cam_off');sm.textContent=K.t('pointing');
  return vid.play().then(function(){var last=0;(function tick(t){loop=requestAnimationFrame(tick);if(t-last<250||vid.readyState<2)return;last=t;d.detect(vid).then(function(r){if(r.length){show(r);if(navigator.vibrate)navigator.vibrate(40)}},function(){})})(0)})},
  function(e){stop();sm.textContent=e&&e.name==='NotAllowedError'?K.t('cam_denied'):K.t('no_cam')})});
document.addEventListener('visibilitychange',function(){if(document.hidden)stop()});
})();
