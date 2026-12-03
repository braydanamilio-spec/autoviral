/* Auth gate: nothing but the login card exists until Google sign-in AND a Firestore permission probe succeed.
   The app modules (and any data) are loaded only afterwards. No emails are compared here: Firestore rules are the gate. */
(function(){
var f=window.__fb,$=function(i){return document.getElementById(i)},MODS=["js/vault.js","js/core.js","js/views.js","js/views2.js","js/views3.js","js/views4.js","js/app.js"],loaded=false,busy=false;
function note(kind,txt){var n=$('gnote');if(!n)return;if(!txt){n.classList.add('hide');n.textContent='';return}n.className='gnote '+kind;n.textContent=txt;n.removeAttribute('data-i18n')}
function notek(kind,k){note(kind,t(k));var n=$('gnote');if(n)n.setAttribute('data-i18n',k)}
function gate(){$('gate').style.display='grid'}
function load(){if(loaded)return Promise.resolve();loaded=true;return MODS.reduce(function(p,s){return p.then(function(){return new Promise(function(ok,no){var e=document.createElement('script');e.src=s;e.onload=ok;e.onerror=no;document.body.appendChild(e)})})},Promise.resolve())}
async function deny(){try{localStorage.removeItem('av2login')}catch(e){}try{await f.Au.signOut(f.auth)}catch(e){}notek('err','x008');var o=$('btn-other');if(o)o.classList.remove('hide');gate()}
if(!f){gate();notek('err','x397');return}
gate();
f.Au.onAuthStateChanged(f.auth,async function(u){
 if(loaded)return;
 if(!u){gate();return}
 if(!u.emailVerified){await deny();return}
 if(busy)return;busy=true;
 try{await f.F.getDoc(f.F.doc(f.db,'settings','main'))}catch(e){busy=false;if(e&&e.code==='permission-denied'){await deny()}else{notek('err','x398');gate()}return}
 try{var t=+localStorage.getItem('av2login')||0;if(!t||Date.now()-t>12*3600*1000){localStorage.setItem('av2login',String(Date.now()))}}catch(e){}
 try{await load()}catch(e){busy=false;notek('err','x399');gate()}
});
async function signIn(other){var p=new f.Au.GoogleAuthProvider();p.setCustomParameters({prompt:'select_account'});note('',null);
 try{try{await f.Au.signInWithPopup(f.auth,p)}catch(pe){if(/popup-blocked|operation-not-supported|web-storage-unsupported/.test(pe.code||'')){await f.Au.signInWithRedirect(f.auth,p);return}throw pe}}
 catch(e){if(e&&(e.code==='auth/popup-closed-by-user'||e.code==='auth/cancelled-popup-request'))return;notek('err','x400')}}
document.addEventListener('click',function(e){if(loaded)return;if(e.target.closest('#gbtn'))signIn();else if(e.target.closest('#btn-other'))signIn(1)});
})();
