/* Browser-side encrypted vault: AES-GCM 256 key derived with PBKDF2-SHA256 (310k iterations) from the owner's passphrase.
 * Only ciphertext + salt + iv are stored in Firestore (vault/*). The passphrase and plaintext never leave the browser
 * and are never persisted (memory only for the session). Losing the passphrase = losing the secrets (no recovery). */
(function(root){
 var C=(root.crypto||{}).subtle?root.crypto:null,enc=new TextEncoder(),dec=new TextDecoder(),ITER=310000;
 function b64(buf){var a=new Uint8Array(buf),s='';for(var i=0;i<a.length;i++)s+=String.fromCharCode(a[i]);return btoa(s)}
 function unb64(s){var b=atob(s),a=new Uint8Array(b.length);for(var i=0;i<b.length;i++)a[i]=b.charCodeAt(i);return a}
 var V={
  ok:function(){return !!C},
  newSalt:function(){return b64(C.getRandomValues(new Uint8Array(16)))},
  derive:async function(pass,saltB64){var km=await C.subtle.importKey('raw',enc.encode(pass),'PBKDF2',false,['deriveKey']);
   return C.subtle.deriveKey({name:'PBKDF2',salt:unb64(saltB64),iterations:ITER,hash:'SHA-256'},km,{name:'AES-GCM',length:256},false,['encrypt','decrypt'])},
  encrypt:async function(key,text){var iv=C.getRandomValues(new Uint8Array(12)),ct=await C.subtle.encrypt({name:'AES-GCM',iv:iv},key,enc.encode(text));return{iv:b64(iv),ct:b64(ct)}},
  decrypt:async function(key,iv,ct){var pt=await C.subtle.decrypt({name:'AES-GCM',iv:unb64(iv)},key,unb64(ct));return dec.decode(pt)}
 };
 root.Vault=V;if(typeof module!=='undefined')module.exports=V;
})(typeof window!=='undefined'?window:globalThis);
