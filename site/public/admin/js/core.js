/* Data layer: bounded one-shot Firestore reads + localStorage cache + demo fallback. No realtime listeners. */
(function(){
var CACHE_KEY='av2cache',TTL=10*60*1000;
var S=window.S={user:null,live:false,ch:[],vid:[],act:[],meters:null,stats:{},site:null,settings:null,demo:{},fetchedAt:0,fromCache:false};
var COLL=['channels','videos','activity','meters','stats','site','settings'];
function today(){return new Date().toISOString().slice(0,10)}
function cnt(kind,n){try{var k='av2'+kind+today();localStorage.setItem(k,String((+localStorage.getItem(k)||0)+n))}catch(e){}}
window.counter=function(kind){try{return +localStorage.getItem('av2'+kind+today())||0}catch(e){return 0}};
var FB=function(){return window.__fb};
function lim(q,n){return q}
async function fetchLive(){
 var f=FB(),F=f.F,db=f.db,out={};
 var s;
 s=await F.getDocs(F.query(F.collection(db,'channels'),F.limit(30)));out.channels=s.docs.map(function(d){return Object.assign({id:d.id},d.data())});
 s=await F.getDocs(F.query(F.collection(db,'videos'),F.limit(200)));out.videos=s.docs.map(function(d){return Object.assign({id:d.id},d.data())});
 s=await F.getDocs(F.query(F.collection(db,'activity'),F.orderBy('at','desc'),F.limit(30)));out.activity=s.docs.map(function(d){return d.data()});
 var m=await F.getDoc(F.doc(db,'meters','current'));out.meters=m.exists()?m.data():null;
 s=await F.getDocs(F.query(F.collection(db,'stats'),F.limit(30)));out.stats={};s.docs.forEach(function(d){out.stats[d.id]=Object.assign({id:d.id},d.data())});
 var si=await F.getDoc(F.doc(db,'site','state'));out.site=si.exists()?si.data():null;
 var se=await F.getDoc(F.doc(db,'settings','main'));out.settings=se.exists()?se.data():null;
 cnt('r',out.channels.length+out.videos.length+out.activity.length+Object.keys(out.stats).length+3);
 return out}
function apply(raw){
 var D=window.DEMO;S.demo={};
 function pick(key,val,dem,isEmpty){if(isEmpty){S.demo[key]=true;return dem}return val}
 S.ch=pick('channels',raw.channels,D.channels,!raw.channels||!raw.channels.length);
 if(!S.demo.channels)S.ch=S.ch.map(function(c){c=Object.assign({},c);if(!c.platform)c.platform='youtube';return c});
 S.vid=pick('videos',(raw.videos||[]).map(normVideo),D.videos,!raw.videos||!raw.videos.length);
 S.act=pick('activity',raw.activity,D.activity,!raw.activity||!raw.activity.length);
 S.meters=pick('meters',raw.meters,D.meters,!raw.meters);
 S.stats=pick('stats',raw.stats,D.stats,!raw.stats||!Object.keys(raw.stats).length);
 S.site=pick('site',raw.site,D.site,!raw.site);
 S.settings=pick('settings',raw.settings,D.settings,!raw.settings);
 var m=JSON.parse(localStorage.getItem('av2local')||'null');if(m&&S.demo.videos)applyLocal(m);
}
function normVideo(v){v=Object.assign({},v);v.format=v.format||((v.duration_s||v.dur||0)>180?'long':'short');v.duration_s=v.duration_s||v.dur||0;
 v.channel=v.channel||('yt-'+v.lang);v.platform=v.platform||'youtube';v.disclosure=v.disclosure||{};v.title=v.title||v.id;return v}
function applyLocal(m){S.vid.forEach(function(v){var o=m[v.id];if(o)Object.assign(v,o)})}
function saveLocal(v,patch){try{var m=JSON.parse(localStorage.getItem('av2local')||'{}');m[v.id]=Object.assign(m[v.id]||{},patch);localStorage.setItem('av2local',JSON.stringify(m))}catch(e){}}
window.loadAll=async function(force){
 var raw=null;
 if(!S.live){apply({});S.fromCache=false;return}
 if(!force){try{var c=JSON.parse(localStorage.getItem(CACHE_KEY)||'null');if(c&&Date.now()-c.t<TTL&&c.u===S.user){raw=c.raw;S.fetchedAt=c.t;S.fromCache=true}}catch(e){}}
 if(!raw){raw=await fetchLive();S.fetchedAt=Date.now();S.fromCache=false;try{localStorage.setItem(CACHE_KEY,JSON.stringify({t:S.fetchedAt,u:S.user,raw:raw}))}catch(e){}}
 apply(raw)};
function invalidate(){try{localStorage.removeItem(CACHE_KEY)}catch(e){}}
function nowIso(){return new Date().toISOString()}
window.logAct=async function(msg){S.act.unshift({at:nowIso(),msg:msg});S.act=S.act.slice(0,30);
 if(S.live&&!S.demo.activity){var f=FB();try{await f.F.addDoc(f.F.collection(f.db,'activity'),{at:nowIso(),msg:msg});cnt('w',1)}catch(e){console.warn(e)}}}
window.patchVideo=async function(v,patch){
 Object.assign(v,patch);patch.updated_at=nowIso();v.updated_at=patch.updated_at;
 if(S.live&&!S.demo.videos){var f=FB();await f.F.setDoc(f.F.doc(f.db,'videos',v.id),patch,{merge:true});cnt('w',1);invalidate()}
 else saveLocal(v,patch)};
window.saveSettings=async function(s){S.settings=s;if(S.live&&!S.demo.settings){var f=FB();await f.F.setDoc(f.F.doc(f.db,'settings','main'),s);cnt('w',1);invalidate()}else{try{localStorage.setItem('av2settings',JSON.stringify(s))}catch(e){}}};
window.seedAll=async function(){var f=FB(),F=f.F,D=window.DEMO,n=0;
 async function put(c,id,o){await F.setDoc(F.doc(f.db,c,id),o);n++}
 for(const c of D.channels){var o=Object.assign({},c);delete o.id;delete o.flag;await put('channels',c.id,o)}
 for(const v of D.videos){var o=Object.assign({},v);delete o.id;await put('videos',v.id,o)}
 await put('meters','current',D.meters);for(const k in D.stats){var o=Object.assign({},D.stats[k]);delete o.id;await put('stats',k,o)}
 await put('site','state',D.site);await put('settings','main',D.settings);
 for(const a of D.activity){await F.addDoc(F.collection(f.db,'activity'),a);n++}
 cnt('w',n);invalidate()};
/* helpers */
var p2=function(n){return String(n).padStart(2,'0')};
window.fmtDT=function(i){if(!i)return '—';var d=new Date(i);if(isNaN(d))return String(i);return p2(d.getDate())+'/'+p2(d.getMonth()+1)+' '+p2(d.getHours())+':'+p2(d.getMinutes())};
window.fmtD=function(i){var d=new Date(i);return p2(d.getDate())+'/'+p2(d.getMonth()+1)};
window.toLocalInput=function(i){if(!i)return '';var d=new Date(i);return d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate())+'T'+p2(d.getHours())+':'+p2(d.getMinutes())};
window.dayKey=function(i){var d=new Date(i);return d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate())};
window.fmtNum=function(n){n=+n||0;return n>=1e6?(n/1e6).toFixed(1)+'M':n>=1e4?(n/1e3).toFixed(1)+'k':n.toLocaleString('en-US')};
window.esc=function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
window.LANGS={'pt-BR':'🇧🇷','en':'🇺🇸','de':'🇩🇪','fr':'🇫🇷','vi':'🇻🇳','es-MX':'🇲🇽','pt-PT':'🇵🇹'};
window.STAGES=['idea','script','voice','render','review','scheduled','published'];
window.chanOf=function(id){return S.ch.find(function(c){return c.id===id})};
})();
