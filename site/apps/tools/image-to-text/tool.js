(function(){var K=AppKit,$=K.$;
/* OCR with tesseract.js 7 (Apache-2.0). Library, worker and the SIMD-LSTM core are self-hosted; only the language data loads from
   jsDelivr at pinned versions. Language data is checked against a SHA-256 before use and kept in this browser (IndexedDB),
   so each language downloads once. Images never leave the device. */
var V='/apps/assets/vendor/',CORE=K.vb+'tesseract-core-simd-lstm.wasm.js',/* lib + worker stay same-origin (new Worker needs it); the 3.9 MB core may come from the media host */CORE_MB=3.9,
 DATA=function(l){return 'https://cdn.jsdelivr.net/npm/@tesseract.js-data/'+l+'@1.0.0/4.0.0_best_int/'+l+'.traineddata.gz'},
 SRI={"eng":["RbTLNGckrBd08cNvQvGCuIe82yjr5j5v/5CsQfP8/5E=",2952873],"vie":["IoT2EPJiobGeyN+fGWuf9s443bSmYynpmJQd9LiWHI0=",1423003],"por":["2s68E4bdqvg4n4EJQjbMoNaQiXzeaT1Iy9qogchuK0w=",1392239],"deu":["MGxCgNDL7Ub7/3J0hr1DuScwGBuugPVpQaCR82O98os=",1333102],"fra":["1hETlnKzdSxwl+Zx5KHZIJ39N/KusIHvZIf7ozUeklU=",707406],"spa":["QL5S+XtdTrdGAHPcH5TNVGsnFQMzwL+FTtfnEy22vOs=",2100190],"ita":["9wL8+tKXzgKO3jYm0UZ7Z5OfI/8jWV+brdVGgc8lpNM=",1660998],"rus":["9R9e3JkiSf+bcKInsi8kLfpHsrG7x64Op0kIZAwQH2o=",2679598],"jpn":["K2Pr+/FITeSgjOU7Ke+YocF2WKk8vTistmXX0xbQvog=",2030256],"kor":["eMISdqsUybtzTYO+EFXZ/lRppOfpd8Ua04W+VzfmESY=",1572336],"hin":["87ag0yDfONiGF4zdcnuQ2/nfPbBTrbMr2c9z8EY82gc=",1389692],"ind":["qIltL1hKW6rnPWWLhrdlrMexW3ugXgFPYrGiojtpmpE=",1194182],"tha":["RVClUFGE0bec8QQW1bGeZDAB2VQR1ecXlU3Sb+7zrnQ=",896631],"tur":["OEug3CgEBFG3gY19YOCojfDTAD+loB1xOkaHebw9jAQ=",2141291],"ara":["9HRsRLAjQt1bPU8BmAAPR9fEnxoinmPg9DbAWS3Nljk=",1661906]},
 PAGE={en:'eng',vi:'vie',pt:'por',de:'deu',fr:'fra',es:'spa',it:'ita',ru:'rus',ja:'jpn',ko:'kor',hi:'hin',id:'ind',th:'tha',tr:'tur',ar:'ara'},
 file=$('#file'),lng=$('#lng'),en=$('#en'),enw=$('#enw'),go=$('#go'),img=$('#inp'),out=$('#out'),conf=$('#conf'),cp=$('#cp'),dl=$('#dl'),bar=$('#bar'),msg=$('#msg'),note=$('#note'),src=$('#src'),blob=null,W=null,WL='';
lng.value=PAGE[K.lang]||'eng';var st=K.state.get();if(st.l&&SRI[st.l])lng.value=st.l;if(st.e===0)en.checked=false;
function langs(){var a=[lng.value];if(lng.value!=='eng'&&en.checked)a.push('eng');return a}
/* idb-keyval's default store, which tesseract.js reads ('./<lang>.traineddata') */
function db(){return new Promise(function(res,rej){var r=indexedDB.open('keyval-store');r.onupgradeneeded=function(){r.result.createObjectStore('keyval')};r.onsuccess=function(){res(r.result)};r.onerror=function(){rej(r.error)}})}
function idb(mode,fn){return db().then(function(d){return new Promise(function(res,rej){var t=d.transaction('keyval',mode),q=fn(t.objectStore('keyval'));t.oncomplete=function(){res(q&&q.result)};t.onerror=t.onabort=function(){rej(t.error)}})})}
function has(l){return idb('readonly',function(s){return s.getKey('./'+l+'.traineddata')}).then(function(k){return k!==undefined},function(){return false})}
function coreSeen(){try{return localStorage.getItem('apps:ocr:core')==='7.0.0'}catch(e){return false}}
function need(){return Promise.all(langs().map(has)).then(function(h){var mb=coreSeen()?0:CORE_MB;langs().forEach(function(l,i){if(!h[i])mb+=SRI[l][1]/1e6});return Math.round(mb*10)/10})}
function paint(){K.state.set({l:lng.value,e:en.checked?1:0});enw.hidden=lng.value==='eng';
 need().then(function(mb){note.textContent=mb?K.t('once',{n:K.num(mb,1)}):K.t('cached');if(mb&&K.ml&&K.ml.metered()){var w=document.createElement('strong');w.className='mlwarn';w.textContent=' '+K.t('ml_cell',{n:K.num(mb,1)});note.appendChild(w)}})}
paint();lng.addEventListener('change',paint);en.addEventListener('change',paint);
function b64(buf){var s='',u=new Uint8Array(buf);for(var i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));return btoa(s)}
/* download with progress, verify SHA-256, store */
function fetchLang(l,tick){return fetch(DATA(l)).then(function(r){if(!r.ok)throw new Error('HTTP '+r.status);var rd=r.body&&r.body.getReader();
  if(!rd)return r.arrayBuffer();var parts=[],n=0;function pump(){return rd.read().then(function(x){if(x.done){var u=new Uint8Array(n),o=0;parts.forEach(function(p){u.set(p,o);o+=p.length});return u.buffer}parts.push(x.value);n+=x.value.length;tick(l,n);return pump()})}return pump()})
 .then(function(buf){return crypto.subtle.digest('SHA-256',buf).then(function(h){if(b64(h)!==SRI[l][0])throw new Error('integrity '+l);
  return idb('readwrite',function(s){return s.put(new Uint8Array(buf),'./'+l+'.traineddata')})})})}
function lib(){return window.Tesseract?Promise.resolve(window.Tesseract):new Promise(function(res,rej){var s=document.createElement('script');s.src=V+'tesseract.min.js?v=7.0.0';s.onload=function(){res(window.Tesseract)};s.onerror=rej;document.head.appendChild(s)})}
function ready(){var L=langs(),key=L.join('+');if(W&&WL===key)return Promise.resolve(W);
 return Promise.all(L.map(has)).then(function(h){var miss=L.filter(function(l,i){return !h[i]}),got={},tot=0;miss.forEach(function(l){tot+=SRI[l][1]});
  if(miss.length){bar.hidden=false;bar.max=tot;bar.value=0}
  function tick(l,n){got[l]=n;var a=0;Object.keys(got).forEach(function(k){a+=got[k]});bar.value=a;msg.textContent=K.t('ml_dl',{a:K.num(a/1e6,1),b:K.num(tot/1e6,1)})}
  return Promise.all(miss.map(function(l){return fetchLang(l,tick)}))})
 .then(lib).then(function(T){bar.removeAttribute('value');msg.textContent=K.t('ml_busy');var old=W;W=null;if(old)old.terminate();
  return T.createWorker(L.join('+'),1,{workerPath:V+'worker.min.js?v=7.0.0',workerBlobURL:false,corePath:CORE,cacheMethod:'readOnly',langPath:'https://cdn.jsdelivr.net/npm/@tesseract.js-data/'+L[0]+'@1.0.0/4.0.0_best_int',
   logger:function(m){if(m&&m.status==='recognizing text'&&typeof m.progress==='number'){bar.max=1;bar.value=m.progress}}})})
 .then(function(w){try{localStorage.setItem('apps:ocr:core','7.0.0')}catch(e){}W=w;WL=key;return w})}
function take(f){if(!f||!/^image\//.test(f.type))return;blob=f;if(img.src)URL.revokeObjectURL(img.src);img.src=URL.createObjectURL(f);img.hidden=false;src.textContent=f.name||'';go.disabled=!window.Worker||!window.crypto||!crypto.subtle}
file.addEventListener('change',function(){take(file.files[0])});
document.addEventListener('paste',function(e){var it=[].filter.call((e.clipboardData||{}).items||[],function(i){return /^image\//.test(i.type)})[0];if(it)take(it.getAsFile())});
go.addEventListener('click',function(){if(!blob)return;go.disabled=true;var t0=Date.now();
 ready().then(function(w){bar.hidden=false;bar.max=1;bar.value=0;msg.textContent=K.t('ml_busy');return w.recognize(blob)})
 .then(function(r){var d=r&&r.data||{};out.value=(d.text||'').trim();out.dir=lng.value==='ara'?'rtl':'auto';conf.textContent=d.confidence!=null?K.t('conf',{n:Math.round(d.confidence)}):'';
  cp.disabled=dl.disabled=!out.value;bar.hidden=true;msg.textContent=K.t('ml_ready')+' · '+K.num((Date.now()-t0)/1000,1)+' s';paint();K.snap&&K.snap(out.value.slice(0,60))},
  function(e){bar.hidden=true;msg.textContent=K.t('ml_err');if(window.console)console.warn(e)}).then(function(){go.disabled=!blob})});
cp.addEventListener('click',function(){K.copy?K.copy(out.value,cp):navigator.clipboard.writeText(out.value)});
dl.addEventListener('click',function(){var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([out.value],{type:'text/plain;charset=utf-8'}));a.download='text.txt';document.body.appendChild(a);a.click();setTimeout(function(){URL.revokeObjectURL(a.href);a.remove()},500)});
K.sample('file',function(){lng.value='eng';lng.dispatchEvent(new Event('change'));return K.canvasFile(1100,520,function(x,w,h){x.fillStyle='#fff';x.fillRect(0,0,w,h);x.fillStyle='#111';x.font='700 54px Arial,sans-serif';x.fillText('Meeting notes',60,100);
 x.font='36px Arial,sans-serif';['1. Ship the new drop zone on Friday.','2. Test the tools at 375 px and 1280 px.','3. Budget: 40 hours, no new servers.','Contact the team before 5 pm.'].forEach(function(t,i){x.fillText(t,60,190+i*72)})},'sample-notes.png')});
})();
