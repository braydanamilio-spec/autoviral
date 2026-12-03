/* Demo data: used for any empty collection so every screen is reviewable. Dates are relative to now. */
(function(){
var CH=[['pt-BR','IA na Prática','@iapratica-tech'],['en','AI Step by Step','@aistep-tech'],['de','KI Schritt für Schritt','@ki-schritt-tech'],['fr',"L'IA pas à pas",'@ia-pasapas-tech'],['vi','AI Từng Bước','@aitungbuoc-tech']];
var FLAG={'pt-BR':'🇧🇷','en':'🇺🇸','de':'🇩🇪','fr':'🇫🇷','vi':'🇻🇳'};
function iso(dOff,h,m){var d=new Date();d.setDate(d.getDate()+dOff);d.setHours(h,m||0,0,0);return d.toISOString()}
var T={
'pt-BR':['Por que a IA esquece o começo da conversa?','Prompt caching: pague menos','5 dicas para o contexto longo','O que são agentes de IA?','RAG em 60 segundos'],
en:['Why does AI forget the start of your chat?','Prompt caching: pay less','5 tips for long context','What are AI agents?','RAG in 60 seconds'],
de:['Warum vergisst die KI den Anfang des Chats?','Prompt-Caching: weniger zahlen','5 Tipps für langen Kontext','Was sind KI-Agenten?','RAG in 60 Sekunden'],
fr:["Pourquoi l'IA oublie le début de la conversation ?",'Prompt caching : payez moins','5 astuces pour le long contexte',"C'est quoi un agent IA ?",'RAG en 60 secondes'],
vi:['Vì sao AI quên đầu cuộc trò chuyện?','Prompt caching: trả ít hơn','5 mẹo cho ngữ cảnh dài','Agent AI là gì?','RAG trong 60 giây']};
var channels=[],videos=[],n=0;
['youtube','facebook'].forEach(function(p){CH.forEach(function(c,i){
 var id=(p==='youtube'?'yt-':'fb-')+c[0];
 var st=(p==='facebook'&&c[0]==='vi')?'pending':(p==='facebook'&&c[0]==='de'?'error':'active');
 channels.push({id:id,platform:p,lang:c[0],name:c[1],handle:p==='youtube'?c[2]:c[1],url:p==='youtube'?'https://www.youtube.com/'+c[2]:'https://facebook.com/',status:st,
  last_post_at:st==='active'?iso(-1-(i%2),19,0):null,next_post_at:st==='active'?iso(0,i%2?8:19,0):null,flag:FLAG[c[0]]});
 // videos: stage cycle per channel/lang
 var stages=['published','scheduled','idea','scheduled','published','script','scheduled','review','voice','published','render','scheduled'];
 T[c[0]].forEach(function(title,k){
  ['short','long'].forEach(function(fmt,fi){
   if(p==='facebook'&&fmt==='long')return;
   var s=stages[(k*2+fi+i*3+(p==='facebook'?5:0))%stages.length];n++;
   var off=(s==='published')?-1-((k+i)%3):(s==='scheduled'?((k+i)%5)+1:null);
   var v={id:'demo-'+id+'-'+k+'-'+fmt,title:title+(fmt==='long'?' (Long)':''),lang:c[0],channel:id,platform:p,format:fmt,stage:s,duration_s:fmt==='short'?58:540,voice:'ElevenLabs · Brian',
    file:null,scheduled_at:null,published_at:null,disclosure:{voice:s!=='review'?false:false,synthetic:false,source:false,original:false},desc:'Voz gerada por IA. Fonte: documentação oficial.',updated_at:iso(-(n%4),10)};
   if(s==='published'){v.published_at=iso(off,fmt==='short'?8:19,0);v.scheduled_at=v.published_at;v.disclosure={voice:true,synthetic:true,source:true,original:true}}
   if(s==='scheduled'){v.scheduled_at=iso(off,fmt==='short'?8:19,0);v.disclosure={voice:true,synthetic:true,source:true,original:true}}
   videos.push(v)})})
})});
var stats={};channels.forEach(function(c,i){if(c.status==='pending')return;var base=300+i*180;var ser=[];for(var d=0;d<7;d++)ser.push(Math.round(base*(0.6+Math.sin(d+i)*0.25+d*0.07)));
 stats[c.id]={id:c.id,views7d:ser.reduce(function(a,b){return a+b},0),subs:120+i*47,posts:6+i,series:ser,updated_at:iso(0,6)}});
/* today slots + a few review videos fully checked (quick-approve) */
(function(){var h=new Date().getHours(),sl=[[Math.max(0,h-3),'published'],[Math.max(0,h-1),'scheduled'],[Math.min(23,h+2),'scheduled'],[Math.min(23,h+5),'scheduled']],pool=videos.filter(function(v){return v.platform==='youtube'&&(v.stage==='scheduled'||v.stage==='published')}),used={};
 sl.forEach(function(x,i){var v=pool.find(function(p){var k=p.channel+p.format;return !used[k]&&p.channel!=='yt-vi'||i>1&&!used[p.channel+p.format]});if(!v)return;used[v.channel+v.format]=1;v.scheduled_at=iso(0,x[0],0);v.stage=x[1];if(x[1]==='published')v.published_at=v.scheduled_at;v.format=v.format});
 var r=videos.filter(function(v){return v.stage==='review'});r.slice(0,2).forEach(function(v){v.disclosure={voice:true,synthetic:true,source:true,original:true}})})();
function an90(){var days=[],b=new Date();for(var i=89;i>=0;i--){var x=new Date(b);x.setDate(b.getDate()-i);days.push({d:x.toISOString().slice(0,10),visits:Math.round(120+i*-0.6+90+Math.sin(i/4)*40+(90-i)*3),yt_views:Math.round(400+Math.sin(i/3)*120+(90-i)*9),fb_reach:Math.round(150+Math.cos(i/5)*60+(90-i)*2)})}return days}
function analytics(){return{updated_at:iso(0,6),days:an90(),visits_note:'demo',
 top:[{title:'How to write better prompts',url:'/en/prompts/',views:812},{title:'Claude vs ChatGPT vs Gemini',url:'/en/chatgpt-vs-claude-vs-gemini/',views:640},{title:'Prompt caching explained',url:'/en/prompt-caching/',views:411},{title:'Cách viết prompt hiệu quả',url:'/vi/prompts/',views:366},{title:'AI agents explained',url:'/en/agents/',views:290}],
 sources:[{name:'Google',n:1420},{name:'Direct',n:610},{name:'YouTube',n:480},{name:'Facebook',n:220},{name:'Reddit',n:90}],
 countries:[{name:'US',n:1100},{name:'BR',n:520},{name:'VN',n:410},{name:'DE',n:260},{name:'FR',n:190}],
 devices:[{name:'Mobile',n:1700},{name:'Desktop',n:900},{name:'Tablet',n:90}],
 gsc:{clicks:318,impressions:12400,ctr:2.6,position:14.2,queries:[{q:'prompt caching',clicks:44,imp:900},{q:'claude vs chatgpt',clicks:31,imp:2100},{q:'what is rag',clicks:22,imp:1500}]}}}
window.DEMO={admins:[{id:'owner@example.com',email:'owner@example.com',role:'owner',status:'active',last_seen:iso(0,8)},{id:'editor@example.com',email:'editor@example.com',role:'editor',status:'active',last_seen:iso(-1,17)},{id:'viewer@example.com',email:'viewer@example.com',role:'viewer',status:'invited'}],
 conn:(function(){var c={};['pt-BR','en','de','fr','vi'].forEach(function(l,i){c['youtube-'+l]={status:i===4?'missing':'ok',created_at:iso(-40,9),expires_at:null,scopes:['youtube.upload','youtube.readonly'],checked_at:iso(-1,9)};c['facebook-'+l]={status:i===4?'missing':(i===2?'expiring':'ok'),created_at:iso(-20,9),expires_at:iso(i===2?9:50,9),scopes:['pages_manage_posts','pages_read_engagement'],checked_at:iso(-1,9)}});
  c.elevenlabs={status:'ok',created_at:iso(-30,9),scopes:['text_to_speech'],checked_at:iso(-1,9)};c.gemini={status:'missing'};c.cloudflare={status:'missing'};c.github={status:'ok',created_at:iso(-60,9),scopes:['actions:write','contents:write'],checked_at:iso(-1,9)};c.firebase={status:'ok',created_at:iso(-70,9),checked_at:iso(0,7)};c.meta={status:'missing'};c.stitch={status:'ok',created_at:iso(-5,9)};return c})(),
 analytics:analytics,channels:channels,videos:videos,
 activity:[{at:iso(0,7,56),msg:'Render xong 4 video tập 1 (pt-BR, en, de, fr)'},{at:iso(0,7,59),msg:'ElevenLabs: giọng Brian v3 OK (3.6k ký tự)'},{at:iso(-1,19,2),msg:'YouTube: đã đăng IA na Prática / Short'},{at:iso(-1,8,1),msg:'Facebook Page AI Step by Step: đăng Reel'}],
 meters:{elevenlabs:{used:3600,limit:10000},ytQuota:{used:3200,limit:10000},ytUploads:{used:2,limit:5},ghMinutes:{used:840,limit:2000},fsReads:{used:1200,limit:50000},fsWrites:{used:140,limit:20000},hosting:{used:1.8,limit:10},updated_at:iso(0,7)},
 stats:stats,
 site:{deploy_at:iso(-1,22,10),deploy_note:'site/ build 2026-12-01',sitemap_count:0,articles:[
  {title:'How to write better prompts',url:'https://aistepguide.com/en/prompts/',lastmod:'2026-12-01'},{title:'Claude vs ChatGPT',url:'https://aistepguide.com/en/claude-vs-chatgpt/',lastmod:'2026-11-30'},{title:'Prompt caching explained',url:'https://aistepguide.com/en/prompt-caching/',lastmod:'2026-11-29'},{title:'Context window tips',url:'https://aistepguide.com/en/context-window/',lastmod:'2026-11-28'}]},
 settings:{cadence:{long:1,short:1},times:{long:'19:00',short:'08:00'},languages:['pt-BR','en','de','fr','vi'],voice:'elevenlabs',links:{site:'https://aistepguide.com',sitemap:'https://aistepguide.com/sitemap.xml',github:'https://github.com/braydanamilio-spec/autoviral',studio:'https://studio.youtube.com',elevenlabs:'https://elevenlabs.io/app/usage'}}};
})();

