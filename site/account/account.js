/* AI Step Guide accounts: local-first store + optional Firebase sync. Vanilla JS, no build step.
   Public API: window.AV = {store, auth, ...}. Logged-out = localStorage only; on sign-in local data merges (per-item last-write-wins). */
(function(){
"use strict";
var CFG=window.AV_ACCOUNT_CONFIG||{enabled:false},L=CFG.limits||{},LSK="av_acct_v1",HINT="av_acct_hint";
var SECT=["saved","fav","progress","presets","prompts"],CAP={saved:L.maxSaved,fav:L.maxFav,progress:L.maxProgress,presets:L.maxPresets,prompts:L.maxPrompts};
var ev=document.createElement("span"),now=function(){return Date.now()},day=function(){return new Date().toISOString().slice(0,10)};
function emit(n,d){try{ev.dispatchEvent(new CustomEvent(n,{detail:d}));document.dispatchEvent(new CustomEvent("av:"+n,{detail:d}))}catch(e){}}
function blank(){return {v:1,d:{saved:{},fav:{},progress:{},presets:{},prompts:{}},prefs:{t:0},meta:{w:{day:"",n:0},e:{day:"",n:0}}}}
var st=blank();
function load(){try{var r=JSON.parse(localStorage.getItem(LSK)||"null");if(r&&r.v===1){st=r;for(var i=0;i<SECT.length;i++)st.d[SECT[i]]=st.d[SECT[i]]||{};st.prefs=st.prefs||{t:0};st.meta=st.meta||blank().meta}}catch(e){}}
function persist(){try{localStorage.setItem(LSK,JSON.stringify(st))}catch(e){}}
load();
/* ---------- helpers ---------- */
function live(sec){var o={},m=st.d[sec];for(var k in m)if(!m[k].d)o[k]=m[k];return o}
function count(sec){return Object.keys(live(sec)).length}
function prune(){var cut=now()-30*864e5;SECT.forEach(function(s){var m=st.d[s];for(var k in m)if(m[k].d&&m[k].t<cut)delete m[k]})}
function setItem(sec,id,val,del){
  if(!id||String(id).length>120)return false;
  var m=st.d[sec];if(!del&&!m[id]&&CAP[sec]&&count(sec)>=CAP[sec]){emit("limit",{section:sec});return false}
  var it={t:now()};if(del)it.d=1;else if(val!==undefined)it.v=val;m[id]=it;
  persist();emit("change",{section:sec,id:id});schedule();return true}
function bytes(){try{return new Blob([JSON.stringify(st.d)]).size}catch(e){return JSON.stringify(st.d).length}}
/* ---------- public store ---------- */
var store={
  isSaved:function(id){var x=st.d.saved[id];return !!x&&!x.d},
  toggleSaved:function(id,meta){var on=!store.isSaved(id);setItem("saved",id,on?(meta||1):undefined,!on);return on},
  isFav:function(id){var x=st.d.fav[id];return !!x&&!x.d},
  toggleFav:function(id){var on=!store.isFav(id);setItem("fav",id,on?1:undefined,!on);return on},
  getProgress:function(id){var x=st.d.progress[id];return x&&!x.d?String(x.v||""):""},
  setProgress:function(id,s){return setItem("progress",id,String(s).slice(0,64),!s)},
  getPreset:function(id){var x=st.d.presets[id];return x&&!x.d?x.v:null},
  setPreset:function(id,obj){var s=JSON.stringify(obj||{});if(s.length>4000)return false;return setItem("presets",id,obj,!obj)},
  listPrompts:function(){var m=live("prompts");return Object.keys(m).map(function(k){return {id:k,title:m[k].v.ti,body:m[k].v.b,t:m[k].t}}).sort(function(a,b){return b.t-a.t})},
  savePrompt:function(id,title,body){id=id||"p"+now().toString(36)+Math.random().toString(36).slice(2,6);title=String(title||"").trim().slice(0,120);body=String(body||"").slice(0,L.maxPromptChars||4000);if(!body)return null;return setItem("prompts",id,{ti:title||body.slice(0,40),b:body})?id:null},
  deletePrompt:function(id){setItem("prompts",id,undefined,true)},
  list:function(sec){return live(sec)},
  counts:function(){var o={};SECT.forEach(function(s){o[s]=count(s)});return o},
  bytes:bytes,
  prefs:function(){return st.prefs},
  setPref:function(k,v){st.prefs[k]=v;st.prefs.t=now();persist();emit("prefs",{key:k});schedule(true)},
  consentAt:function(){return st.meta.consentAt||0},
  setConsent:function(){st.meta.consentAt=now();persist()},
  exportLocal:function(){return JSON.parse(JSON.stringify({data:st.d,prefs:st.prefs}))},
  clearLocal:function(){st=blank();persist();emit("change",{})},
  refresh:function(){load();emit("change",{});schedule()}   /* site/static/mine.js writes the same localStorage key directly */
};
/* ---------- merge (per item last-write-wins; tombstones keep deletions) ---------- */
function mergeMap(a,b){var out={},n=0,k;for(k in a)out[k]=a[k];for(k in b){if(!out[k]||(b[k].t||0)>(out[k].t||0)){out[k]=b[k];n++}}return {m:out,changed:n}}
function mergeAll(remote){var changedLocal=0;SECT.forEach(function(s){var r=mergeMap(st.d[s],remote&&remote[s]||{});st.d[s]=r.m;changedLocal+=r.changed});return changedLocal}
/* ---------- Firebase (lazy) ---------- */
var readyP=null,fb=null,fbP=null,user=null,remoteOK=true,dirty=false,dirtyPrefs=false,timer=null,uidDocs=null,synced=false,lastWrite=0;
function flagsOK(){return CFG.enabled}
function loadSDK(){
  if(fbP)return fbP;if(!flagsOK())return Promise.reject(new Error("off"));
  fbP=Promise.all([import(CFG.sdk+"firebase-app.js"),import(CFG.sdk+"firebase-auth.js"),import(CFG.sdk+"firebase-firestore.js")]).then(function(m){
    var app=m[0].initializeApp(CFG.firebase);fb={A:m[1],F:m[2],auth:m[1].getAuth(app),db:m[2].getFirestore(app)};
    try{fb.auth.useDeviceLanguage()}catch(e){}
    return fb}).catch(function(e){fbP=null;throw e});
  return fbP}
function ref(path){var p=path.split("/");return fb.F.doc.apply(null,[fb.db].concat(p))}
function rateOK(){var w=st.meta.w;if(w.day!==day()){w.day=day();w.n=0}return w.n<(L.maxWritesPerDay||30)}
function bump(){var w=st.meta.w;if(w.day!==day()){w.day=day();w.n=0}w.n++;persist()}
function remoteFlags(){
  if(!CFG.remoteFlagDoc)return Promise.resolve({signIn:true,sync:true});
  var c;try{c=JSON.parse(sessionStorage.getItem("av_flags")||"null")}catch(e){}
  if(c)return Promise.resolve(c);
  return fb.F.getDoc(ref(CFG.remoteFlagDoc)).then(function(s){var d=s.exists()?s.data():{};var f={signIn:d.signIn!==false,sync:d.sync!==false};try{sessionStorage.setItem("av_flags",JSON.stringify(f))}catch(e){}return f}).catch(function(){return {signIn:true,sync:true}})}
/* ---------- sync ---------- */
function syncEnabled(){return st.prefs.sync!==false}
function schedule(prefsToo){if(prefsToo)dirtyPrefs=true;dirty=true;if(!user||!syncEnabled()||!synced)return;clearTimeout(timer);timer=setTimeout(flush,L.syncDebounceMs||20000)}
function docData(){prune();var o={v:1,updatedAt:fb.F.serverTimestamp()};SECT.forEach(function(s){o[s]=st.d[s]});return o}
function profileDoc(first,extra){var p=st.prefs,o={v:1,updatedAt:fb.F.serverTimestamp(),email:(user.email||"").slice(0,254),name:String(p.name||user.displayName||"").slice(0,80),prefs:{lang:String(p.lang||"").slice(0,8),news:!!p.news,sync:p.sync!==false,avatar:!!p.avatar},consent:{at:st.meta.consentAt||now(),ver:1}};if(first)o.createdAt=fb.F.serverTimestamp();if(extra)for(var k in extra)o[k]=extra[k];return o}
function flush(){
  if(!user||!fb||!dirty||!syncEnabled())return Promise.resolve();
  if(!navigator.onLine){emit("status",{s:"offline"});return Promise.resolve()}
  if(!rateOK()){emit("status",{s:"limit"});return Promise.resolve()}
  if(now()-lastWrite<(L.minWriteGapMs||10000)){clearTimeout(timer);timer=setTimeout(flush,L.minWriteGapMs);return Promise.resolve()}
  var jobs=[];dirty=false;lastWrite=now();
  jobs.push(fb.F.setDoc(ref("users/"+user.uid+"/data/main"),docData()));bump();
  if(dirtyPrefs){dirtyPrefs=false;jobs.push(fb.F.setDoc(ref("users/"+user.uid),profileDoc(false),{merge:true}));bump()}
  return Promise.all(jobs).then(function(){emit("status",{s:"synced"})}).catch(function(e){dirty=true;if(e&&e.code==="permission-denied")emit("error",{code:"blocked"});emit("status",{s:"error",e:e&&e.code})})}
function firstSync(){
  var uid=user.uid;
  return Promise.all([fb.F.getDoc(ref("users/"+uid)),fb.F.getDoc(ref("users/"+uid+"/data/main"))]).then(function(r){
    var prof=r[0],data=r[1],merged=0;
    if(prof.exists()){var p=prof.data();
      var rp=p.prefs||{};if(!st.prefs.t||(p.updatedAt&&p.updatedAt.toMillis&&p.updatedAt.toMillis()>st.prefs.t)){if(rp.lang)st.prefs.lang=rp.lang;st.prefs.news=!!rp.news;if(rp.sync===false)st.prefs.sync=false;st.prefs.avatar=!!rp.avatar;if(p.name)st.prefs.name=p.name}}
    if(data.exists())merged=mergeAll(data.data());
    persist();synced=true;
    var jobs=[];
    if(!prof.exists()){jobs.push(fb.F.setDoc(ref("users/"+uid),profileDoc(true)));bump()}
    if(!data.exists()||dirty||hasLocalOnly(data.exists()?data.data():null)){jobs.push(fb.F.setDoc(ref("users/"+uid+"/data/main"),docData()));bump();dirty=false}
    emit("change",{section:"*"});if(merged)emit("merged",{n:merged});
    return Promise.all(jobs)}).then(function(){emit("status",{s:"synced"})})}
function hasLocalOnly(remote){var any=false;SECT.forEach(function(s){var m=st.d[s],r=remote&&remote[s]||{};for(var k in m)if(!r[k]||(m[k].t||0)>(r[k].t||0))any=true});return any}
/* ---------- auth ---------- */
var auth={
  user:function(){return user},
  enabled:flagsOK,
  /* Call on pages that show account UI. Restores session only if the visitor signed in before (no SDK load for anonymous visitors). */
  init:function(){if(!flagsOK())return Promise.resolve(null);var hint;try{hint=localStorage.getItem(HINT)}catch(e){}
    if(!hint)return Promise.resolve(null);return auth.ready()},
  ready:function(){if(readyP)return readyP;readyP=loadSDK().then(function(){return new Promise(function(res){var first=true;fb.A.onAuthStateChanged(fb.auth,function(u){user=u;
    if(u){try{localStorage.setItem(HINT,"1")}catch(e){}emit("auth",{user:pub(u)});firstSync().catch(function(e){emit("status",{s:"error",e:e&&e.code})})}
    else{synced=false;emit("auth",{user:null})}
    if(first){first=false;res(u)}})})});return readyP},
  google:function(){return loadSDK().then(function(){return remoteFlags()}).then(function(f){if(!f.signIn)throw coded("off");var p=new fb.A.GoogleAuthProvider();p.setCustomParameters({prompt:"select_account"});return fb.A.signInWithPopup(fb.auth,p)}).then(function(c){return afterSignIn(c)}).catch(mapErr)},
  sendLink:function(email,pending){email=String(email||"").trim().toLowerCase();
    if(!/^[^@\s]{1,64}@[^@\s]+\.[^@\s]{2,}$/.test(email)||email.length>254)return Promise.reject(coded("email"));
    if(window.AV_isDisposable&&window.AV_isDisposable(email))return Promise.reject(coded("disposable"));
    var e=st.meta.e;if(e.day!==day()){e.day=day();e.n=0}if(e.n>=(L.emailLinksPerDay||3))return Promise.reject(coded("limit"));
    return loadSDK().then(function(){return remoteFlags()}).then(function(f){if(!f.signIn)throw coded("off");
      return fb.A.sendSignInLinkToEmail(fb.auth,email,{url:location.origin+"/account/?c=1",handleCodeInApp:true})}).then(function(){e.n++;persist();try{localStorage.setItem("av_email_pending",email);if(pending)localStorage.setItem("av_pending_action",pending)}catch(x){}}).catch(mapErr)},
  isLink:function(){if(!/[?&]oobCode=/.test(location.search))return Promise.resolve(false);return loadSDK().then(function(){return fb.A.isSignInWithEmailLink(fb.auth,location.href)}).catch(function(){return false})},
  pendingEmail:function(){try{return localStorage.getItem("av_email_pending")||""}catch(e){return ""}},
  completeLink:function(email){return loadSDK().then(function(){return fb.A.signInWithEmailLink(fb.auth,email,location.href)}).then(function(c){try{localStorage.removeItem("av_email_pending")}catch(e){}return afterSignIn(c)}).catch(function(e){throw mapErr(e,true)})},
  signOut:function(){if(!fb)return Promise.resolve();return flush().catch(function(){}).then(function(){return fb.A.signOut(fb.auth)}).then(function(){try{localStorage.removeItem(HINT)}catch(e){}user=null;synced=false;emit("auth",{user:null})})},
  methods:function(){if(!user)return [];return user.providerData.map(function(p){return p.providerId})},
  flush:flush,
  /* GDPR/LGPD access + portability: everything we hold, as JSON. */
  exportAll:function(){var out={exportedAt:new Date().toISOString(),site:location.hostname,local:store.exportLocal()};
    if(!user||!fb)return Promise.resolve(out);
    return Promise.all([fb.F.getDoc(ref("users/"+user.uid)),fb.F.getDoc(ref("users/"+user.uid+"/data/main"))]).then(function(r){
      var ser=function(x){return JSON.parse(JSON.stringify(x,function(k,v){return v&&typeof v==="object"&&typeof v.toDate==="function"?v.toDate().toISOString():v}))};
      out.account={uid:user.uid,email:user.email,emailVerified:user.emailVerified,providers:auth.methods(),createdAt:user.metadata.creationTime,lastSignIn:user.metadata.lastSignInTime};
      out.profile=r[0].exists()?ser(r[0].data()):null;out.synced=r[1].exists()?ser(r[1].data()):null;return out})},
  /* Erasure: re-auth, delete docs, delete auth user, clear local copy. */
  reauth:function(){if(!user)return Promise.reject(coded("generic"));var ids=auth.methods();
    if(ids.indexOf("google.com")>-1)return fb.A.reauthenticateWithPopup(user,new fb.A.GoogleAuthProvider()).catch(mapErr);
    return Promise.reject(coded("needlink"))},
  reauthWithLink:function(email){var cred=fb.A.EmailAuthProvider.credentialWithLink(email,location.href);return fb.A.reauthenticateWithCredential(user,cred).catch(mapErr)},
  deleteAccount:function(){if(!user)return Promise.reject(coded("generic"));var uid=user.uid;
    return fb.F.deleteDoc(ref("users/"+uid+"/data/main")).then(function(){return fb.F.deleteDoc(ref("users/"+uid))}).then(function(){return fb.A.deleteUser(user)}).then(function(){store.clearLocal();try{localStorage.removeItem(HINT);localStorage.removeItem(LSK)}catch(e){}user=null;emit("auth",{user:null});emit("deleted",{})}).catch(mapErr)},
  saveProfile:function(name,avatar){st.prefs.name=String(name||"").trim().slice(0,80);st.prefs.avatar=!!avatar;st.prefs.t=now();persist();dirtyPrefs=true;dirty=true;lastWrite=0;return flush()}
};
function pub(u){return u?{uid:u.uid,email:u.email,name:u.displayName,photo:u.photoURL,emailVerified:u.emailVerified}:null}
function afterSignIn(c){if(!st.meta.consentAt)st.meta.consentAt=now();persist();return c}
function coded(c){var e=new Error(c);e.avCode=c;return e}
function mapErr(e,rethrow){var c=e&&e.avCode;if(!c){var k=e&&e.code||"";c=/popup-closed|cancelled-popup/.test(k)?"popup":/network/.test(k)?"network":/user-disabled/.test(k)?"blocked":/invalid-action-code|expired-action-code|invalid-email/.test(k)?"expired":/unauthorized-domain/.test(k)?"domain":/too-many|quota/.test(k)?"limit":/requires-recent-login/.test(k)?"needlink":/^off$/.test(e&&e.message)?"off":/permission/.test(k)?"blocked":"generic"}
  var o=new Error(c);o.avCode=c;throw o}
document.addEventListener("visibilitychange",function(){if(document.visibilityState==="hidden"&&dirty&&user)flush()});
window.addEventListener("online",function(){if(dirty&&user)schedule()});
window.AV={cfg:CFG,store:store,auth:auth,on:function(n,f){ev.addEventListener(n,function(e){f(e.detail)})},bytes:bytes,fmtBytes:function(n){return n<1024?n+" B":(n/1024).toFixed(n<10240?1:0)+" KB"}};
})();
