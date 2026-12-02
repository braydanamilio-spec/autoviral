/* COPY to config.js (gitignored, injected at build/deploy like dashboard/config.js). AI Step Guide accounts: public config (Firebase web config is public by design; access is enforced by Firestore rules + Auth). */
window.AV_ACCOUNT_CONFIG={
  enabled:true,                 /* kill switch #1 (static): false = UI hidden, local-only mode, no Firebase SDK loaded */
  remoteFlagDoc:"publicConfig/accounts", /* kill switch #2 (remote, 1 read/session, optional): {signIn:bool, sync:bool} */
  firebase:{apiKey:"YOUR_FIREBASE_WEB_API_KEY",authDomain:"autoviral-studio-qk.firebaseapp.com",projectId:"autoviral-studio-qk",appId:"1:460809225759:web:973f440e5a72c6de04772a"},
  sdk:"https://www.gstatic.com/firebasejs/10.12.2/",
  turnstileSiteKey:"",          /* optional: Cloudflare Turnstile site key (public). Empty = widget skipped */
  limits:{syncDebounceMs:20000,minWriteGapMs:10000,maxWritesPerDay:30,emailLinksPerDay:3,maxSaved:500,maxPrompts:100,maxPresets:100,maxProgress:200,maxFav:100,maxPromptChars:4000,docBudgetBytes:200000}
};