/* demo for inbox/reports/notices (dev only) */
(function(){var iso=function(d,h){var x=new Date();x.setDate(x.getDate()-d);x.setHours(x.getHours()-h);return x.toISOString()};
window.DEMO3={inbox:[{id:'m1',at:iso(0,2),from:'Marta S.',email:'marta@example.com',subject:'Hợp tác tài trợ kênh pt-BR',body:'Chào team, bên mình muốn tài trợ 1 video về công cụ học ngoại ngữ…',kind:'partners',status:'new'},{id:'m2',at:iso(1,5),from:'Jean D.',email:'jean@example.com',subject:'Question about the French channel',body:'Do you plan weekly uploads for the FR channel?',kind:'contact',status:'new'},{id:'m3',at:iso(3,1),from:'Press desk',email:'press@example.org',subject:'Interview request',body:'We would like a short interview about AI-assisted video…',kind:'press',status:'read'}],
 reports:[{id:'r1',at:iso(0,9),type:'error',url:'/en/articles/example-guide/',msg:'Link ở mục 3 bị hỏng.',status:'new'},{id:'r2',at:iso(2,3),type:'dmca',url:'/pt-br/articles/example/',msg:'Yêu cầu gỡ nội dung (mẫu).',status:'new'}],
 notices:[{id:'n1',at:iso(1,0),title:'Bản tin tuần (nháp)',body:'Tuần này: 3 công cụ miễn phí mới…',audience:'all',status:'draft'}]};

window.DEMO3.subscribers=[{id:'s1',at:iso(1,2),email:'reader1@example.com',lang:'en',status:'active'},{id:'s2',at:iso(2,4),email:'reader2@example.com',lang:'pt-BR',status:'active'}];})();

