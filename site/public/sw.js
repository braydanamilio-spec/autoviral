const V='asg-399b00763d',SHELL=['/offline.html','/favicon.svg','/img/logo-horizontal.svg','/android-chrome-192x192.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
function trim(c){c.keys().then(k=>{if(k.length>80)c.delete(k[8]).then(()=>trim(c))})}
function put(r,x){if(x&&x.ok&&x.type==='basic'){const y=x.clone();caches.open(V).then(c=>{c.put(r,y);trim(c)})}return x}
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/adm'+'in')||u.pathname.startsWith('/account')||u.pathname==='/sw.js')return;
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(x=>put(r,x)).catch(()=>caches.match(r).then(m=>m||caches.match('/offline.html'))));return}
 if(/\.(js|webmanifest|json)$/.test(u.pathname)){e.respondWith(caches.match(r).then(m=>{const f=fetch(r).then(x=>put(r,x)).catch(()=>m);return m||f}));return}
 if(/^\/(img|assets)\//.test(u.pathname)||/\.(png|svg|ico)$/.test(u.pathname)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>put(r,x))))}});
