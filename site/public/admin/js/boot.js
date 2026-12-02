window.__fb=null;
if(window.FIREBASE_CONFIG&&!new URLSearchParams(location.search).get('demo')){try{
 const B="https://www.gstatic.com/firebasejs/10.12.2/";
 const [A,Au,F]=await Promise.all([import(B+"firebase-app.js"),import(B+"firebase-auth.js"),import(B+"firebase-firestore.js")]);
 const app=A.initializeApp(window.FIREBASE_CONFIG);
 window.__fb={A,Au,F,auth:Au.getAuth(app),db:F.getFirestore(app)};
}catch(e){console.warn("Firebase load failed",e)}}
for(const s of ["js/i18n.js","js/demo.js","js/vault.js","js/core.js","js/views.js","js/views2.js","js/views3.js","js/app.js"]){await new Promise((ok,no)=>{const e=document.createElement("script");e.src=s;e.onload=ok;e.onerror=no;document.body.appendChild(e)})}