window.__DEV_REVIEW={"schema": 1, "updated": "2026-12-03T01:05:00Z", "items": [{"id": "context-windows.vi", "slug": "context-windows", "lang": "vi", "title": "Context window là gì? Giải thích dễ hiểu", "stage": "final_review", "run_id": 47008244814, "qc": {"pre": {"score": 95.1, "pass": true, "critical": 0}, "post": {"score": 94.3, "pass": true, "critical": 0}}, "fixes": ["ch3 00:41 static frame 3.4 s > 3 s", "ch5 karaoke line break mid-phrase"], "mp4": "https://drive.google.com/file/d/EXAMPLE/view", "thumb": "", "duration_s": 512, "updated": "2026-12-03T01:05:00Z"}, {"id": "context-windows.en", "slug": "context-windows", "lang": "en", "title": "What is a context window?", "stage": "voiced", "run_id": 47008262277, "qc": {"pre": {"score": 93.0, "pass": true, "critical": 0}, "post": {"score": 92.4, "pass": false, "critical": 1}}, "fixes": ["ASR CER 10.6% (> 8%)"], "mp4": "", "duration_s": 498, "updated": "2026-12-03T00:40:00Z"}, {"id": "rag-basics.vi", "slug": "rag-basics", "lang": "vi", "title": "RAG cơ bản", "stage": "draft_silent", "qc": {"pre": {"score": 96.0, "pass": true, "critical": 0}}, "fixes": [], "updated": "2026-12-02T22:00:00Z"}]};
