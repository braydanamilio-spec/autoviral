/* Admin smoke + safety test (no browser, no network): every page renders with an empty live project and with review items; QC gate and rules guard hold. */
const fs=require('fs'),path=require('path'),assert=require('assert'),D=path.join(__dirname,'..','dashboard');
const el=()=>new Proxy({classList:{add(){},remove(){},toggle(){},contains(){return false}},dataset:{},style:{},addEventListener(){},querySelector(){return null},querySelectorAll(){return []},setAttribute(){},appendChild(){},remove(){},insertAdjacentHTML(){},value:'',innerHTML:'',textContent:''},{});
global.window=global;
global.document={documentElement:el(),body:el(),head:el(),readyState:'complete',addEventListener(){},querySelector(){return null},querySelectorAll(){return []},getElementById:()=>el(),createElement:()=>el()};
const store={};global.localStorage=global.sessionStorage={getItem:k=>k in store?store[k]:null,setItem(k,v){store[k]=String(v)},removeItem(k){delete store[k]}};
Object.defineProperty(global,'navigator',{value:{language:'vi'},configurable:true});
global.location={search:'',hash:'',hostname:'aistepguide.com'};global.history={replaceState(){}};global.addEventListener=()=>{};global.scrollTo=()=>{};
global.setTimeout=()=>0;global.setInterval=()=>0;
const review=JSON.parse(fs.readFileSync(path.join(D,'..','pipeline','data','review','videos.json'),'utf8'));
global.fetch=()=>new Promise(()=>{});
const never=()=>new Promise(()=>{});window.__fb={db:{},F:new Proxy({Timestamp:{fromDate:d=>d}},{get:(o,k)=>k in o?o[k]:never})};
for(const m of ['i18n','vault','core','views','views2','views3','views4','views5','icons','views6','views7','views8','views9','views10'])(0,eval)(fs.readFileSync(path.join(D,'src',m+'.js'),'utf8'));
window.rerender=()=>{};window.CURPAGE=()=>'overview';window.go=()=>{};
const PAGES=['today','growth','overview','analytics','users','inbox','reports','send','pipeline','calendar','review','radar','flow','content','channels','alerts','health','keys','quota','settings','trends'];
S.live=true;S.user='owner@example.com';window.applyRaw({});
function renderAll(){for(const lang of ['vi','en']){window.LANG=lang;for(const p of PAGES){const h=window.VIEWS[p]();assert(h&&h.length>20,p+' empty');assert(!/>undefined<|\[object Object\]|NaN%/.test(h),p+' ('+lang+') shows junk')}}}
renderAll();
/* Pipeline A-Z with data: stuck + failed + late-store video, open ci-failure issue, build near the ceiling -> red alerts, no junk, both languages, no switch buttons */
{const iso=h=>new Date(Date.now()-h*36e5).toISOString(),it=review.items.slice(0,3).map(x=>Object.assign({},x));
it[0].pipe={state:'draft_running',step:'draft',run:1,since:iso(9)};it[1].pipe={state:'qc_failed',step:'voice',run:2,since:iso(2),scores:{post:80},reason:'POST 80 < 92',alert:true};it[2].pipe={state:'store_pending',step:'voice',run:3,since:iso(30),store_since:iso(30),stored:false};
window.__DEV_FLOW={videos:it,vp:{enabled:true,stuck_hours:6,store_alert_hours:26,ramp:[{from:'2000-01-01',longs_per_day:3,shorts_per_day:3}]},plan:{dry_run:true,ceiling_per_day:36,slots:[{date:'2026-12-07',channel:'vi',status:'empty'}],inventory:{vi:{approved_long:0,approved_short:0,waiting_owner:2}}},st:{updated:iso(1),limits_today:{longs:3},kinds:{long:{in_scope:9,running:1,passed_qc:2,stored:1,store_pending:1,qc_failed:1,blocked:0,scheduled:0,voiced_today:1},short:{}}},ap:{enabled:false,stop:false},wp:{enabled:true},flow:{start:'2026-12-06',langs:{vi:{published:5,days:{'2026-12-08':1},later:0},en:{published:5,days:{},later:0}}},bs:{public_bytes:190e6,budget_mb:200,files:10,html_pages:5},issues:[{number:1,title:'ci red',html_url:'https://x/1',updated_at:iso(1)}]};
window.loadFlow();window.CURPAGE=()=>'flow';
for(const lang of ['vi','en']){window.LANG=lang;const h=window.VIEWS.flow();
 assert((h.match(/class="alert bad"/g)||[]).length>=4,'flow: red alerts missing ('+lang+')');assert(h.includes(it[0].slug),'flow: video row missing');assert(h.includes('fl-t'),'flow: tables missing');
 assert(!/>undefined<|\[object Object\]|NaN/.test(h)&&!/>fl_[a-z0-9_]+</.test(h),'flow ('+lang+') shows junk or an untranslated key');
 assert(/(Công tắc|Dung lượng|Chờ lưu)/.test(h)===(lang==='vi'),'flow ('+lang+') language mix')}
assert(!/data-flsw|data-fl(on|off)/.test(window.VIEWS.flow()),'flow must have no switch buttons');window.CURPAGE=()=>'overview';delete window.__DEV_FLOW;}

