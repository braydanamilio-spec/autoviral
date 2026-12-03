/* Public pre-auth surface: login strings + auth gate only. The admin app (markup, strings, code) is loaded from js/app/main.js
   ONLY after Google sign-in + email_verified + a successful read of an owner-only Firestore doc. No emails here: Firestore rules decide. */
(function(){
try{localStorage.getItem('x')}catch(e){var _m={};try{Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:function(k){return k in _m?_m[k]:null},setItem:function(k,v){_m[k]=String(v)},removeItem:function(k){delete _m[k]}}})}catch(e2){}}
window.STR={vi:{g_title:'Đăng nhập quản trị',g_sub:'Chỉ tài khoản chủ dự án được phép. Phiên tự hết hạn sau 12 giờ.',g_google:'Đăng nhập với Google',g_other:'Dùng tài khoản khác',g_back:'← Về website',x008:'Không có quyền truy cập.',x397:'Không tải được dịch vụ đăng nhập. Tải lại trang.',x398:'Không kết nối được. Kiểm tra mạng và thử lại.',x399:'Không tải được ứng dụng. Tải lại trang.',x400:'Đăng nhập không thành công.',g_exp:'Phiên đã hết hạn. Đăng nhập lại.'},
en:{g_title:'Admin sign-in',g_sub:'Project owner accounts only. Sessions expire after 12 hours.',g_google:'Sign in with Google',g_other:'Use another account',g_back:'← Back to website',x008:'Access denied.',x397:'Could not load the sign-in service. Reload the page.',x398:'Could not connect. Check your network and try again.',x399:'Could not load the app. Reload the page.',x400:'Sign-in failed.',g_exp:'Session expired. Sign in again.'}};
window.LANG=(function(){var d=/^vi/i.test(navigator.language||'')?'vi':'en';try{var s=localStorage.getItem('av2lang');return s==='vi'||s==='en'?s:d}catch(e){return d}})();
window.t=function(k){var S=window.STR;return (S[window.LANG]&&S[window.LANG][k])||(S.en&&S.en[k])||(S.vi&&S.vi[k])||k};
window.applyStatic=function(){[].forEach.call(document.querySelectorAll('[data-i18n]'),function(e){e.textContent=window.t(e.dataset.i18n)});[].forEach.call(document.querySelectorAll('[data-i18n-ph]'),function(e){e.placeholder=window.t(e.dataset.i18nPh)})};
window.setLang=function(l){window.LANG=l;try{localStorage.setItem('av2lang',l)}catch(e){}document.documentElement.lang=l;window.applyStatic()};
document.documentElement.lang=window.LANG;window.applyStatic();

var f=window.__fb,$=function(i){return document.getElementById(i)},SESSION=12*3600*1000,loaded=false,busy=false;
function note(kind,k){var n=$('gnote');if(!n)return;if(!k){n.className='gnote hide';n.textContent='';n.removeAttribute('data-i18n');return}n.className='gnote '+kind;n.setAttribute('data-i18n',k);n.textContent=t(k)}
function gate(){$('gate').style.display='grid'}
function loadApp(){if(loaded)return Promise.resolve();if(location.protocol.indexOf('http')===0&&location.hostname!=='aistepguide.com'&&location.hostname!=='localhost')return Promise.reject(new Error('host'));loaded=true;return new Promise(function(ok,no){var s=document.createElement('script');s.src='js/app/main.js';s.onload=ok;s.onerror=function(){loaded=false;no(new Error('app'))};document.body.appendChild(s)})}
async function out(k,other){try{localStorage.removeItem('av2login')}catch(e){}try{await f.Au.signOut(f.auth)}catch(e){}note('err',k);var o=$('btn-other');if(o&&other)o.classList.remove('hide');gate()}
try{var pend=sessionStorage.getItem('av2note');if(pend){sessionStorage.removeItem('av2note');note('err',pend)}}catch(e){}
if(!f){gate();note('err','x397');return}
gate();
f.Au.onAuthStateChanged(f.auth,async function(u){
 if(loaded){if(!u){try{document.cookie='av_admin=; Path=/admin/js/app/; Max-Age=0; Secure; SameSite=Strict'}catch(e){}location.replace(location.pathname)}return}   // signed out inside the app: drop all app code/state
 if(!u){gate();return}
 if(!u.emailVerified){await out('x008',1);return}
 var t0=0;try{t0=+localStorage.getItem('av2login')||0}catch(e){}
 if(t0&&Date.now()-t0>SESSION){await out('g_exp');return}
 if(busy)return;busy=true;
 try{await f.F.getDoc(f.F.doc(f.db,'settings','main'))}catch(e){busy=false;if(e&&e.code==='permission-denied')await out('x008',1);else{note('err','x398');gate()}return}
 try{if(!t0)localStorage.setItem('av2login',String(Date.now()))}catch(e){}
 try{if(u.getIdToken&&location.protocol==='https:'){var tk=await u.getIdToken();document.cookie='av_admin='+tk+'; Path=/admin/js/app/; Max-Age=3300; Secure; SameSite=Strict'}}catch(e){}   // for the optional edge Worker (docs/ADMIN.md 'Edge gate')
 try{await loadApp()}catch(e){busy=false;note('err','x399');gate()}
});
async function signIn(){var p=new f.Au.GoogleAuthProvider();p.setCustomParameters({prompt:'select_account'});note('',null);try{localStorage.removeItem('av2login')}catch(e){}
 try{try{await f.Au.signInWithPopup(f.auth,p)}catch(pe){if(/popup-blocked|operation-not-supported|web-storage-unsupported/.test(pe.code||'')){await f.Au.signInWithRedirect(f.auth,p);return}throw pe}}
 catch(e){if(e&&(e.code==='auth/popup-closed-by-user'||e.code==='auth/cancelled-popup-request'))return;note('err','x400')}}
document.addEventListener('click',function(e){if(loaded)return;if(e.target.closest('#gbtn')||e.target.closest('#btn-other'))signIn()});
})();
