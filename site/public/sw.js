const V='asg-a27fe23d96',SHELL=['/offline.html','/favicon.svg','/img/logo-horizontal.svg','/android-chrome-192x192.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(SHELL)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
function trim(c){c.keys().then(k=>{if(k.length>80)c.delete(k[8]).then(()=>trim(c))})}
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);
 if(r.method!=='GET'||u.origin!==location.origin||u.pathname.startsWith('/admin')||u.pathname==='/sw.js')return;
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(x=>{const y=x.clone();caches.open(V).then(c=>{c.put(r,y);trim(c)});return x}).catch(()=>caches.match(r).then(m=>m||caches.match('/offline.html'))));return}
 if(/^\/(img|assets)\//.test(u.pathname)||/\.(png|svg|ico|webmanifest|js)$/.test(u.pathname)){e.respondWith(caches.match(r).then(m=>m||fetch(r).then(x=>{const y=x.clone();caches.open(V).then(c=>c.put(r,y));return x})))}});
