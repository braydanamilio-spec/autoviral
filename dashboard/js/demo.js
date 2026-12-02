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
window.DEMO={channels:channels,videos:videos,
 activity:[{at:iso(0,7,56),msg:'Render xong 4 video tập 1 (pt-BR, en, de, fr)'},{at:iso(0,7,59),msg:'ElevenLabs: giọng Brian v3 OK (3.6k ký tự)'},{at:iso(-1,19,2),msg:'YouTube: đã đăng IA na Prática / Short'},{at:iso(-1,8,1),msg:'Facebook Page AI Step by Step: đăng Reel'}],
 meters:{elevenlabs:{used:3600,limit:10000},ytQuota:{used:3200,limit:10000},ytUploads:{used:2,limit:5},ghMinutes:{used:840,limit:2000},fsReads:{used:1200,limit:50000},fsWrites:{used:140,limit:20000},hosting:{used:1.8,limit:10},updated_at:iso(0,7)},
 stats:stats,
 site:{deploy_at:iso(-1,22,10),deploy_note:'site/ build 2026-12-01',sitemap_count:0,articles:[
  {title:'How to write better prompts',url:'https://aistepguide.com/en/prompts/',lastmod:'2026-12-01'},{title:'Claude vs ChatGPT',url:'https://aistepguide.com/en/claude-vs-chatgpt/',lastmod:'2026-11-30'},{title:'Prompt caching explained',url:'https://aistepguide.com/en/prompt-caching/',lastmod:'2026-11-29'},{title:'Context window tips',url:'https://aistepguide.com/en/context-window/',lastmod:'2026-11-28'}]},
 settings:{cadence:{long:1,short:1},times:{long:'19:00',short:'08:00'},languages:['pt-BR','en','de','fr','vi'],voice:'elevenlabs',links:{site:'https://aistepguide.com',sitemap:'https://aistepguide.com/sitemap.xml',github:'https://github.com/braydanamilio-spec/autoviral',studio:'https://studio.youtube.com',elevenlabs:'https://elevenlabs.io/app/usage'}}};
})();
