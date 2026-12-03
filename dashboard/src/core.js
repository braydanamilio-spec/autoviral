/* Data layer: bounded one-shot Firestore reads + localStorage cache + demo fallback. No realtime listeners. */
(function(){
window.DEMO=window.DEMO||{channels:[],videos:[],activity:[],meters:null,stats:{},site:null,admins:[],conn:{},analytics:function(){return null},settings:{cadence:{long:1,short:1},times:{long:'19:00',short:'08:00'},languages:['pt-BR','en','de','fr','vi'],voice:'elevenlabs',links:{site:'https://aistepguide.com',sitemap:'https://aistepguide.com/sitemap.xml',github:'https://github.com/braydanamilio-spec/autoviral',studio:'https://studio.youtube.com',elevenlabs:'https://elevenlabs.io/app/usage'}}};
var CACHE_KEY='av2cache',TTL=10*60*1000;
var S=window.S={role:'owner',admins:[],conn:{},analytics:null,user:null,live:false,ch:[],vid:[],act:[],meters:null,stats:{},site:null,settings:null,demo:{},fetchedAt:0,fromCache:false};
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
 s=await F.getDocs(F.query(F.collection(db,'admins'),F.limit(50)));out.admins=s.docs.map(function(d){return Object.assign({id:d.id},d.data())});
 s=await F.getDocs(F.query(F.collection(db,'connections'),F.limit(60)));out.conn={};s.docs.forEach(function(d){out.conn[d.id]=d.data()});
 var an=await F.getDoc(F.doc(db,'analytics','summary'));out.analytics=an.exists()?an.data():null;
 cnt('r',out.channels.length+out.videos.length+out.activity.length+Object.keys(out.stats).length+out.admins.length+Object.keys(out.conn).length+4);
 return out}
function apply(raw){
 var D=window.DEMO;S.demo={};S.empty={};
 function pick(key,val,dem,isEmpty,emp){if(isEmpty){S.empty[key]=true;if(S.live&&emp!==undefined)return emp;S.demo[key]=true;return dem}return val}
 S.ch=pick('channels',raw.channels,D.channels,!raw.channels||!raw.channels.length,[]);
 if(!S.demo.channels)S.ch=S.ch.map(function(c){c=Object.assign({},c);if(!c.platform)c.platform='youtube';return c});
 S.vid=pick('videos',(raw.videos||[]).map(normVideo),D.videos,!raw.videos||!raw.videos.length,[]);
 S.act=pick('activity',raw.activity,D.activity,!raw.activity||!raw.activity.length,[]);
 S.meters=pick('meters',raw.meters,D.meters,!raw.meters,null);
 S.stats=pick('stats',raw.stats,D.stats,!raw.stats||!Object.keys(raw.stats).length,{});
 S.site=pick('site',raw.site,D.site,!raw.site,null);
 S.settings=raw.settings||D.settings;if(!raw.settings)S.empty.settings=true;
 S.admins=pick('admins',raw.admins,D.admins,!raw.admins||!raw.admins.length,[]);
 S.conn=pick('conn',raw.conn,D.conn,!raw.conn||!Object.keys(raw.conn).length,{});
 S.analytics=S.live?(raw.analytics&&raw.analytics.gsc?{gsc:raw.analytics.gsc,gscOnly:true}:null):pick('analytics',raw.analytics,D.analytics(),!raw.analytics,null);if(S.live&&!S.analytics)S.empty.analytics=true;
 var me=(S.user||'').toLowerCase(),a=S.admins.find(function(x){return (x.email||x.id||'').toLowerCase()===me});
 S.role=!S.live||S.empty.admins?'owner':(a?a.role:'viewer');S.bootstrap=S.live&&!!S.empty.admins;
 var m=JSON.parse(localStorage.getItem('av2local')||'null');if(m&&S.demo.videos)applyLocal(m);
}
window.applyRaw=function(raw){apply(raw)};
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
window.logAct=async function(msg,action,target){var o={at:nowIso(),msg:msg,by:S.user||'demo',action:action||'',target:target||''};S.act.unshift(o);S.act=S.act.slice(0,30);
 if(S.live&&!S.demo.activity){var f=FB();try{await f.F.addDoc(f.F.collection(f.db,'activity'),o);cnt('w',1)}catch(e){console.warn(e)}}}
window.can=function(l){return l==='write'?S.role!=='viewer':l==='admin'?S.role==='owner':true};
function guard(l){if(!can(l)){var e=new Error(l==='admin'?t('x401'):t('x402'));e.code='role-denied';throw e}}
window.fsSet=async function(c,id,o,merge){guard('admin');var f=FB();await f.F.setDoc(f.F.doc(f.db,c,id),o,{merge:!!merge});cnt('w',1);invalidate()};
window.fsDel=async function(c,id){guard('admin');var f=FB();await f.F.deleteDoc(f.F.doc(f.db,c,id));cnt('w',1);invalidate()};
window.fsList=async function(c,n,order){var f=FB(),F=f.F,q=order?F.query(F.collection(f.db,c),F.orderBy(order,'desc'),F.limit(n)):F.query(F.collection(f.db,c),F.limit(n));var s=await F.getDocs(q);cnt('r',s.size||1);return s.docs.map(function(d){return Object.assign({id:d.id},d.data())})};
window.patchVideo=async function(v,patch){guard('write');
 Object.assign(v,patch);patch.updated_at=nowIso();v.updated_at=patch.updated_at;
 if(S.live&&!S.demo.videos){var f=FB();await f.F.setDoc(f.F.doc(f.db,'videos',v.id),patch,{merge:true});cnt('w',1);invalidate()}
 else saveLocal(v,patch)};
window.saveSettings=async function(s){guard('admin');S.settings=s;if(S.live&&!S.demo.settings){var f=FB();await f.F.setDoc(f.F.doc(f.db,'settings','main'),s);cnt('w',1);invalidate()}else{try{localStorage.setItem('av2settings',JSON.stringify(s))}catch(e){}}};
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
window.fmtDT=function(i){if(!i)return '—';var d=new Date(i);if(isNaN(d))return String(i);var dm=p2(d.getDate())+'/'+p2(d.getMonth()+1),hm=p2(d.getHours())+':'+p2(d.getMinutes());return window.LANG==='en'?dm+', '+hm:dm+' '+hm};
window.fmtD=function(i){var d=new Date(i);return p2(d.getDate())+'/'+p2(d.getMonth()+1)};
window.toLocalInput=function(i){if(!i)return '';var d=new Date(i);return d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate())+'T'+p2(d.getHours())+':'+p2(d.getMinutes())};
window.dayKey=function(i){var d=new Date(i);return d.getFullYear()+'-'+p2(d.getMonth()+1)+'-'+p2(d.getDate())};
window.fmtNum=function(n){n=+n||0;return n>=1e6?(n/1e6).toFixed(1)+'M':n>=1e4?(n/1e3).toFixed(1)+'k':n.toLocaleString(window.LANG==='vi'?'vi-VN':'en-US')};
window.su=function(u){u=String(u==null?'':u).trim();return /^(https?:\/\/|\/(?!\/))/i.test(u)?window.esc(u):'#'};
window.esc=function(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})};
window.LANGS={'pt-BR':'🇧🇷','en':'🇺🇸','de':'🇩🇪','fr':'🇫🇷','vi':'🇻🇳','es-MX':'🇲🇽','pt-PT':'🇵🇹'};
window.STAGES=['idea','script','voice','render','review','scheduled','published'];
window.chanOf=function(id){return S.ch.find(function(c){return c.id===id})};
})();
