if(location.protocol.indexOf('http')===0&&!/^(aistepguide\.com|localhost|127\.0\.0\.1)$/.test(location.hostname))throw new Error('host');
window.__fb=null;
if(window.FIREBASE_CONFIG){try{
 const B="https://www.gstatic.com/firebasejs/10.12.2/";
 const [A,Au,F]=await Promise.all([import(B+"firebase-app.js"),import(B+"firebase-auth.js"),import(B+"firebase-firestore.js")]);
 const app=A.initializeApp(window.FIREBASE_CONFIG);
 window.__fb={A,Au,F,auth:Au.getAuth(app),db:F.getFirestore(app)};
}catch(e){console.warn("Firebase load failed")}}
for(const f of ["js/login.js"]){await new Promise((ok,no)=>{const s=document.createElement("script");s.src=f;s.onload=ok;s.onerror=no;document.body.appendChild(s)})}