{const iso=h=>new Date(Date.now()-h*36e5).toISOString();
window.__DEV_TODAY={sys:{status_overall:'attention',uptime:{probes:[{path:'/admin/',http:302,ms:50}],ssl:{days_left:10}}},gr:{pass_mark:85,summary:{articles:5,avg_score:90,below_pass:1,by_lang:{vi:{articles:5,avg_score:80,below_pass:1,scheduled:2}}},translation_gaps:[{id:'x'}],articles:[{key:'vi/a',url:'/vi/a/',score:80,fixes:['fix']}],keywords:{en:[{query:'q',seed:'s',hits:1,action:'new_article'}]}},web:{status:'not_connected'},content:{site:{articles:5,pages_total:1518,pages_by_lang:{vi:115}}},seo:{status:'completed',conclusion:'failure',updated_at:iso(1)},probes:[{path:'/',http:200,ms:80},{path:'/vi/',http:500,ms:90}]};
window.__DEV_FLOW=window.__DEV_FLOW||{videos:[{id:'a',slug:'s-a',lang:'vi',stage:'final_review',pipe:{state:'done'}},{id:'b',slug:'s-b',lang:'en',stage:'draft_silent',pipe:{state:'qc_failed',reason:'POST 80 < 92',alert:true,run:5}},{id:'c',slug:'s-c',lang:'de',stage:'draft_silent',pipe:{state:'store_pending',since:iso(30),store_since:iso(30),store_at:iso(1),store_note:'Drive upload_session -> 429 d1-budget',run:6}}],vp:{},plan:{},ap:{},wp:{},st:null,flow:null,bs:null,issues:[]};window.loadFlow();window.loadToday();
for(const pg of ['today','growth']){window.CURPAGE=()=>pg;for(const lang of ['vi','en']){window.LANG=lang;const h=window.VIEWS[pg]();
 assert(!/>undefined<|\[object Object\]|NaN/.test(h)&&!/>(td|gr|fl)_[a-z0-9_]+</.test(h),pg+' ('+lang+') junk or untranslated key');
 assert(!/data-(flsw|tdsw)|data-fl(on|off)/.test(h),pg+' must have no switch buttons');
 if(pg==='today'){assert((h.match(/class="alert bad"/g)||[]).length>=3,'today: red alerts missing');assert(h.includes('id="fl-q"'),'today: slug search missing');assert(h.includes('data-tdcopy'),'today: safe actions missing');assert(h.includes('Drive 429'),'today: Drive 429 state missing');assert(!/delete|xo[áa]|huỷ/i.test(h.replace(/Không có nút xoá hay huỷ|No delete or cancel buttons|changes and deletes nothing|không đổi hay xoá/g,'')),'today: no delete/cancel actions')}
 else{assert(h.includes('aria-valuenow'),'growth: milestone bar missing');assert(h.includes('1,000')||h.includes('1.000'),'growth: targets missing')}}}
window.CURPAGE=()=>'overview';delete window.__DEV_TODAY;delete window.__DEV_FLOW;}
/* rules guard: no admin record -> no list */
assert.strictEqual(window.rulesList(),null);assert(!window.rulesCard().includes('<textarea'));
S.bootstrap=false;S.admins=[{id:'other@example.com',role:'owner'}];assert.strictEqual(window.rulesList(),null,'list without me must be blocked');
S.admins.push({id:'owner@example.com',role:'owner'});assert.deepStrictEqual(window.rulesList(),['other@example.com','owner@example.com']);
assert(!window.lastOwner('owner@example.com'));S.admins.shift();assert(window.lastOwner('owner@example.com'));
/* QC gate */
assert(window.qcPass({score:92}));assert(!window.qcPass({score:91.9}));assert(!window.qcPass({score:99,critical:1}));assert(!window.qcPass(null));
const items=review.items.slice(0,2).map((x,i)=>Object.assign({},x,{stage:'final_review',qc:{post:{score:i?50:95,pass:!i,critical:0}}}));
window.REVIEW4.vid=items;window.REVIEW4.rev={};window.REVIEW4.at.vid=Date.now();
S.vid=items.map(x=>({id:x.id,rid:x.id,src:'review',title:x.title,lang:x.lang,platform:'youtube',channel:'yt-vi',format:'long',stage:'review'}));
const card=window.cardExtra(S.vid[1]);assert(card.includes('QC 50.0'));
assert(window.VIEWS.pipeline().includes('draggable="false"'));
renderAll();
/* radar: real data renders, filters work, single-source stories cannot be drafted, hostile text is escaped */
const rad=JSON.parse(fs.readFileSync(path.join(D,'..','pipeline','data','radar.json'),'utf8'));
rad.items.unshift({id:'s-x',type:'news',title:'<img src=x onerror=1>',url:'javascript:alert(1)',sources:['javascript:alert(1)'],orgs:['o'],topics:['agents'],channels:['en'],parts:{},score:99,draftable:false});
window.RADAR.d=rad;window.RADAR.sel='s-x';
for(const lang of ['vi','en']){window.LANG=lang;const h=window.VIEWS.radar();assert(!h.includes('<img src=x')&&!h.includes('href="javascript'),'unescaped');assert(!h.includes('data-rdmake'),'single source must not draft');assert(!/>undefined<|NaN%/.test(h))}
const repo=rad.items.find(x=>x.type==='repo');if(repo){window.RADAR.sel=repo.id;assert(window.VIEWS.radar().includes('data-rdmake="article"'));assert(window.draftCmd(repo,'article').includes('story_id='+repo.id+' -f kinds=article'));window.RADAR.type='repo';assert(window.radarRows().every(x=>x.type==='repo'))}
/* trends: real data renders, filters work, hostile text is escaped, safe actions only, a11y basics (labels, pressed state, unique ids, no junk) */
const tr=JSON.parse(fs.readFileSync(path.join(D,'..','pipeline','data','trends','latest.json'),'utf8'));
assert(tr.ideas.length>=10&&tr.ideas.length<=20,'trends: 10-20 ideas expected, got '+tr.ideas.length);
for(const i of tr.ideas){assert(i.title&&i.angle&&i.keyword&&i.priority_langs.length&&['short','long','both'].includes(i.video)&&i.hook.en&&i.hook.vi,'trends: idea '+i.id+' incomplete');assert(i.signals.every(s=>/^https:\/\//.test(s.url)),'trends: non-https source in '+i.id)}
tr.ideas.unshift({id:'t-x',title:'<img src=x onerror=1>',angle:'<script>1</script>',keyword:'k"><b>',keywords_secondary:['<i>'],priority_langs:['en'],video:'short',pattern:'release',hook:{en:'<b>',vi:'x'},score:99,scores:{heat:.5,fit:.5,competition:.5},signals:[{title:'<u>',url:'javascript:alert(1)',source:'s'}]});
tr.ideas[0].feedback={action:'retitle',path:'/guides/<b>x/',views:40,impressions:500,ctr:0.01};window.TRENDS.d=tr;window.TRENDS.q={items:[]};window.TRENDS.sel='t-x';window.CURPAGE=()=>'trends';
for(const lang of ['vi','en']){window.LANG=lang;const h=window.VIEWS.trends();
 assert(!h.includes('<img src=x')&&!h.includes('<script>1')&&!h.includes('href="javascript')&&!h.includes('<b>"'),'trends: unescaped ('+lang+')');
 assert(!/>undefined<|\[object Object\]|NaN/.test(h)&&!/>tr_[a-z0-9_]+</.test(h),'trends ('+lang+') junk or untranslated key');
 assert(h.includes('data-trqueue')&&h.includes('data-trcopy'),'trends: safe actions missing');assert(h.includes('CTR 1.0%')&&!h.includes('/guides/<b>'),'trends: feedback line missing or unescaped');assert(!/data-(publish|post|approve)/.test(h),'trends must not publish');
 for(const m of h.match(/<(input|select)\b[^>]*>/g)||[])assert(/aria-label="[^"]+"/.test(m),'trends a11y: control without label '+m.slice(0,60));
 for(const m of h.match(/<button\b[^>]*>[\s\S]*?<\/button>/g)||[])assert(m.replace(/<[^>]+>/g,'').trim().length>0,'trends a11y: empty button');
 assert(/aria-pressed="(true|false)"/.test(h)&&h.includes('role="group"'),'trends a11y: toggle state missing');
 const ids=(h.match(/\bid="[^"]+"/g)||[]);assert.strictEqual(new Set(ids).size,ids.length,'trends a11y: duplicate ids')}
window.LANG='en';window.TRENDS.sel=tr.ideas[1].id;assert(window.trendPickCmd({id:'t-a1; rm -rf /'})==='gh workflow run trend-radar.yml -f pick=t-a1rm-rf','trends: pick command not sanitised');
window.TRENDS.vid='long';assert(window.trendRows().every(x=>x.video==='long'||x.video==='both'));window.TRENDS.vid='';window.TRENDS.lang='vi';assert(window.trendRows().every(x=>x.priority_langs.includes('vi')));window.TRENDS.lang='';
assert(window.trendMd(tr.ideas[1]).includes(tr.ideas[1].keyword));
window.TRENDS.q={items:[{id:tr.ideas[1].id,brief:'pipeline/data/trends/briefs/x.md'}]};assert(window.VIEWS.trends().includes('tr_queued')===false&&window.VIEWS.trends().includes('/blob/main/pipeline/data/trends/briefs/x.md'),'trends: queued brief link missing');
window.CURPAGE=()=>'overview';
window.TRENDS.d={ideas:[],sources:{ok:0,total:0,failed:[]}};window.TRENDS.q={items:[]};window.TRENDS.sel='';
/* language mixing: the English UI shows no Vietnamese (content titles/channel names excluded: no content loaded here) */
window.REVIEW4.vid=[];S.vid=[];window.RADAR.d={items:[],channels:[]};
const VI=/[ăắằẳẵặâấầẩẫậđêếềểễệôốồổỗộơớờởỡợưứừửữựảạẻẽẹỉĩịỏọủũụỳỷỹỵ]|>\s*Xem\b/i;
window.LANG='en';for(const p of PAGES){const h=window.VIEWS[p]().replace(/<(script|style)[\s\S]*?<\/\1>/g,'');const bad=(h.match(/>[^<>]+<|(?:title|placeholder|aria-label)="[^"]+"/g)||[]).filter(x=>VI.test(x));assert.deepStrictEqual(bad,[],p+' (en) shows Vietnamese')}
for(const f of fs.readdirSync(path.join(D,'src'))){if(f==='i18n.js'||!f.endsWith('.js'))continue;const code=fs.readFileSync(path.join(D,'src',f),'utf8').replace(/\/\*[\s\S]*?\*\//g,'').replace(/\/[^\/\n]+\/\.test\(/g,'re(') /* header-matching regexes read Vietnamese CSVs on purpose */;const bad=(code.match(/'(?:[^'\\\n]|\\.)*'/g)||[]).filter(x=>VI.test(x)||/\bXem\b/.test(x));assert.deepStrictEqual(bad,[],'hard-coded Vietnamese in '+f+': use t()')}
(async()=>{
 await assert.rejects(window.patchVideo(S.vid[1],{stage:'scheduled',scheduled_at:'2027-01-01T00:00:00Z'}),'failed QC must not schedule');
 await assert.rejects(window.patchVideo(S.vid[0],{stage:'published'}));
 await assert.rejects(window.patchVideo(S.vid[0],{stage:'idea'}));
 console.log('admin OK: '+PAGES.length+' pages x vi/en, rules guard, QC gate');
})().catch(e=>{console.error(e);process.exit(1)});
