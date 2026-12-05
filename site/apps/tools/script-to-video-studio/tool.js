/* Script -> Video Studio. 100% in the browser: no server, no upload. Icons: Lucide (ISC licence, see /apps/assets LICENSE-lucide). */
(function(){'use strict';
var W0=window,K=W0.AppKit;
/* ================= pure core (also used by tests/test_svs.cjs) ================= */
var IC={"brain":"<path d=\"M12 18V5\"/><path d=\"M15 13a4.17 4.17 0 0 1-3-4 4.17 4.17 0 0 1-3 4\"/><path d=\"M17.598 6.5A3 3 0 1 0 12 5a3 3 0 1 0-5.598 1.5\"/><path d=\"M17.997 5.125a4 4 0 0 1 2.526 5.77\"/><path d=\"M18 18a4 4 0 0 0 2-7.464\"/><path d=\"M19.967 17.483A4 4 0 1 1 12 18a4 4 0 1 1-7.967-.517\"/><path d=\"M6 18a4 4 0 0 1-2-7.464\"/><path d=\"M6.003 5.125a4 4 0 0 0-2.526 5.77\"/>","cpu":"<path d=\"M12 20v2\"/><path d=\"M12 2v2\"/><path d=\"M17 20v2\"/><path d=\"M17 2v2\"/><path d=\"M2 12h2\"/><path d=\"M2 17h2\"/><path d=\"M2 7h2\"/><path d=\"M20 12h2\"/><path d=\"M20 17h2\"/><path d=\"M20 7h2\"/><path d=\"M7 20v2\"/><path d=\"M7 2v2\"/><rect x=\"4\" y=\"4\" width=\"16\" height=\"16\" rx=\"2\"/><rect x=\"8\" y=\"8\" width=\"8\" height=\"8\" rx=\"1\"/>","code":"<path d=\"m16 18 6-6-6-6\"/><path d=\"m8 6-6 6 6 6\"/>","terminal":"<path d=\"M12 19h8\"/><path d=\"m4 17 6-6-6-6\"/>","database":"<ellipse cx=\"12\" cy=\"5\" rx=\"9\" ry=\"3\"/><path d=\"M3 5V19A9 3 0 0 0 21 19V5\"/><path d=\"M3 12A9 3 0 0 0 21 12\"/>","cloud":"<path d=\"M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z\"/>","lock":"<rect width=\"18\" height=\"11\" x=\"3\" y=\"11\" rx=\"2\" ry=\"2\"/><path d=\"M7 11V7a5 5 0 0 1 10 0v4\"/>","shield":"<path d=\"M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z\"/>","zap":"<path d=\"M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z\"/>","rocket":"<path d=\"M12 15v5s3.03-.55 4-2c1.08-1.62 0-5 0-5\"/><path d=\"M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09\"/><path d=\"M9 12a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-6 11a22.4 22.4 0 0 1-4 2z\"/><path d=\"M9 12H4s.55-3.03 2-4c1.62-1.08 5 .05 5 .05\"/>","dollar-sign":"<line x1=\"12\" x2=\"12\" y1=\"2\" y2=\"22\"/><path d=\"M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6\"/>","coins":"<path d=\"M13.744 17.736a6 6 0 1 1-7.48-7.48\"/><path d=\"M15 6h1v4\"/><path d=\"m6.134 14.768.866-.5 2 3.464\"/><circle cx=\"16\" cy=\"8\" r=\"6\"/>","clock":"<circle cx=\"12\" cy=\"12\" r=\"10\"/><path d=\"M12 6v6l4 2\"/>","chart-column":"<path d=\"M3 3v16a2 2 0 0 0 2 2h16\"/><path d=\"M18 17V9\"/><path d=\"M13 17V5\"/><path d=\"M8 17v-3\"/>","message-square":"<path d=\"M22 17a2 2 0 0 1-2 2H6.828a2 2 0 0 0-1.414.586l-2.202 2.202A.71.71 0 0 1 2 21.286V5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2z\"/>","image":"<rect width=\"18\" height=\"18\" x=\"3\" y=\"3\" rx=\"2\" ry=\"2\"/><circle cx=\"9\" cy=\"9\" r=\"2\"/><path d=\"m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21\"/>","video":"<path d=\"m16 13 5.223 3.482a.5.5 0 0 0 .777-.416V7.87a.5.5 0 0 0-.752-.432L16 10.5\"/><rect x=\"2\" y=\"6\" width=\"14\" height=\"12\" rx=\"2\"/>","mic":"<path d=\"M12 19v3\"/><path d=\"M19 10v2a7 7 0 0 1-14 0v-2\"/><rect x=\"9\" y=\"2\" width=\"6\" height=\"13\" rx=\"3\"/>","globe":"<circle cx=\"12\" cy=\"12\" r=\"10\"/><path d=\"M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20\"/><path d=\"M2 12h20\"/>","search":"<path d=\"m21 21-4.34-4.34\"/><circle cx=\"11\" cy=\"11\" r=\"8\"/>","book-open":"<path d=\"M12 7v14\"/><path d=\"M3 18a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1h5a4 4 0 0 1 4 4 4 4 0 0 1 4-4h5a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1h-6a3 3 0 0 0-3 3 3 3 0 0 0-3-3z\"/>","lightbulb":"<path d=\"M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5\"/><path d=\"M9 18h6\"/><path d=\"M10 22h4\"/>","circle-check":"<circle cx=\"12\" cy=\"12\" r=\"10\"/><path d=\"m9 12 2 2 4-4\"/>","circle-x":"<circle cx=\"12\" cy=\"12\" r=\"10\"/><path d=\"m15 9-6 6\"/><path d=\"m9 9 6 6\"/>","triangle-alert":"<path d=\"m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3\"/><path d=\"M12 9v4\"/><path d=\"M12 17h.01\"/>","users":"<path d=\"M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2\"/><path d=\"M16 3.128a4 4 0 0 1 0 7.744\"/><path d=\"M22 21v-2a4 4 0 0 0-3-3.87\"/><circle cx=\"9\" cy=\"7\" r=\"4\"/>","user":"<path d=\"M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2\"/><circle cx=\"12\" cy=\"7\" r=\"4\"/>","file-text":"<path d=\"M6 22a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h8a2.4 2.4 0 0 1 1.704.706l3.588 3.588A2.4 2.4 0 0 1 20 8v12a2 2 0 0 1-2 2z\"/><path d=\"M14 2v5a1 1 0 0 0 1 1h5\"/><path d=\"M10 9H8\"/><path d=\"M16 13H8\"/><path d=\"M16 17H8\"/>","link":"<path d=\"M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71\"/><path d=\"M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71\"/>","settings":"<path d=\"M9.671 4.136a2.34 2.34 0 0 1 4.659 0 2.34 2.34 0 0 0 3.319 1.915 2.34 2.34 0 0 1 2.33 4.033 2.34 2.34 0 0 0 0 3.831 2.34 2.34 0 0 1-2.33 4.033 2.34 2.34 0 0 0-3.319 1.915 2.34 2.34 0 0 1-4.659 0 2.34 2.34 0 0 0-3.32-1.915 2.34 2.34 0 0 1-2.33-4.033 2.34 2.34 0 0 0 0-3.831A2.34 2.34 0 0 1 6.35 6.051a2.34 2.34 0 0 0 3.319-1.915\"/><circle cx=\"12\" cy=\"12\" r=\"3\"/>","sparkles":"<path d=\"M11.017 2.814a1 1 0 0 1 1.966 0l1.051 5.558a2 2 0 0 0 1.594 1.594l5.558 1.051a1 1 0 0 1 0 1.966l-5.558 1.051a2 2 0 0 0-1.594 1.594l-1.051 5.558a1 1 0 0 1-1.966 0l-1.051-5.558a2 2 0 0 0-1.594-1.594l-5.558-1.051a1 1 0 0 1 0-1.966l5.558-1.051a2 2 0 0 0 1.594-1.594z\"/><path d=\"M20 2v4\"/><path d=\"M22 4h-4\"/><circle cx=\"4\" cy=\"20\" r=\"2\"/>","target":"<circle cx=\"12\" cy=\"12\" r=\"10\"/><circle cx=\"12\" cy=\"12\" r=\"6\"/><circle cx=\"12\" cy=\"12\" r=\"2\"/>","trending-up":"<path d=\"M16 7h6v6\"/><path d=\"m22 7-8.5 8.5-5-5L2 17\"/>","trending-down":"<path d=\"M16 17h6v-6\"/><path d=\"m22 17-8.5-8.5-5 5L2 7\"/>","layers":"<path d=\"M12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83z\"/><path d=\"M2 12a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 12\"/><path d=\"M2 17a1 1 0 0 0 .58.91l8.6 3.91a2 2 0 0 0 1.65 0l8.58-3.9A1 1 0 0 0 22 17\"/>","puzzle":"<path d=\"M15.39 4.39a1 1 0 0 0 1.68-.474 2.5 2.5 0 1 1 3.014 3.015 1 1 0 0 0-.474 1.68l1.683 1.682a2.414 2.414 0 0 1 0 3.414L19.61 15.39a1 1 0 0 1-1.68-.474 2.5 2.5 0 1 0-3.014 3.015 1 1 0 0 1 .474 1.68l-1.683 1.682a2.414 2.414 0 0 1-3.414 0L8.61 19.61a1 1 0 0 0-1.68.474 2.5 2.5 0 1 1-3.014-3.015 1 1 0 0 0 .474-1.68l-1.683-1.682a2.414 2.414 0 0 1 0-3.414L4.39 8.61a1 1 0 0 1 1.68.474 2.5 2.5 0 1 0 3.014-3.015 1 1 0 0 1-.474-1.68l1.683-1.682a2.414 2.414 0 0 1 3.414 0z\"/>","bot":"<path d=\"M12 8V4H8\"/><rect width=\"16\" height=\"12\" x=\"4\" y=\"8\" rx=\"2\"/><path d=\"M2 14h2\"/><path d=\"M20 14h2\"/><path d=\"M15 13v2\"/><path d=\"M9 13v2\"/>","smartphone":"<rect width=\"14\" height=\"20\" x=\"5\" y=\"2\" rx=\"2\" ry=\"2\"/><path d=\"M12 18h.01\"/>","mail":"<path d=\"m22 7-8.991 5.727a2 2 0 0 1-2.009 0L2 7\"/><rect x=\"2\" y=\"4\" width=\"20\" height=\"16\" rx=\"2\"/>","calendar":"<path d=\"M8 2v4\"/><path d=\"M16 2v4\"/><rect width=\"18\" height=\"18\" x=\"3\" y=\"4\" rx=\"2\"/><path d=\"M3 10h18\"/>","key-round":"<path d=\"M2.586 17.414A2 2 0 0 0 2 18.828V21a1 1 0 0 0 1 1h3a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h1a1 1 0 0 0 1-1v-1a1 1 0 0 1 1-1h.172a2 2 0 0 0 1.414-.586l.814-.814a6.5 6.5 0 1 0-4-4z\"/><circle cx=\"16.5\" cy=\"7.5\" r=\".5\" fill=\"currentColor\"/>","gauge":"<path d=\"m12 14 4-4\"/><path d=\"M3.34 19a10 10 0 1 1 17.32 0\"/>","eye":"<path d=\"M2.062 12.348a1 1 0 0 1 0-.696 10.75 10.75 0 0 1 19.876 0 1 1 0 0 1 0 .696 10.75 10.75 0 0 1-19.876 0\"/><circle cx=\"12\" cy=\"12\" r=\"3\"/>","heart":"<path d=\"M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5\"/>","star":"<path d=\"M11.525 2.295a.53.53 0 0 1 .95 0l2.31 4.679a2.123 2.123 0 0 0 1.595 1.16l5.166.756a.53.53 0 0 1 .294.904l-3.736 3.638a2.123 2.123 0 0 0-.611 1.878l.882 5.14a.53.53 0 0 1-.771.56l-4.618-2.428a2.122 2.122 0 0 0-1.973 0L6.396 21.01a.53.53 0 0 1-.77-.56l.881-5.139a2.122 2.122 0 0 0-.611-1.879L2.16 9.795a.53.53 0 0 1 .294-.906l5.165-.755a2.122 2.122 0 0 0 1.597-1.16z\"/>","wallet":"<path d=\"M19 7V4a1 1 0 0 0-1-1H5a2 2 0 0 0 0 4h15a1 1 0 0 1 1 1v4h-3a2 2 0 0 0 0 4h3a1 1 0 0 0 1-1v-2a1 1 0 0 0-1-1\"/><path d=\"M3 5v14a2 2 0 0 0 2 2h15a1 1 0 0 0 1-1v-4\"/>","scale":"<path d=\"M12 3v18\"/><path d=\"m19 8 3 8a5 5 0 0 1-6 0zV7\"/><path d=\"M3 7h1a17 17 0 0 0 8-2 17 17 0 0 0 8 2h1\"/><path d=\"m5 8 3 8a5 5 0 0 1-6 0zV7\"/><path d=\"M7 21h10\"/>"};
/* concept keywords -> icon (EN + VI; other languages: use [icon: name] or the AI modes, which pick from the list) */
var IK=[['bot','agent|agents|bot|tác tử|trợ lý'],['brain','ai|a.i.|model|llm|neural|reason|think|trí tuệ|mô hình|suy luận'],['code','code|coding|program|developer|lập trình|mã nguồn'],['terminal','terminal|command|cli|shell|lệnh'],
['database','data|database|memory|dữ liệu|bộ nhớ'],['dollar-sign','price|cost|pay|cheap|expensive|\\$|giá|chi phí|tiền|rẻ|đắt'],['coins','token|tokens'],['clock','time|minute|second|hour|fast|slow|thời gian|phút|giây|giờ'],
['chart-column','chart|benchmark|score|percent|%|biểu đồ|điểm|phần trăm'],['message-square','chat|prompt|message|ask|question|trò chuyện|câu lệnh|hỏi'],['image','image|photo|picture|ảnh|hình'],['video','video|clip|film|phim'],
['mic','voice|speech|audio|podcast|giọng|âm thanh'],['globe','web|internet|world|global|language|thế giới|ngôn ngữ'],['search','search|find|google|tìm'],['book-open','learn|study|guide|read|học|hướng dẫn|đọc'],
['lightbulb','idea|tip|trick|secret|mẹo|ý tưởng|bí quyết'],['triangle-alert','risk|warning|danger|mistake|error|wrong|rủi ro|cảnh báo|lỗi|sai'],['lock','privacy|private|secure|security|password|riêng tư|bảo mật'],['shield','safe|safety|protect|an toàn|bảo vệ'],
['zap','instant|quick|speed|power|nhanh|tức thì'],['rocket','launch|start|release|new|ra mắt|bắt đầu|mới'],['users','team|people|users|community|nhóm|mọi người|người dùng'],['file-text','document|pdf|file|text|tài liệu|văn bản'],
['link','link|connect|api|liên kết|kết nối'],['settings','setting|config|setup|cài đặt|thiết lập'],['target','goal|focus|target|mục tiêu'],['trending-up','grow|growth|increase|more|up|tăng'],['trending-down','drop|decrease|less|down|giảm'],
['layers','context|window|layer|ngữ cảnh|lớp'],['puzzle','plugin|tool|tools|extension|công cụ'],['smartphone','phone|mobile|app|điện thoại|ứng dụng'],['mail','email|mail|thư'],['calendar','date|day|week|month|ngày|tuần|tháng'],
['key-round','key|keys|khóa'],['gauge','limit|quota|rate|giới hạn'],['eye','see|look|vision|watch|nhìn|thấy'],['heart','love|like|favorite|thích|yêu'],['star','best|top|star|tốt nhất'],['wallet','free|budget|save|miễn phí|tiết kiệm'],
['scale','compare|versus|vs|so sánh'],['circle-check','yes|correct|done|right|đúng|xong'],['circle-x','no|not|never|không bao giờ'],['cloud','cloud|server|online|đám mây|máy chủ'],['sparkles','magic|amazing|wow|tuyệt']];
var IKR=IK.map(function(p){return [p[0],new RegExp('(^|[^\\p{L}])('+p[1]+')(?=$|[^\\p{L}])','iu')]});
var FALLBACK=['sparkles','lightbulb','target','rocket','star','zap'];
function pickIcon(s,i){for(var j=0;j<IKR.length;j++)if(IKR[j][1].test(s))return IKR[j][0];return FALLBACK[i%FALLBACK.length]}
/* words per second (spoken); ja/th have no spaces: characters per second */
var RATE={en:2.7,vi:3.3,pt:2.6,es:2.8,fr:2.7,it:2.7,de:2.4,ru:2.3,id:2.5,tr:2.4,hi:2.6,ar:2.2,ko:2.4,ja:7.5,th:8};
var NOSP={ja:1,th:1};
function num(s){var m=String(s).replace(/[\s,](?=\d{3}\b)/g,'').match(/-?\d+(\.\d+)?/);return m?parseFloat(m[0]):NaN}
/* script markup -> blocks */
function parse(src){var lines=String(src||'').replace(/\r/g,'').split('\n'),blocks=[],cur=null,chap='',fresh=false,code=null;
 function nb(){if(!cur){cur={chap:chap,chapStart:fresh,text:[],vis:null,icon:null};fresh=false;blocks.push(cur)}return cur}
 for(var i=0;i<lines.length;i++){var l=lines[i],t=l.trim(),m;
  if(code){if(/^\[\/code\]$/i.test(t)){code=null;continue}code.lines.push(l.replace(/\t/g,'  '));continue}
  if(!t){cur=null;continue}
  if((m=t.match(/^#{1,3}\s+(.+)$/))){chap=m[1].trim();fresh=true;cur=null;continue}
  if((m=t.match(/^\[(icon|chart|stat|code|source)\s*:?\s*([^\]]*)\]$/i))){var k=m[1].toLowerCase(),a=m[2].trim(),b=nb();
   if(k==='icon')b.icon=a.toLowerCase();
   else if(k==='source')b.src=a;
   else if(k==='code'){b.vis={type:'code',lang:a||'code',lines:[]};code=b.vis}
   else if(k==='stat'){var p=a.split('|').map(function(x){return x.trim()});b.vis={type:'stat',value:p[0]||'',label:p[1]||'',source:p[2]||''}}
   else{var q=a.split('|').map(function(x){return x.trim()}),items=[];
    (q[0]||'').split(';').forEach(function(it){var e=it.lastIndexOf('=');if(e>0){var v=num(it.slice(e+1));if(isFinite(v))items.push({label:it.slice(0,e).trim(),value:v,raw:it.slice(e+1).trim()})}});
    b.vis={type:'chart',items:items,unit:q[1]||'',source:q[2]||''}}
   continue}
  nb().text.push(t)}
 return blocks.filter(function(b){return b.text.length||b.vis})}
function words(text,lang){text=String(text).replace(/\s+/g,' ').trim();if(!text)return [];
 if(NOSP[lang]&&W0.Intl&&Intl.Segmenter){var out=[],buf='';
  Array.from(new Intl.Segmenter(lang,{granularity:'word'}).segment(text)).forEach(function(s){var g=s.segment;if(!g.trim()){if(buf){out.push(buf);buf=''}return}
   if(!s.isWordLike){buf+=g;if(/[。！？、，.!?,]/.test(g)){out.push(buf);buf=''}return}
   if(buf.length>=3){out.push(buf);buf=''}buf+=g});if(buf)out.push(buf);return out}
 return text.split(' ')}
function wdur(w,lang){var r=RATE[lang]||2.6,d,len=w.replace(/[^\p{L}\p{N}]/gu,'').length;
 if(NOSP[lang])d=Math.max(1,len)/r;else{d=(0.55+0.45*Math.min(3,len/5))/r;var dg=(w.match(/\d/g)||[]).length;if(dg)d*=1+Math.min(2,dg/4)}
 if(/[.!?。！？…]["'”»)]*$/.test(w))d+=0.38;else if(/[,;:、，—–]["'”»)]*$/.test(w))d+=0.2;return d}
function sentences(text,lang){text=String(text).replace(/\s+/g,' ').trim();if(!text)return [];
 if(NOSP[lang])return (text.match(/[^。！？!?]+(?:[。！？!?]+[」』”)]*|$)/g)||[]).map(function(s){return s.trim()}).filter(Boolean);
 var out=[],cur=[];text.split(' ').forEach(function(w){cur.push(w);if(/[.!?…]+["'”»)]*$/.test(w)&&!/^(e\.g|i\.e|vs|etc|Mr|Dr|St)\.$/i.test(w)){out.push(cur.join(' '));cur=[]}});if(cur.length)out.push(cur.join(' '));return out}
var MAXS=7,HARD=8,BEAT=2.5,LEAD=0.3,TAIL=0.8;
/* cues: <= 2 lines, break on meaning (punctuation) and width; never across scenes */
function cues(ws,lang,measure,maxW){var sp=NOSP[lang]?'':' ',out=[],PU=/[,;:、，—–]["'”»)]*$/;
 function W(a){return measure(a.map(function(x){return x.w}).join(sp))}
 function two(a){if(W(a)<=maxW)return [a];var best=null,bs=1e9;for(var i=1;i<a.length;i++){var l1=a.slice(0,i),l2=a.slice(i),w1=W(l1),w2=W(l2);if(w1>maxW||w2>maxW)continue;
  var sc=Math.abs(w1-w2)/maxW-(PU.test(a[i-1].w)?0.7:0);if(sc<bs){bs=sc;best=[l1,l2]}}return best}
 function chunk(a){if(!a.length)return;var t=a.length>1?two(a):[a];if(t){out.push({lines:t,t0:a[0].t0,t1:a[a.length-1].t1});return}
  var b=-1,bd=1e9;for(var i=1;i<a.length-1;i++)if(PU.test(a[i].w)&&two(a.slice(0,i+1))){var d=Math.abs(i+1-a.length/2);if(d<bd){bd=d;b=i}}
  if(b<0){var k=a.length-1;while(k>1&&!two(a.slice(0,k)))k--;b=Math.max(0,Math.min(k,a.length-3)-1);if(a.length-b-1>a.length/2&&k>2)b=Math.max(0,Math.ceil(a.length/2)-1);if(!two(a.slice(0,b+1)))b=k-1}
  chunk(a.slice(0,b+1));chunk(a.slice(b+1))}
 var c=[];ws.forEach(function(w){c.push(w);if(/[.!?。！？]["'”»)]*$/.test(w.w)){chunk(c);c=[]}});chunk(c);return out}
function score(w,first){var s=String(w).replace(/[^\p{L}\p{N}%$]/gu,'');return s.length+(/\d/.test(s)?6:0)+(!first&&/^\p{Lu}/u.test(s)?3:0)+(/[%$]/.test(s)?4:0)-(STOP.test(s)?9:0)}
var STOP=/^(the|and|but|this|that|with|from|your|what|here|there|then|they|them|have|will|just|into|about|hãy|của|những|nhưng|được|trong|không|này|rồi|mới|cũng|với|cho|một)$/i;
/* auto visuals: numbers with a unit in a block become a bar chart (2+ with the same unit) or a stat (one %, x or currency) */
var CD={vi:1,pt:1,es:1,fr:1,it:1,de:1,ru:1,id:1,tr:1};
function locNum(raw,lang){var s=String(raw).replace(/[^\d.,\-]/g,'');if(CD[lang])s=s.replace(/\.(?=\d{3}(\D|$))/g,'').replace(',','.');else s=s.replace(/,(?=\d{3}(\D|$))/g,'');return parseFloat(s)}
var NRX=/([$€£¥₫]\s?)?(\d[\d.,]*\d|\d)(\s?(?:%|x|×|ms|GB|MB|TB|tokens?|USD|đ|k|K|M|B)(?![\p{L}\p{N}]))?/gu;
function autoVis(text,lang){var items=[],m;text=String(text);NRX.lastIndex=0;
 while((m=NRX.exec(text))){var cur=m[1]?m[1].trim():'',u=(m[3]||'').trim(),v=locNum(m[2],lang);if((!cur&&!u)||!isFinite(v))continue;
  var before=text.slice(0,m.index).split(/[.,;:!?。、，()\n\d]/).pop().trim(),lab=NOSP[lang]?before.slice(-10):before.split(/\s+/).slice(-3).join(' ');
  items.push({label:lab.replace(/^[\s\-–—:"'“]+|[\s\-–—:"'”]+$/g,''),value:v,raw:m[0].trim(),unit:cur||u.toLowerCase()})}
 var by={},best=null;items.forEach(function(it){(by[it.unit]=by[it.unit]||[]).push(it)});for(var k in by)if(!best||by[k].length>best.length)best=by[k];
 if(best&&best.length>=2){var it=best.filter(function(x){return x.label}).slice(0,5);if(it.length>=2)return {type:'chart',items:it.map(function(x){return {label:x.label,value:x.value,raw:x.raw}}),unit:'',source:'',auto:1}}
 if(items.length===1&&/%|x|×|[$€£¥₫]/.test(items[0].raw))return {type:'stat',value:items[0].raw,label:items[0].label,source:'',auto:1};
 return null}
function plan(src,o){o=o||{};var lang=o.lang||'en',sp=Math.max(0.5,o.speed||1),blocks=parse(src),scenes=[],idx=0;
 blocks.forEach(function(b){if(!b.vis&&o.autoVis!==false&&b.text.length)b.vis=autoVis(b.text.join(' '),lang);if(b.vis&&b.src&&!b.vis.source&&(b.vis.type==='chart'||b.vis.type==='stat'))b.vis.source=b.src});
 blocks.forEach(function(b,bi){var sent=[];sentences(b.text.join(' '),lang).forEach(function(s){var ws=words(s,lang),d=ws.reduce(function(a,w){return a+wdur(w,lang)},0)/sp;
   if(d>HARD){var parts=Math.ceil(d/MAXS),per=Math.ceil(ws.length/parts);for(var k=0;k<ws.length;k+=per)sent.push(ws.slice(k,k+per))}else sent.push(ws)});
  if(!sent.length)sent.push([]);
  var cur=[],cd=0;function flush(){scenes.push({block:bi,ws:cur,i:idx++});cur=[];cd=0}
  sent.forEach(function(ws){var d=ws.reduce(function(a,w){return a+wdur(w,lang)},0)/sp;if(cur.length&&cd+d>MAXS)flush();cur=cur.concat(ws);cd+=d});flush()});
 /* timing */
 var t=LEAD;scenes.forEach(function(s){var b=blocks[s.block];s.start=t;
  var fst=true;s.words=s.ws.map(function(w){var d=wdur(w,lang)/sp,o2={w:w,t0:t,t1:t+d,f:fst};fst=/[.!?。！？]$/.test(w);t+=d;return o2});
  if(!s.words.length)t+=b.vis&&b.vis.type==='code'?Math.min(6,2+b.vis.lines.length*0.4):2.5;
  s.end=t});
 var speechEnd=t;
 /* measured per-scene durations (browser voice calibration) */
 if(o.measured&&o.measured.length===scenes.length){t=LEAD;scenes.forEach(function(s,i){var d0=s.end-s.start,d1=Math.max(0.6,o.measured[i]),f=d1/d0,st=s.start;s.start=t;
   var wt=o.wordTimes&&o.wordTimes[i];if(wt&&wt.length===s.words.length)s.words.forEach(function(w,k){w.t0=t+Math.min(d1,wt[k][0]);w.t1=t+Math.min(d1,Math.max(wt[k][0]+0.02,wt[k][1]))});
   else s.words.forEach(function(w){w.t0=t+(w.t0-st)*f;w.t1=t+(w.t1-st)*f});t+=d1;s.end=t});speechEnd=t}
 /* fit to uploaded audio: scale everything (estimated karaoke) */
 if(o.audioDur>1){var f=(o.audioDur-LEAD-0.1)/(speechEnd-LEAD);if(f>0)scenes.forEach(function(s){function m(x){return LEAD+(x-LEAD)*f}s.start=m(s.start);s.end=m(s.end);s.words.forEach(function(w){w.t0=m(w.t0);w.t1=m(w.t1)})});speechEnd=o.audioDur}
 scenes.forEach(function(s,i){if(i)s.start=scenes[i-1].end});
 /* a voice-over or measured voice can stretch scenes: re-cut anything over 8 s at word boundaries (hard cut every <= 8 s) */
 for(var si=0;si<scenes.length;si++){var sc=scenes[si],D0=sc.end-sc.start;if(D0>HARD&&sc.words.length>1){var parts=Math.ceil(D0/MAXS),tgt=sc.start+D0/parts,k2=1;
   for(var q=1;q<sc.words.length;q++)if(Math.abs(sc.words[q].t0-tgt)<Math.abs(sc.words[k2].t0-tgt))k2=q;
   var nb={block:sc.block,ws:sc.ws.slice(k2),words:sc.words.slice(k2),start:sc.words[k2].t0,end:sc.end};sc.ws=sc.ws.slice(0,k2);sc.words=sc.words.slice(0,k2);sc.end=nb.start;scenes.splice(si+1,0,nb);si--}}
 scenes.forEach(function(s,i){s.i=i});
 var total=speechEnd+TAIL;scenes.length&&(scenes[scenes.length-1].end=total);
 /* beats: one per <= 2.5 s window, locked to the strongest spoken keyword in the window; no gap > 3 s */
 scenes.forEach(function(s){var D=s.end-s.start,n=Math.max(1,Math.ceil(D/BEAT)),bs=[{t:s.start,w:''}];
  for(var k=1;k<n;k++){var a=s.start+k*D/n,b=s.start+(k+1)*D/n,best=null;s.words.forEach(function(w){if(!w.used&&w.t0>=a-0.4&&w.t0<b&&w.t0>s.start+0.3&&score(w.w,w.f)>3&&(!best||score(w.w,w.f)>score(best.w,best.f)))best=w});if(best)best.used=1;bs.push(best?{t:best.t0,w:phrase(s.words,best,lang)}:{t:a,w:''})}
  bs.sort(function(x,y){return x.t-y.t});
  for(var j=1;j<=bs.length;j++){var prev=bs[j-1].t,nx=j<bs.length?bs[j].t:s.end;if(nx-prev>3){bs.splice(j,0,{t:prev+(nx-prev)/2,w:''});j--}}
  if(!bs.some(function(x){return x.w})){var top=s.words.slice().sort(function(x,y){return score(y.w,y.f)-score(x.w,x.f)})[0];if(top)bs[0].w=phrase(s.words,top,lang)}
  s.beats=bs});
 /* keywords for chips: the beat words, else top words */
 scenes.forEach(function(s){var seen={};s.kw=s.beats.map(function(b){return {t:b.t,w:clean(b.w)}}).filter(function(x){if(!x.w||seen[x.w.toLowerCase()])return false;seen[x.w.toLowerCase()]=1;return true});
  if(!s.kw.length){var top=s.words.slice().sort(function(x,y){return score(y.w,y.f)-score(x.w,x.f)})[0];if(top)s.kw=[{t:s.start,w:clean(phrase(s.words,top,lang))}]}});
 /* block visuals reveal on the beats of their scenes */
 blocks.forEach(function(b,bi){var sc=scenes.filter(function(s){return s.block===bi});b.scenes=sc;b.start=sc.length?sc[0].start:0;b.end=sc.length?sc[sc.length-1].end:0;
  var B=[];sc.forEach(function(s){s.beats.forEach(function(x){B.push(x.t)})});if(!B.length)B=[b.start];
  b.icon=IC[b.icon]?b.icon:pickIcon(b.text.join(' ')+' '+(b.chap||''),bi);
  var n=b.vis?(b.vis.type==='chart'?b.vis.items.length:b.vis.type==='code'?b.vis.lines.length:2):0;
  b.reveal=[];for(var i=0;i<n;i++)b.reveal.push(n<=B.length?B[i]:B[Math.floor(i*B.length/n)])});
 var maxGap=0,nb=0;scenes.forEach(function(s){nb+=s.beats.length;s.beats.forEach(function(x,i){var nx=i+1<s.beats.length?s.beats[i+1].t:s.end;maxGap=Math.max(maxGap,nx-x.t)})});
 return {lang:lang,blocks:blocks,scenes:scenes,total:total,speech:speechEnd,beats:nb,maxGap:maxGap}}
/* Vietnamese words are single syllables: show the keyword with its neighbour ("máy chủ", not "chủ") */
var VIC=' mô hình trình duyệt máy chủ ngữ cảnh dữ liệu trí tuệ nhân tạo kịch bản câu lệnh giọng đọc chi phí miễn phí bảo mật tốc độ hình ảnh ứng dụng lập trình công cụ tài liệu phụ đề mục tiêu tiết kiệm so sánh thông tin người dùng hóa đơn đầu vào đầu ra giới hạn ngôn ngữ tác tử trợ lý quyền riêng tư an toàn rủi ro sai lầm bí quyết ý tưởng nhanh chóng mã nguồn biểu đồ con số thời gian hướng dẫn ';
function phrase(ws,w,lang){if(lang!=='vi'||/[\dA-Z\-]/.test(w.w))return w.w;var i=ws.indexOf(w),c=clean(w.w).toLowerCase(),n=ws[i+1],p=ws[i-1];
 if(n&&VIC.indexOf(' '+c+' '+clean(n.w).toLowerCase()+' ')>=0)return w.w.replace(/[,;:]$/,'')+' '+n.w;
 if(p&&VIC.indexOf(' '+clean(p.w).toLowerCase()+' '+c+' ')>=0)return p.w+' '+w.w;return w.w}
function clean(w){return String(w||'').replace(/^[^\p{L}\p{N}$]+|[^\p{L}\p{N}%]+$/gu,'')}
function fmtT(s,ms){s=Math.max(0,s);var h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=Math.floor(s%60),f=Math.round((s-Math.floor(s))*1000);if(f===1000){f=0;x++}
 function p(n,l){return String(n).padStart(l||2,'0')}return ms?p(h)+':'+p(m)+':'+p(x)+','+p(f,3):m+':'+p(x)}
function srt(cs,lang){var sp=NOSP[lang]?'':' ';return cs.map(function(c,i){return (i+1)+'\n'+fmtT(c.t0,1)+' --> '+fmtT(c.t1,1)+'\n'+c.lines.map(function(l){return l.map(function(w){return w.w}).join(sp)}).join('\n')}).join('\n\n')+'\n'}
function checks(P,o){var r=[],cs=P.scenes,long=cs.filter(function(s){return s.end-s.start>HARD+0.01}).length,
 noSrc=P.blocks.filter(function(b){return b.vis&&(b.vis.type==='chart'||b.vis.type==='stat')&&!b.vis.source}).length,
 nw=cs.reduce(function(a,s){return a+s.words.length},0),wps=P.speech>LEAD?nw/(P.speech-LEAD):0,rate=RATE[P.lang]||2.6;
 r.push(['ok','c_motion']);
 r.push([P.maxGap<=3.01?'ok':'warn','c_beat',{g:P.maxGap.toFixed(1)}]);
 r.push([long?'warn':'ok',long?'c_long':'c_cut',{n:long}]);
 if(noSrc)r.push(['warn','c_src',{n:noSrc}]);
 if(!NOSP[P.lang]&&wps>rate*1.25)r.push(['warn','c_fast',{w:wps.toFixed(1)}]);
 if(o&&o.target&&Math.abs(P.total-o.target)>o.target*0.35)r.push(['warn','c_len',{a:Math.round(P.total),b:o.target}]);
 r.push(['ok','c_text']);r.push(['ok','c_safe']);r.push(['ok','c_audio']);
 return r}
function fromJSON(j){/* AI JSON -> script markup the user can edit */
 if(typeof j==='string'){var m=j.match(/\{[\s\S]*\}/);j=JSON.parse(m?m[0]:j)}
 var out=[],last='';(j.scenes||[]).forEach(function(s){var v=s.visual||{},b=[];
  if(s.chapter&&s.chapter!==last){out.push('# '+String(s.chapter).trim());last=s.chapter}
  if(v.type==='chart'&&v.items&&v.items.length)b.push('[chart: '+v.items.map(function(it){return String(it.label).replace(/[;=|\]]/g,' ')+'='+it.value}).join('; ')+' | '+(v.unit||'')+' | '+(v.source||'')+']');
  else if(v.type==='stat'&&v.value!=null)b.push('[stat: '+v.value+' | '+(v.label||'')+' | '+(v.source||'')+']');
  else if(v.type==='code'&&v.code){b.push('[code: '+(v.lang||'code')+']');b=b.concat(String(v.code).split('\n').slice(0,14));b.push('[/code]')}
  if(v.icon&&IC[v.icon])b.push('[icon: '+v.icon+']');
  if(s.text)b.push(String(s.text).trim());out.push(b.join('\n'))});
 if(j.title&&out.length&&out[0].indexOf('# ')!==0)out.unshift('# '+j.title);
 return out.join('\n\n')}
function aiPrompt(topic,langName,secs){var n=Math.round(secs*2.5);return ['You write narration scripts for short explainer videos (vertical, '+secs+' seconds, about '+n+' spoken words in total).',
 'Topic: '+topic,'Language of every text field: '+langName+'.',
 'Rules: plain spoken sentences, a hook in the first sentence, one idea per scene, 1-2 short sentences per scene, end with a one-line recap. No hashtags, no emojis, exact official spelling of product names.',
 'Visuals: per scene choose one of: {"type":"icon","icon":"<one of: '+Object.keys(IC).join(', ')+'>"}, {"type":"chart","items":[{"label":"…","value":12}],"unit":"…","source":"official URL"}, {"type":"stat","value":"73%","label":"…","source":"official URL"}, {"type":"code","lang":"bash","code":"max 8 short lines"}.',
 'Use chart or stat ONLY with real numbers you can source to an official page (give the URL); otherwise use an icon. Never invent numbers.',
 'Reply with JSON only: {"title":"…","scenes":[{"chapter":"optional short chapter name","text":"narration","visual":{…}}]}'].join('\n')}
/* ---- wave A core: Gemini TTS request/response, audio helpers, cost, QC score (pure; tests/test_muse_video.cjs) ---- */
var TTS_URL='https://generativelanguage.googleapis.com/v1beta/interactions',SR=24000;
/* prices live in data/tts-prices.json (date + source there); a visitor's own values (AppKit.ov) win */
var PRICE={},EL={},DAY=null;
function setPrices(d){var k;DAY=d;PRICE.verified=d.gemini.verified;PRICE.src=d.gemini.src;PRICE.switch=d.gemini.switch;for(k in d.gemini.models)PRICE[k]=d.gemini.models[k];EL.verified=d.elevenlabs.verified;EL.src=d.elevenlabs.src;for(k in d.elevenlabs.models)EL[k]=d.elevenlabs.models[k]}
try{setPrices(JSON.parse(document.getElementById('data-tts-prices').textContent))}catch(e){}
function own(id){var A=typeof window!=='undefined'&&window.AppKit;return A&&A.ov&&A.ov.get(id)||{}}
var VOICES=['Zephyr','Puck','Charon','Kore','Fenrir','Leda','Orus','Aoede','Callirrhoe','Autonoe','Enceladus','Iapetus','Umbriel','Algieba','Despina','Erinome','Algenib','Rasalgethi','Laomedeia','Achernar','Alnilam','Schedar','Gacrux','Pulcherrima','Achird','Zubenelgenubi','Vindemiatrix','Sadachbia','Sadaltager','Sulafat'];
function ttsBody(text,model,voice,style){var c={type:'text',text:String(text)};if(style)c.annotations=[{type:'speech_metadata',style:String(style).slice(0,160)}];
 return {model:model||'gemini-3.8-flash-tts',input:[{type:'user_input',content:[c]}],response_format:{type:'audio',mime_type:'audio/l16',sample_rate:SR},generation_config:{speech_config:[{voice:voice||'Kore'}]}}}
function ttsAudio(j){/* last audio block of the model output (REST: steps[].content[].data) */
 var d=null;(j&&j.steps||[]).forEach(function(s){(s.content||[]).forEach(function(c){if(c&&c.type==='audio'&&c.data)d=c.data})});
 if(!d&&j&&j.output_audio&&j.output_audio.data)d=j.output_audio.data;return d}
function b64bytes(b){if(typeof atob==='function'){var s=atob(b),u=new Uint8Array(s.length);for(var i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u}return new Uint8Array(Buffer.from(b,'base64'))}
function pcm16(bytes){/* 16-bit signed little-endian PCM -> Float32 (skips a RIFF header if one is present) */
 var o=0;if(bytes.length>44&&bytes[0]===82&&bytes[1]===73&&bytes[2]===70&&bytes[3]===70){o=12;while(o+8<=bytes.length){var id=String.fromCharCode(bytes[o],bytes[o+1],bytes[o+2],bytes[o+3]),sz=bytes[o+4]|bytes[o+5]<<8|bytes[o+6]<<16|bytes[o+7]<<24;if(id==='data'){o+=8;break}o+=8+sz}}
 var n=Math.floor((bytes.length-o)/2),f=new Float32Array(n);for(var i=0;i<n;i++){var v=bytes[o+2*i]|bytes[o+2*i+1]<<8;if(v>=32768)v-=65536;f[i]=v/32768}return f}
function trimSil(f,sr,th,pad){th=th||0.012;pad=Math.round((pad==null?0.06:pad)*(sr||SR));var a=0,b=f.length-1;while(a<f.length&&Math.abs(f[a])<th)a++;while(b>a&&Math.abs(f[b])<th)b--;
 if(a>=b)return new Float32Array(0);return f.subarray(Math.max(0,a-pad),Math.min(f.length,b+1+pad))}
function level(f){/* RMS of the voiced 50 ms frames + peak, in dBFS */
 var fr=Math.round(SR*0.05),sum=0,n=0,pk=0;for(var i=0;i+fr<=f.length;i+=fr){var e=0;for(var j=i;j<i+fr;j++){var v=f[j];e+=v*v;var a=v<0?-v:v;if(a>pk)pk=a}e/=fr;if(e>1e-5){sum+=e;n++}}
 function db(x){return x>0?20*Math.log10(x):-99}return {rms:n?db(Math.sqrt(sum/n)):-99,peak:db(pk)}}
function normalize(f,target,ceil){/* gain to target RMS (default -16 dBFS), never above the peak ceiling (default -1 dBFS) */
 var L=level(f);if(L.rms<=-90)return f;var g=Math.pow(10,((target==null?-16:target)-L.rms)/20),pc=Math.pow(10,(ceil==null?-1:ceil)/20),pk=Math.pow(10,L.peak/20);if(pk*g>pc)g=pc/pk;
 var o=new Float32Array(f.length);for(var i=0;i<f.length;i++)o[i]=f[i]*g;return o}
function wav(f,sr){sr=sr||SR;var n=f.length,b=new ArrayBuffer(44+n*2),v=new DataView(b);function s(o,t){for(var i=0;i<t.length;i++)v.setUint8(o+i,t.charCodeAt(i))}
 s(0,'RIFF');v.setUint32(4,36+n*2,true);s(8,'WAVE');s(12,'fmt ');v.setUint32(16,16,true);v.setUint16(20,1,true);v.setUint16(22,1,true);v.setUint32(24,sr,true);v.setUint32(28,sr*2,true);v.setUint16(32,2,true);v.setUint16(34,16,true);s(36,'data');v.setUint32(40,n*2,true);
 for(var i=0;i<n;i++){var x=Math.max(-1,Math.min(1,f[i]));v.setInt16(44+i*2,x<0?x*32768:x*32767,true)}return b}
function mixClips(clips,gap,sr){/* clips[i] = Float32Array for scene i, placed back to back after LEAD; returns {f, measured} */
 sr=sr||SR;gap=gap==null?0.12:gap;var measured=clips.map(function(c){return Math.max(0.6,c.length/sr+gap)}),tot=LEAD+measured.reduce(function(a,b){return a+b},0)+TAIL,f=new Float32Array(Math.ceil(tot*sr)),t=LEAD;
 clips.forEach(function(c,i){f.set(c,Math.round(t*sr));t+=measured[i]});return {f:f,measured:measured,speech:t}}
function priceOf(model,date){var p=PRICE[model];if(!p)return null;var b=(date||new Date().toISOString().slice(0,10))>=PRICE.switch?p[1]:p[0],o=own(model);return [o.in!=null?o.in:b[0],o.out!=null?o.out:b[1]]}
function ttsCost(chars,secs,model,date){var p=priceOf(model,date);if(!p)return null;return (chars/4+40)*p[0]/1e6+secs*25*p[1]/1e6}
function genCost(model,date){var p=priceOf(model||'gemini-3.8-flash',date);return p?(1200*p[0]+2500*p[1])/1e6:null}
function hex(c){var m=/^#?([0-9a-f]{6})$/i.exec(c);return m?[parseInt(m[1].slice(0,2),16),parseInt(m[1].slice(2,4),16),parseInt(m[1].slice(4),16)]:c}
function mixc(a,b,al){a=hex(a);b=hex(b);return [0,1,2].map(function(i){return a[i]*al+b[i]*(1-al)})}
function lum(c){c=hex(c);return c.map(function(v){v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)}).reduce(function(s,v,i){return s+v*[0.2126,0.7152,0.0722][i]},0)}
function contrast(a,b){var x=lum(a),y=lum(b);return (Math.max(x,y)+0.05)/(Math.min(x,y)+0.05)}
function capContrast(){/* worst case: not-yet-spoken word (text at 55 %) on the caption pill (72 % near-black) over the lightest background */
 var pill=mixc([5,8,16],'#16213a',0.72),dim=mixc('#e8edf8',pill,0.55);return contrast(dim,pill)}
/* ElevenLabs: text-to-speech with timestamps (elevenlabs.io/docs/api-reference/text-to-speech/convert-with-timestamps, checked 2026-12-03) */
function isEL(m){return /^eleven_/.test(m||'')}
function elBody(text,model,lang){var b={text:String(text),model_id:model||'eleven_flash_v2_5'};if(lang&&/^[a-z]{2}$/.test(lang))b.language_code=lang;return b}
function elPath(voice){return '/v1/text-to-speech/'+encodeURIComponent(voice)+'/with-timestamps?output_format=pcm_'+SR}
function elCost(chars,model){var r=EL[model],o=own(model);if(r!=null&&o.k!=null)r=o.k;return r==null?null:chars/1000*r}
/* per-word [t0,t1] in seconds from clip start, from the character alignment */
function wordSpans(ws,sp,al){if(!al||!al.characters||!al.character_start_times_seconds||!ws.length)return null;var txt=ws.join(sp),ch=al.characters,S=al.character_start_times_seconds,E=al.character_end_times_seconds||S,n=ch.length;if(!n)return null;
 var same=ch.join('')===txt,out=[],p=0;function mp(i){return same?i:Math.min(n-1,Math.round(i*n/Math.max(1,txt.length)))}
 ws.forEach(function(w){var a=mp(p),b=mp(p+w.length-1);out.push([S[a],Math.max(S[a]+0.02,E[b])]);p+=w.length+sp.length});return out}
function trimHead(f,sr,th,pad){th=th||0.012;var a=0;while(a<f.length&&Math.abs(f[a])<th)a++;return Math.max(0,a-Math.round((pad==null?0.06:pad)*(sr||SR)))/(sr||SR)}
function qc(P,o){o=o||{};var rows=[],cs=P.scenes,long=cs.filter(function(s){return s.end-s.start>HARD+0.01}).length,
 noSrc=P.blocks.filter(function(b){return b.vis&&(b.vis.type==='chart'||b.vis.type==='stat')&&!b.vis.source}).length,cr=capContrast();
 function add(ok,w,key,p,part){rows.push({ok:ok,w:w,got:part!=null?part:(ok?w:0),key:key,p:p||{}})}
 add(P.maxGap<=3.01,20,'q_pace',{g:Math.round(P.maxGap*10)/10},P.maxGap<=3.01?20:Math.max(0,Math.round(20-(P.maxGap-3)*10)));
 add(!long,15,'q_cut',{n:long},long?Math.max(0,15-long*5):15);
 var sync=o.timing||'estimated',sm=sync==='words'||sync==='measured';add(sm,15,sync==='words'?'q_sync_w':sync==='measured'?'q_sync_m':sync==='fit'?'q_sync_f':'q_sync_e',{},sm?15:sync==='fit'?10:5);
 add(!!o.voice,15,o.voice?'q_voice':'q_novoice',{});
 add(true,10,'q_text',{});
 add(cr>=4.5,10,'q_contrast',{r:Math.round(cr*10)/10});
 if(o.loud){var okL=o.loud.rms>=-20&&o.loud.rms<=-14&&o.loud.peak<=-0.9;add(okL,10,okL?'q_loud':'q_loud_bad',{l:Math.round(o.loud.rms*10)/10,p:Math.round(o.loud.peak*10)/10})}
 add(!noSrc,5,noSrc?'q_nosrc':'q_src',{n:noSrc});
 var max=rows.reduce(function(a,r){return a+r.w},0),got=rows.reduce(function(a,r){return a+r.got},0);
 return {score:Math.round(got/max*100),rows:rows}}
W0.SVS={setPrices:setPrices,autoVis:autoVis,locNum:locNum,elBody:elBody,elPath:elPath,elCost:elCost,wordSpans:wordSpans,trimHead:trimHead,isEL:isEL,EL:EL,ttsBody:ttsBody,ttsAudio:ttsAudio,pcm16:pcm16,b64bytes:b64bytes,trimSil:trimSil,level:level,normalize:normalize,wav:wav,mixClips:mixClips,priceOf:priceOf,ttsCost:ttsCost,genCost:genCost,contrast:contrast,capContrast:capContrast,qc:qc,PRICE:PRICE,VOICES:VOICES,LEAD:LEAD,TAIL:TAIL,parse:parse,plan:plan,cues:cues,srt:srt,checks:checks,fromJSON:fromJSON,aiPrompt:aiPrompt,words:words,pickIcon:pickIcon,fmtT:fmtT,IC:IC,RATE:RATE};
if(!document.getElementById('svs')||!K)return;

/* ================= UI ================= */
var $=K.$,T=K.t,L=K.lang;
var el={};['topic','vlang','len','gmodel','genMsg','script','qual','speed','speedV','voice','audio','audInfo','caps','autoc','mark','kDur','kSc','kBeat','kGap','chk','scenes','tl','cv','bPlay','seek','tNow','rbox','rprog','rmsg','dl','paste'].forEach(function(k){el[k]=document.getElementById(k)});
var LS=function(k,v){try{if(v===undefined)return localStorage.getItem('apps:svs:'+k);if(v===null)localStorage.removeItem('apps:svs:'+k);else localStorage.setItem('apps:svs:'+k,v)}catch(e){return null}};
var LANGS=Object.keys(RATE);var DN=null;try{DN=new Intl.DisplayNames([L],{type:'language'})}catch(e){}
el.vlang.innerHTML=LANGS.map(function(l){return '<option value="'+l+'">'+(DN?DN.of(l):l)+' ('+l+')</option>'}).join('');
var st=K.state.get(),asp=st.a==='h'?'h':'v',mode='tpl',P=null,CUES=[],audioBuf=null,audioURL=null,measured=null,mKey='';
el.vlang.value=RATE[st.l]?st.l:(RATE[L]?L:'en');if(st.n)el.len.value=st.n;if(st.q)el.qual.value=st.q;else if(innerWidth<700)el.qual.value='720';if(st.s)el.speed.value=st.s;if(st.c==='0')el.caps.checked=false;if(st.v==='0')el.autoc.checked=false;if(st.w==='0')el.mark.checked=false;if(st.t)el.topic.value=st.t;
/* one draft per page language: a draft typed on /vi/ must never show up on the English page */
var DK='script:'+L;(function(){var o=LS('script');if(!o||LS(DK))return;/* older single draft: adopt it only on a page whose writing system it matches */
 var vi=/[ạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹơư]/i.test(o),own={ru:/[\u0400-\u04ff]/,ar:/[\u0600-\u06ff]/,hi:/[\u0900-\u097f]/,th:/[\u0e00-\u0e7f]/,ja:/[\u3040-\u30ff]/,ko:/[\uac00-\ud7af]/}[L];
 if(L==='vi'?vi:own?own.test(o):L==='en'&&!vi&&!/[^\u0000-\u024f\u2000-\u2bff]/.test(o)){LS(DK,o);LS('script',null)}})();
el.script.value=LS(DK)||T('ex_script');
LS('key',null);LS('ok',null);/* keys now live only in the shared AI connections store */
var bGen=$('#bGen');function gate(){bGen.disabled=!keyOk()}gate();var gm=LS('model');if(gm)el.gmodel.value=gm;
/* ---- modes ---- */
function setMode(m){mode=m;K.$$('[data-mode]').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-mode')===m))});K.$$('[data-pane]').forEach(function(p){p.hidden=p.getAttribute('data-pane')!==m})}
document.addEventListener('click',function(e){var b=e.target.closest('[data-mode]');if(b)setMode(b.getAttribute('data-mode'));var a=e.target.closest('[data-asp]');if(a){asp=a.getAttribute('data-asp');K.$$('[data-asp]').forEach(function(x){x.setAttribute('aria-pressed',String(x===a))});rebuild()}});
function msg(s,bad){el.genMsg.textContent=s;el.genMsg.style.color=bad?'var(--bad)':''}
function topic(){return el.topic.value.trim()}
function langName(){try{return new Intl.DisplayNames(['en'],{type:'language'}).of(el.vlang.value)}catch(e){return el.vlang.value}}
/* "How to ..." topics do not fit the noun slots: swap the three sentences that use {topic} (the title keeps it) */
var HOWTO=/^(how (to|do|can) |cách |làm (sao|thế nào) |cómo |como |comment |wie (man )?|come (si )?|как |cara |bagaimana |كيف|วิธี|कैसे )|(する方法|のやり方|하는 (방법|법)|कैसे (करें|बनाएं|बनाएँ)|nasıl [^ ]+)[?？]?$/i;
function fillTpl(tp){var s=T('tpl');if(HOWTO.test(tp)){var alt=T('tpl_how').split('\n');s=s.split('\n').map(function(l){return l.charAt(0)!=='#'&&l.indexOf('{topic}')>-1&&alt.length?alt.shift():l}).join('\n')}return s.split('{topic}').join(tp)}
$('#bTpl').addEventListener('click',function(){var tp=topic()||T('ph_topic');el.script.value=fillTpl(tp);msg(T('m_tpl_done'));rebuild()});
$('#bEx').addEventListener('click',function(){el.script.value=T('ex_script');rebuild()});
$('#bPrompt').addEventListener('click',function(){if(!topic()){msg(T('e_topic'),1);el.topic.focus();return}K.copy(aiPrompt(topic(),langName(),+el.len.value),this);msg(T('m_copied'))});
$('#bPaste').addEventListener('click',function(){try{el.script.value=fromJSON(el.paste.value);msg(T('m_json_ok'));rebuild()}catch(e){msg(T('e_json'),1)}});
$('#bGen').addEventListener('click',function(){var model=el.gmodel.value.trim().replace(/[^a-z0-9.\-]/gi,'')||'gemini-3.8-flash',btn=this;
 if(!keyOk()){msg(T('e_needkey',{k:T('b_keys')}),1);K.keys.open('gemini');return}if(!topic()){msg(T('e_topic'),1);el.topic.focus();return}
 LS('model',model);btn.disabled=true;msg(T('m_wait'));
 K.keys.fetch('gemini','/v1beta/models/'+encodeURIComponent(model)+':generateContent',{method:'POST',headers:{'content-type':'application/json'},
  body:JSON.stringify({contents:[{role:'user',parts:[{text:aiPrompt(topic(),langName(),+el.len.value)}]}],generationConfig:{responseMimeType:'application/json',temperature:0.7}})})
 .then(function(r){return r.json().then(function(j){if(!r.ok)throw new Error((j.error&&j.error.message)||('HTTP '+r.status));return j})})
 .then(function(j){var tx=((((j.candidates||[])[0]||{}).content||{}).parts||[]).map(function(p){return p.text||''}).join('');el.script.value=fromJSON(tx);msg(T('m_gen_ok'));rebuild()})
 .catch(function(e){msg(T('e_gen')+' '+String(e.message||e).slice(0,160),1)}).then(gate)});
/* ---- voices (preview only: browsers do not let pages record speechSynthesis) ---- */
var SS=W0.speechSynthesis,voices=[],NONE=el.voice.options[0].textContent;
function loadVoices(){if(!SS)return;var lv=el.vlang.value,cur=el.voice.value;voices=SS.getVoices().filter(function(v){return v.lang&&v.lang.toLowerCase().indexOf(lv)===0});
 el.voice.innerHTML='<option value="">'+NONE+'</option>'+voices.map(function(v,i){return '<option value="'+i+'">'+v.name.replace(/</g,'')+'</option>'}).join('');if(cur&&voices[cur])el.voice.value=cur}
if(SS){loadVoices();SS.onvoiceschanged=loadVoices}else $('#bCal').disabled=true;
function utter(text){var u=new SpeechSynthesisUtterance(text),v=voices[el.voice.value];if(v){u.voice=v;u.lang=v.lang}else u.lang=el.vlang.value;u.rate=+el.speed.value;return u}
$('#bCal').addEventListener('click',function(){if(!SS||!P)return;if(!voices[el.voice.value]){el.voice.focus();msg(T('e_voice'),1);return}
 stop();var i=0,res=[],btn=this,sp=NOSP[P.lang]?'':' ';btn.disabled=true;
 (function next(){if(i>=P.scenes.length){measured=res;mKey=keyOf();btn.disabled=false;msg(T('m_cal_ok'));rebuild();return}
  var s=P.scenes[i],tx=s.words.map(function(w){return w.w}).join(sp);msg(T('m_cal',{i:i+1,n:P.scenes.length}));
  if(!tx){res.push(s.end-s.start);i++;next();return}
  var u=utter(tx),t0=0;u.onstart=function(){t0=performance.now()};u.onend=u.onerror=function(){res.push(t0?(performance.now()-t0)/1000:s.end-s.start);i++;next()};SS.speak(u)})()});
/* ---- uploaded audio ---- */
function useAudio(f){if(f.size>60e6){el.audInfo.textContent=T('e_big');return}
 var AC=W0.AudioContext||W0.webkitAudioContext;if(!AC){el.audInfo.textContent=T('e_audio');return}
 f.arrayBuffer().then(function(b){var c=new AC();return c.decodeAudioData(b).then(function(d){if(c.close)c.close();return d})}).then(function(buf){audioBuf=buf;TTS=null;tq.bWav.hidden=true;if(audioURL)URL.revokeObjectURL(audioURL);audioURL=URL.createObjectURL(f);
  el.audInfo.textContent=T('m_audio',{d:buf.duration.toFixed(1)});rebuild()}).catch(function(){el.audInfo.textContent=T('e_audio')})}
el.audio.addEventListener('change',function(){var f=el.audio.files&&el.audio.files[0];if(f)useAudio(f)});
/* ---- record your own voice (no key, nothing leaves the browser): the preview runs as a teleprompter ---- */
var mic=null,micWait=0,micMsg=document.getElementById('micMsg'),bMic=document.getElementById('bMic');
function micSay(s,bad){micMsg.textContent=s;micMsg.style.color=bad?'var(--bad)':''}
bMic.addEventListener('click',function(){if(mic){mic.stop();return}if(micWait)return;
 var md=navigator.mediaDevices;if(!md||!md.getUserMedia||!W0.MediaRecorder){micSay(T('e_mic'),1);return}
 micWait=1;md.getUserMedia({audio:true}).then(function(st){micWait=0;var chunks=[],mr=new MediaRecorder(st);
  stop();audioBuf=null;TTS=null;tq.bWav.hidden=true;el.audio.value='';el.audInfo.textContent='';rebuild();
  mr.ondataavailable=function(e){if(e.data&&e.data.size)chunks.push(e.data)};
  mr.onstop=function(){st.getTracks().forEach(function(t){t.stop()});mic=null;stop();cur=0;draw(0);bMic.textContent=T('b_mic');micSay('');useAudio(new Blob(chunks,{type:mr.mimeType}))};
  mr.start();mic=mr;bMic.textContent=T('b_micstop');micSay(T('m_mic'));cur=0;play()},function(){micWait=0;micSay(T('e_mic'),1)})});
/* ---- plan + checks ---- */
function keyOf(){return el.script.value+'|'+el.vlang.value+'|'+el.speed.value}
function dims(){var q=+el.qual.value||720;return asp==='v'?{w:q,h:Math.round(q*16/9),dw:1080,dh:1920}:{w:Math.round(q*16/9),h:q,dw:1920,dh:1080}}
function rebuild(){var o=aopts();
 P=plan(el.script.value,o);var D=dims();el.cv.width=D.w;el.cv.height=D.h;G=null;layout();
 el.speedV.textContent=(+el.speed.value).toFixed(2).replace(/0$/,'')+'×';
 el.kDur.textContent=K.num(P.total,1)+' s';el.kSc.textContent=K.num(P.scenes.length);el.kBeat.textContent=K.num(P.beats);el.kGap.textContent=K.num(P.maxGap,1)+' s';
 el.chk.innerHTML=checks(P,{target:+el.len.value}).map(function(c){return '<li class="'+c[0]+'">'+esc(T(c[1],c[2]))+'</li>'}).join('');
 renderScenes();
 K.state.set({l:el.vlang.value,n:el.len.value,q:el.qual.value,s:el.speed.value,a:asp,c:el.caps.checked?1:0,v:el.autoc.checked?1:0,w:el.mark.checked?1:0,t:topic()});LS(DK,el.script.value.length<60000&&el.script.value!==T('ex_script')?el.script.value:null);
 renderQC();
 if(!playing)draw(cur)}
function renderScenes(){var sp=NOSP[P.lang]?'':' ',tot=P.total||1;
 el.scenes.innerHTML=P.scenes.map(function(s){var b=P.blocks[s.block],v=b.vis?T('v_'+b.vis.type):T('v_icon')+' '+b.icon;
  return '<li data-t="'+s.start.toFixed(2)+'"><div class="hd"><b>'+esc(T('sc_n',{n:s.i+1}))+'</b><span>'+fmtT(s.start)+'–'+fmtT(s.end)+' · '+(s.end-s.start).toFixed(1)+' s</span><span class="vt">'+esc(v)+'</span></div><p class="tx">'+esc(s.words.map(function(w){return w.w}).join(sp))+'</p><div class="bt">'+s.beats.map(function(x){return '<span>'+(x.w?esc(clean(x.w))+' · ':'')+x.t.toFixed(1)+' s</span>'}).join('')+'</div></li>'}).join('');
 el.tl.innerHTML=P.scenes.map(function(s){return '<i style="inset-inline-start:'+(s.start/tot*100)+'%;width:'+((s.end-s.start)/tot*100)+'%"></i>'}).join('')+P.scenes.map(function(s){return s.beats.map(function(x){return '<u style="inset-inline-start:'+(x.t/tot*100)+'%"></u>'}).join('')}).join('')+'<s></s>';lastHL=-1;mark()}
var lastHL=-1;function mark(){if(!P||!P.scenes.length||typeof cur!=='number')return;var i=sceneAt(cur),ph=el.tl.querySelector('s');if(ph)ph.style.insetInlineStart=(cur/(P.total||1)*100)+'%';if(i===lastHL)return;lastHL=i;
 K.$$('#scenes li').forEach(function(li,j){li.classList.toggle('on',j===i)});K.$$('#tl i').forEach(function(x,j){x.classList.toggle('on',j===i)})}
function seekTo(t){if(!P)return;var was=playing;stop();cur=Math.max(0,Math.min(P.total,t));draw(cur);ui();if(was)play()}
el.scenes.addEventListener('click',function(e){var li=e.target.closest('li[data-t]');if(li)seekTo(+li.getAttribute('data-t')+0.01)});
el.tl.addEventListener('click',function(e){if(!P)return;var r=el.tl.getBoundingClientRect(),f=(e.clientX-r.left)/r.width;if(getComputedStyle(el.tl).direction==='rtl')f=1-f;seekTo(f*P.total)});
/* ---- stepper ---- */
var step=1,TABS=K.$$('[data-step]');
function go(n,focus){n=Math.max(1,Math.min(5,n));step=n;TABS.forEach(function(b){var k=+b.getAttribute('data-step'),on=k===n;b.setAttribute('aria-selected',String(on));b.tabIndex=on?0:-1;b.classList.toggle('done',k<n);if(on&&focus)b.focus();if(on&&b.parentNode.scrollWidth>b.parentNode.clientWidth)b.scrollIntoView({block:'nearest',inline:'center'})});
 K.$$('[data-panel]').forEach(function(p){p.hidden=+p.getAttribute('data-panel')!==n});$('#bBack').disabled=n===1;$('#bNext').hidden=n===5}
TABS.forEach(function(b){b.addEventListener('click',function(){go(+b.getAttribute('data-step'))});b.addEventListener('keydown',function(e){var d={ArrowRight:1,ArrowLeft:-1,Home:-9,End:9}[e.key];if(d==null)return;e.preventDefault();if(getComputedStyle(b).direction==='rtl'&&Math.abs(d)===1)d=-d;go(step+d,true)})});
function goScroll(n){go(n);var r=$('#svs').getBoundingClientRect();if(r.top<0)$('#svs').scrollIntoView({block:'start'})}
$('#bBack').addEventListener('click',function(){goScroll(step-1)});$('#bNext').addEventListener('click',function(){goScroll(step+1)});
go(1);
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
var rb=K.debounce(rebuild,250);['script','vlang','speed','topic','len','qual','caps','autoc','mark'].forEach(function(k){el[k].addEventListener('input',rb);el[k].addEventListener('change',rb)});
el.vlang.addEventListener('change',loadVoices);

/* ================= renderer (canvas, design units: 1080x1920 or 1920x1080) ================= */
var X=el.cv.getContext('2d'),G=null,F='system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",Arial,sans-serif',MONO='ui-monospace,SFMono-Regular,Menlo,Consolas,monospace';
var COL={bg0:'#0a0e1a',bg1:'#16213a',acc:'#22d3ee',feat:'#facc15',text:'#e8edf8',muted:'#a3b0cb',purple:'#c084fc',green:'#4ade80',bar2:'#6366f1'};
function layout(){var D=dims(),v=asp==='v';G={D:D,v:v,sc:D.w/D.dw,W:D.dw,H:D.dh,
 kick:v?{x:70,y:120}:{x:110,y:80},
 vis:v?{x:70,y:200,w:940,h:900}:{x:110,y:150,w:1700,h:600},
 capY:v?1330:875,capF:v?64:54,capW:v?920:1500,mark:v?{x:1010,y:1840}:{x:1810,y:1040}};
 var mc=document.createElement('canvas').getContext('2d');mc.font='800 '+G.capF+'px '+F;CUES=[];
 if(P)P.scenes.forEach(function(s){CUES=CUES.concat(cues(s.words,P.lang,function(t){return mc.measureText(t).width},G.capW-60))})}
var imgs={};function icon(name,color){var k=name+color;if(imgs[k])return imgs[k];var im=new Image();
 im.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" width="240" height="240" viewBox="0 0 24 24" fill="none" stroke="'+color+'" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+(IC[name]||IC.sparkles)+'</svg>');
 im.onload=function(){if(!playing&&!rec)draw(cur)};imgs[k]=im;return im}
function ease(p){p=Math.min(1,Math.max(0,p));return 1-Math.pow(1-p,3)}
function rr(x,a,b,w,h,r){x.beginPath();x.moveTo(a+r,b);x.arcTo(a+w,b,a+w,b+h,r);x.arcTo(a+w,b+h,a,b+h,r);x.arcTo(a,b+h,a,b,r);x.arcTo(a,b,a+w,b,r);x.closePath()}
function fit(x,s,max){s=String(s);if(x.measureText(s).width<=max)return s;while(s.length>1&&x.measureText(s+'…').width>max)s=s.slice(0,-1);return s+'…'}
function wrap(x,s,max){var ws=String(s).split(/\s+/),out=[],l='';ws.forEach(function(w){var t=l?l+' '+w:w;if(x.measureText(t).width>max&&l){out.push(l);l=w}else l=t});if(l)out.push(l);return out}
var RTL=function(){return P&&P.lang==='ar'};
function bg(x,t){var g=x.createLinearGradient(0,0,G.W,G.H);g.addColorStop(0,COL.bg0);g.addColorStop(1,COL.bg1);x.fillStyle=g;x.fillRect(0,0,G.W,G.H);
 var cx=G.W*(0.5+0.3*Math.sin(t*0.23)),cy=G.H*(0.35+0.15*Math.cos(t*0.17)),r=x.createRadialGradient(cx,cy,0,cx,cy,G.W*0.8);r.addColorStop(0,'rgba(34,211,238,.16)');r.addColorStop(1,'rgba(34,211,238,0)');x.fillStyle=r;x.fillRect(0,0,G.W,G.H);
 x.strokeStyle='rgba(34,211,238,.06)';x.lineWidth=1.5;var o=(t*12)%60;x.beginPath();for(var i=-60+o;i<G.W;i+=60){x.moveTo(i,0);x.lineTo(i,G.H)}for(var j=-60+o;j<G.H;j+=60){x.moveTo(0,j);x.lineTo(G.W,j)}x.stroke()}
function sceneAt(t){var s=P.scenes;for(var i=0;i<s.length;i++)if(t<s[i].end)return i;return s.length-1}
function drawVisual(x,b,s,t,alt){var R=G.vis,v=b.vis,ty=v?v.type:'icon',rtl=RTL(),BA=x.globalAlpha;
 /* chapter intro beat */
 if(b.chapStart&&b.chap&&s===b.scenes[0]){var ci=Math.min(1.6,(s.end-s.start)*0.45),p=(t-s.start)/ci;if(p<1){var a=p<0.75?(s.i===0&&p<0.2?1:ease(p/0.2)):1-ease((p-0.75)/0.25);x.globalAlpha*=Math.max(0,a);
   x.fillStyle=COL.text;x.font='800 '+(G.v?92:96)+'px '+F;x.textAlign='center';x.textBaseline='middle';var ls=wrap(x,b.chap,R.w-40).slice(0,3),lh=G.v?110:112,y0=R.y+R.h/2-(ls.length-1)*lh/2;
   ls.forEach(function(l,i){x.fillText(l,R.x+R.w/2,y0+i*lh)});x.fillStyle=COL.acc;x.fillRect(R.x+R.w/2-80,y0+ls.length*lh-40,160,8);x.textAlign='start';return}}
 if(ty==='chart'){var it=v.items,n=it.length;if(!n)return;var mx=Math.max.apply(null,it.map(function(i){return Math.abs(i.value)}))||1;
  x.textBaseline='middle';x.font='600 34px '+F;x.fillStyle=COL.muted;x.textAlign=rtl?'right':'left';x.fillText(fit(x,v.unit||'',R.w),rtl?R.x+R.w:R.x,R.y+20);
  var top=R.y+70,bottom=R.y+R.h-(v.source?70:20),rowH=Math.min(G.v?200:150,(bottom-top)/n);top+=Math.max(0,(bottom-top-n*rowH)/2);var lw=G.v?R.w:R.w*0.32,bx=G.v?R.x:R.x+lw+20,bw=(G.v?R.w:R.w-lw-20)-170;
  it.forEach(function(d,i){var y=top+i*rowH,rt=b.reveal[i]||b.start,p=ease((t-rt)/0.6);if(t<rt)p=0;if(t<rt)return;var labY=G.v?y+28:y+rowH/2,barY=G.v?y+62:y+rowH/2-22,bh=G.v?Math.min(70,rowH-80):Math.min(46,rowH-16);
   x.globalAlpha=Math.min(1,p*1.6)*BA;x.fillStyle=COL.text;x.font='700 '+(G.v?38:36)+'px '+F;x.textAlign='left';x.fillText(fit(x,d.label,G.v?R.w:lw-10),G.v?R.x:R.x,labY);
   x.fillStyle='rgba(255,255,255,.07)';rr(x,bx,barY,bw,bh,10);x.fill();var w=Math.max(4,bw*Math.abs(d.value)/mx*p);var last=t>=rt&&(i===n-1||t<(b.reveal[i+1]||1e9));
   x.fillStyle=last?COL.feat:(i%2?COL.bar2:COL.acc);rr(x,bx,barY,w,bh,10);x.fill();x.fillStyle=COL.text;x.font='800 36px '+F;x.fillText(d.raw||String(d.value),bx+w+16,barY+bh/2);x.globalAlpha=BA})
  if(v.source){x.fillStyle=COL.muted;x.font='500 28px '+F;x.textAlign='left';x.fillText(fit(x,T('src_lbl')+' '+v.source,R.w),R.x,R.y+R.h-24)}x.textAlign='start';return}
 if(ty==='code'){var cl=v.lines,lh2=G.v?50:44,fz=G.v?34:32,ph=Math.min(R.h,90+Math.min(cl.length,G.v?15:11)*lh2+30),py=R.y+(R.h-ph)/2;
  x.fillStyle='#070b16';rr(x,R.x,py,R.w,ph,22);x.fill();x.strokeStyle='rgba(34,211,238,.35)';x.lineWidth=2;x.stroke();
  ['#fb7185','#facc15','#4ade80'].forEach(function(c,i){x.fillStyle=c;x.beginPath();x.arc(R.x+40+i*36,py+40,10,0,7);x.fill()});
  x.fillStyle=COL.muted;x.font='600 28px '+MONO;x.textBaseline='middle';x.fillText(v.lang,R.x+150,py+40);
  var lng=Math.max.apply(null,cl.map(function(q){return q.length}).concat([1]));x.font='500 '+fz+'px '+MONO;var cw=x.measureText('M').width;if(cw*lng>R.w-80){fz=Math.max(24,Math.floor(fz*(R.w-80)/(cw*lng)));x.font='500 '+fz+'px '+MONO}var maxL=G.v?15:11,shown=cl.filter(function(_,i){return t>=(b.reveal[i]||b.start)}).length,st0=Math.max(0,shown-maxL);
  for(var i=st0;i<Math.min(cl.length,st0+maxL);i++){var rt=b.reveal[i]||b.start;if(t<rt)break;var line=cl[i],tp=Math.min(1,(t-rt)/0.45),txt=line.slice(0,Math.ceil(line.length*tp));
   var y=py+100+(i-st0)*lh2;hl(x,fit(x,txt,R.w-80),R.x+40,y)}
  x.textBaseline='alphabetic';return}
 if(ty==='stat'){var val=String(v.value),nv=num(val),p2=ease((t-b.start)/1.1),shownV=val;
  if(isFinite(nv)&&p2<1){var dec=(val.match(/\.(\d+)/)||['',''])[1].length;shownV=val.replace(/-?\d[\d,.\s]*\d|\d/,(nv*p2).toFixed(dec))}
  x.textAlign='center';x.textBaseline='middle';x.fillStyle=COL.feat;var fz0=G.v?210:200;x.font='900 '+fz0+'px '+F;var fw=x.measureText(val).width;if(fw>R.w-20){fz0=Math.floor(fz0*(R.w-20)/fw);x.font='900 '+fz0+'px '+F}var sx=R.x+R.w/2,sy=R.y+R.h*0.42;x.fillText(shownV,sx,sy);
  var lt=b.reveal[1]||b.start+0.8;if(t>=lt){x.globalAlpha=BA*ease((t-lt)/0.5);x.fillStyle=COL.text;x.font='700 '+(G.v?52:48)+'px '+F;wrap(x,v.label,R.w-40).slice(0,2).forEach(function(l,i){x.fillText(l,sx,sy+(G.v?170:150)+i*64)})}
  if(v.source){x.globalAlpha=BA;x.fillStyle=COL.muted;x.font='500 28px '+F;x.fillText(fit(x,T('src_lbl')+' '+v.source,R.w),sx,R.y+R.h-24)}x.textAlign='start';x.textBaseline='alphabetic';return}
 /* icon + keyword chips (kinetic) */
 var lb=0;s.beats.forEach(function(q){if(q.t<=t)lb=q.t});var pop=1+0.1*Math.exp(-(t-lb)*5),sz=(G.v?330:300)*pop,
  cx=G.v?R.x+R.w/2+(alt?-150:0):R.x+(alt?R.w*0.72:R.w*0.25),cy=G.v?R.y+(alt?300:280):R.y+R.h/2;
 var gl=x.createRadialGradient(cx,cy,0,cx,cy,sz*0.9);gl.addColorStop(0,'rgba(34,211,238,.28)');gl.addColorStop(1,'rgba(34,211,238,0)');x.fillStyle=gl;x.fillRect(cx-sz,cy-sz,sz*2,sz*2);
 x.save();x.translate(cx,cy);x.rotate(t*0.35);x.strokeStyle='rgba(34,211,238,.45)';x.lineWidth=4;x.setLineDash([18,22]);x.beginPath();x.arc(0,0,sz*0.62,0,7);x.stroke();x.restore();
 var im=icon(b.icon,COL.acc);if(im.complete&&im.naturalWidth)x.drawImage(im,cx-sz*0.38,cy-sz*0.38,sz*0.76,sz*0.76);
 var kw=s.kw.filter(function(k){return k.t<=t+0.05}).slice(-3);x.font='800 '+(G.v?50:46)+'px '+F;x.textBaseline='middle';
 kw.forEach(function(k,i){var p=ease((t-k.t)/0.35),tw=Math.min(x.measureText(k.w).width,G.v?820:760),pw=tw+60,ph=84,px,py;
  if(G.v){px=R.x+(R.w-pw)/2+(alt?120:0)*(i%2?-1:1);py=R.y+560+i*104}else{px=alt?R.x+40:R.x+R.w*0.5;py=R.y+R.h/2-150+i*104}
  x.globalAlpha=p*BA;x.fillStyle=i===kw.length-1?COL.feat:'rgba(255,255,255,.1)';rr(x,px,py+(1-p)*24,pw,ph,42);x.fill();x.fillStyle=i===kw.length-1?'#04121a':COL.text;x.fillText(fit(x,k.w,G.v?820:760),px+30,py+ph/2+(1-p)*24);x.globalAlpha=BA});
 x.textBaseline='alphabetic'}
var KWRE=/\b(const|let|var|function|return|import|from|def|class|if|else|for|while|await|async|export|new|true|false|null|None|curl|POST|GET)\b/;
function hl(x,s,px,py){var parts=s.split(/("[^"]*"?|'[^']*'?|\/\/.*$|#.*$|\b\d+(?:\.\d+)?\b|\b\w+\b)/),cx=px;
 parts.forEach(function(p){if(!p)return;var c=COL.text;if(/^["']/.test(p))c=COL.feat;else if(/^(\/\/|#)/.test(p))c='#7d8bab';else if(/^\d/.test(p))c=COL.acc;else if(KWRE.test(p)&&/^\w+$/.test(p))c=COL.purple;x.fillStyle=c;x.fillText(p,cx,py);cx+=x.measureText(p).width})}
function drawScene(x,i,t,alpha){var s=P.scenes[i],b=P.blocks[s.block];x.save();x.globalAlpha=alpha;
 if(b.chap){x.fillStyle=COL.acc;x.font='800 38px '+F;x.textBaseline='alphabetic';var rtl=RTL();x.textAlign=rtl?'right':'left';x.fillText(fit(x,b.chap.toUpperCase(),G.W-260),rtl?G.W-G.kick.x:G.kick.x,G.kick.y);x.textAlign='start'}
 /* slow push-in = continuous motion, alternate layout per scene = visible cut */
 var z=1+0.035*Math.min(1,(t-s.start)/Math.max(1,s.end-s.start)),R=G.vis;x.translate(R.x+R.w/2,R.y+R.h/2);x.scale(z,z);x.translate(-(R.x+R.w/2),-(R.y+R.h/2));
 drawVisual(x,b,s,t,i%2===1);x.restore()}
function drawCaps(x,t){var c=null;for(var i=0;i<CUES.length;i++){if(t>=CUES[i].t0-0.05&&t<CUES[i].t1+0.25){c=CUES[i];if(t<CUES[i].t1)break}}if(!c)return;
 var sp=NOSP[P.lang]?'':' ',f=G.capF,lh=f*1.28,rtl=RTL();x.font='800 '+f+'px '+F;x.textBaseline='middle';var spw=x.measureText(' ').width*(sp?1:0);
 var widths=c.lines.map(function(l){return l.reduce(function(a,w,j){return a+x.measureText(w.w).width+(j?spw:0)},0)}),bw=Math.max.apply(null,widths)+56,bh=c.lines.length*lh+28,y0=G.capY-bh/2;
 var a=Math.min(1,(t-c.t0+0.05)/0.12);x.globalAlpha=Math.max(0,Math.min(1,a));x.fillStyle='rgba(5,8,16,.72)';rr(x,G.W/2-bw/2,y0,bw,bh,22);x.fill();
 c.lines.forEach(function(l,li){var y=y0+14+lh*li+lh/2,lw=widths[li],cx=rtl?G.W/2+lw/2:G.W/2-lw/2;
  l.forEach(function(w,j){var ww=x.measureText(w.w).width;if(j)cx+=rtl?-spw:spw;var col=t>=w.t1?COL.text:t>=w.t0?COL.feat:'rgba(232,237,248,.55)';
   x.lineWidth=8;x.strokeStyle='rgba(0,0,0,.55)';x.lineJoin='round';var px=rtl?cx-ww:cx;x.strokeText(w.w,px,y);x.fillStyle=col;x.fillText(w.w,px,y);cx+=rtl?-ww:ww})});
 x.globalAlpha=1;x.textBaseline='alphabetic'}
function draw(t){if(!P||!G)return;var x=X;x.setTransform(G.sc,0,0,G.sc,0,0);bg(x,t);
 if(!P.scenes.length){x.fillStyle=COL.muted;x.font='600 44px '+F;x.textAlign='center';x.fillText(T('empty'),G.W/2,G.H/2);x.textAlign='start';return}
 var i=sceneAt(t),s=P.scenes[i],FD=0.35,p=(t-s.start)/FD;
 if(i>0&&p<1){drawScene(x,i-1,t,1-ease(p));drawScene(x,i,t,ease(p))}else drawScene(x,i,t,1);
 if(el.caps.checked)drawCaps(x,t);
 x.fillStyle='rgba(255,255,255,.08)';x.fillRect(0,0,G.W,8);x.fillStyle=COL.acc;x.fillRect(0,0,G.W*Math.min(1,t/P.total),8);
 if(el.mark.checked){x.fillStyle='rgba(232,237,248,.6)';x.font='600 28px '+F;x.textAlign='right';x.fillText('aistepguide.com',G.mark.x,G.mark.y);x.textAlign='start'}
 var endA=(t-(P.total-0.4))/0.4;if(endA>0){x.fillStyle='rgba(10,14,26,'+Math.min(1,endA)+')';x.fillRect(0,0,G.W,G.H)}}

/* ---- preview playback ---- */
var cur=0,playing=false,raf=0,t0=0,aud=null,lastScene=-1;
function tick(){if(!playing)return;cur=(performance.now()-t0)/1000;if(cur>=P.total){stop();cur=P.total;draw(cur);return}draw(cur);ui();
 if(!mic&&!AUD()&&SS&&voices[el.voice.value]){var i=sceneAt(cur);if(i!==lastScene){lastScene=i;SS.cancel();var s=P.scenes[i],sp=NOSP[P.lang]?'':' ',tx=s.words.map(function(w){return w.w}).join(sp);if(tx)SS.speak(utter(tx))}}
 raf=requestAnimationFrame(tick)}
function ui(){el.seek.value=Math.round(cur/P.total*1000);el.tNow.textContent=fmtT(cur);mark()}
function play(){if(!P||!P.scenes.length)return;if(cur>=P.total-0.05)cur=0;playing=true;lastScene=-1;t0=performance.now()-cur*1000;el.bPlay.setAttribute('aria-pressed','true');el.bPlay.textContent=T('b_pause');
 var au=AUD();if(au){aud=aud||new Audio(au.url);if(aud.src!==au.url)aud.src=au.url;aud.currentTime=cur;aud.play().catch(function(){})}tick()}
function stop(){playing=false;cancelAnimationFrame(raf);if(aud)aud.pause();if(SS)SS.cancel();el.bPlay.setAttribute('aria-pressed','false');el.bPlay.textContent=T('b_play')}
el.bPlay.addEventListener('click',function(){playing?stop():play()});
el.seek.addEventListener('input',function(){if(P)seekTo(el.seek.value/1000*P.total)});
document.addEventListener('keydown',function(e){if(e.target===document.body&&e.key===' '&&!e.ctrlKey){e.preventDefault();playing?stop():play()}});

/* ---- export: real-time recording of the canvas (+ uploaded audio) with MediaRecorder ---- */
var rec=null;
function pickMime(){var c=['video/mp4;codecs=avc1.42E01E,mp4a.40.2','video/mp4;codecs=avc1','video/mp4','video/webm;codecs=vp9,opus','video/webm;codecs=vp8,opus','video/webm'];
 if(!W0.MediaRecorder)return null;for(var i=0;i<c.length;i++)if(MediaRecorder.isTypeSupported(c[i]))return c[i];return ''}
$('#bRender').addEventListener('click',function(){if(rec){rec.cancel();return}if(!P||!P.scenes.length)return;var mime=pickMime(),btn=this;
 if(mime===null||!el.cv.captureStream){el.rbox.hidden=false;el.rmsg.textContent=T('e_rec');return}
 stop();var stream=el.cv.captureStream(30),ac=null,src=null;
 var au=AUD();if(au){var AC=W0.AudioContext||W0.webkitAudioContext;ac=new AC();var dst=ac.createMediaStreamDestination();src=ac.createBufferSource();src.buffer=au.buf;var g=ac.createGain();g.gain.value=au.tts?1:0.9;src.connect(g);g.connect(dst);dst.stream.getAudioTracks().forEach(function(tr){stream.addTrack(tr)})}
 var D=dims(),mr;try{mr=new MediaRecorder(stream,mime?{mimeType:mime,videoBitsPerSecond:D.h>=1080||D.w>=1920?8e6:5e6}:{})}catch(e){el.rbox.hidden=false;el.rmsg.textContent=T('e_rec');return}
 var chunks=[],cancelled=false,start=0;el.rbox.hidden=false;el.dl.textContent='';btn.textContent=T('b_cancel');el.rmsg.textContent=T('m_rec');
 rec={cancel:function(){cancelled=true;end()}};
 function vis(){if(document.hidden){cancelled=true;el.rmsg.textContent=T('e_hidden');end()}}
 document.addEventListener('visibilitychange',vis);
 function end(){if(mr.state!=='inactive')mr.stop();if(src)try{src.stop()}catch(e){}}
 mr.ondataavailable=function(e){if(e.data&&e.data.size)chunks.push(e.data)};
 mr.onstop=function(){document.removeEventListener('visibilitychange',vis);stream.getTracks().forEach(function(tr){tr.stop()});if(ac)ac.close();rec=null;btn.textContent=T('b_render');
  if(cancelled){if(!document.hidden)el.rmsg.textContent=T('m_cancel');draw(cur);return}
  var type=(mr.mimeType||mime||'video/webm').split(';')[0],ext=type.indexOf('mp4')>0?'mp4':'webm',blob=new Blob(chunks,{type:type}),u=URL.createObjectURL(blob),
   name=(topic()||'video').toLowerCase().replace(/[^\p{L}\p{N}]+/gu,'-').replace(/^-|-$/g,'').slice(0,40)+'-'+(asp==='v'?'9x16':'16x9')+'.'+ext;
  el.rprog.value=1;el.rmsg.textContent=T('m_done',{f:ext.toUpperCase(),s:(blob.size/1048576).toFixed(1)})+(ext==='webm'?' '+T('m_webm'):'');
  el.dl.innerHTML='<a class="btn primary" download="'+esc(name)+'" href="'+u+'">'+esc(T('b_dl'))+' '+esc(name)+'</a>'};
 mr.start(500);start=performance.now();if(src)src.start(ac.currentTime+0.02);
 (function frame(){if(!rec||cancelled)return;var t=(performance.now()-start)/1000;draw(Math.min(t,P.total));el.rprog.value=Math.min(1,t/P.total);if(t>=P.total+0.15){end();return}requestAnimationFrame(frame)})()});
document.getElementById('bAddVoice').addEventListener('click',function(){goScroll(3)});
$('#bSrt').addEventListener('click',function(){if(!P)return;K.download((topic()||'captions').replace(/[^\p{L}\p{N}]+/gu,'-').slice(0,40)+'.srt',srt(CUES,P.lang),'application/x-subrip;charset=utf-8')});
$('#bJson').addEventListener('click',function(){if(!P)return;var sp=NOSP[P.lang]?'':' ';
 K.download('script-plan.json',JSON.stringify({tool:'aistepguide.com/apps/script-to-video-studio',version:1,lang:P.lang,aspect:asp==='v'?'9:16':'16:9',duration:+P.total.toFixed(2),timing:{words:'ai-voice word timestamps',measured:TTS&&TTS.key===keyOf()?'ai-voice measured per scene':'browser-voice measured per scene',fit:'fit-to-audio (estimated)',estimated:'estimated'}[timing()],
  scenes:P.scenes.map(function(s){var b=P.blocks[s.block];return {i:s.i+1,start:+s.start.toFixed(2),end:+s.end.toFixed(2),chapter:b.chap||undefined,text:s.words.map(function(w){return w.w}).join(sp),visual:b.vis||{type:'icon',icon:b.icon},beats:s.beats.map(function(x){return +x.t.toFixed(2)}),
   words:s.words.map(function(w){return {w:w.w,s:+w.t0.toFixed(2),e:+w.t1.toFixed(2)}})}}),
  captions:CUES.map(function(c){return {s:+c.t0.toFixed(2),e:+c.t1.toFixed(2),lines:c.lines.map(function(l){return l.map(function(w){return w.w}).join(sp)})}})},null,1),'application/json')});
var syn=$('.svs-syn');if(syn)syn.textContent+='\n'+T('icons_l')+': '+Object.keys(IC).sort().join(', ');
rebuild();
/* ---- wave A UI: AI voice (Gemini TTS), connection test, cost, QC ---- */
var TTS=null,ttsURL=null;/* {buf, f, measured, key, loud} */
function AUD(){if(TTS&&TTS.key===keyOf())return {buf:TTS.buf,url:ttsURL,tts:1};if(audioBuf)return {buf:audioBuf,url:audioURL};return null}
function aopts(){var o={lang:el.vlang.value,speed:+el.speed.value,audioDur:0,measured:null,autoVis:el.autoc.checked};
 if(TTS&&TTS.key===keyOf()){o.measured=TTS.measured;o.wordTimes=TTS.words;o.audioDur=TTS.speech+0.1}
 else if(audioBuf)o.audioDur=audioBuf.duration;
 else if(measured&&mKey===keyOf())o.measured=measured;return o}
function timing(){if(TTS&&TTS.key===keyOf())return TTS.words?'words':'measured';if(audioBuf)return 'fit';if(measured&&mKey===keyOf())return 'measured';return 'estimated'}
var tq={bTest:$('#bTest'),bTts:$('#bTts'),bWav:$('#bWav'),tmodel:$('#tmodel'),tvoice:$('#tvoice'),tstyle:$('#tstyle'),ttsMsg:$('#ttsMsg'),ttsCost:$('#ttsCost'),testMsg:$('#testMsg'),costL:$('#costL'),qcV:$('#qcV'),qcK:$('#qcK'),qcL:$('#qcL')};
tq.tvoice.innerHTML=VOICES.map(function(v){return '<option>'+v+'</option>'}).join('');
var tv=LS('voice');if(tv&&VOICES.indexOf(tv)>=0)tq.tvoice.value=tv;else tq.tvoice.value='Kore';var tm=LS('tmodel');if(tm&&(PRICE[tm]||EL[tm]))tq.tmodel.value=tm;
var ELV=null,elBusy=0;function tprov(){return isEL(tq.tmodel.value)?'elevenlabs':'gemini'}
function fillVoices(){var e=isEL(tq.tmodel.value);[tq.tstyle,K.$('label[for=tstyle]')].forEach(function(x){if(x)x.hidden=e});
 if(!e){if(tq.tvoice.dataset.p!=='g'){tq.tvoice.innerHTML=VOICES.map(function(v){return '<option>'+v+'</option>'}).join('');tq.tvoice.dataset.p='g';var g=LS('voice');tq.tvoice.value=g&&VOICES.indexOf(g)>=0?g:'Kore'}return}
 if(!K.keys||!K.keys.has('elevenlabs')){ELV=null;tq.tvoice.innerHTML='<option value="" disabled selected>'+esc(T('m_el_voices',{k:T('b_keys')}))+'</option>';tq.tvoice.dataset.p='';return}
 function put(){tq.tvoice.innerHTML=ELV.map(function(v){return '<option value="'+esc(v.voice_id)+'">'+esc(v.name||v.voice_id)+'</option>'}).join('');tq.tvoice.dataset.p='e';var s=LS('elvoice');if(s&&ELV.some(function(v){return v.voice_id===s}))tq.tvoice.value=s}
 if(ELV){if(tq.tvoice.dataset.p!=='e')put();return}if(elBusy)return;elBusy=1;
 K.keys.fetch('elevenlabs','/v2/voices?page_size=100').then(function(r){return r.json().then(function(j){if(!r.ok)throw new Error((j.detail&&(j.detail.message||j.detail))||('HTTP '+r.status));return j})})
 .then(function(j){ELV=(j.voices||[]).filter(function(v){return v&&v.voice_id});if(isEL(tq.tmodel.value))put()}).catch(function(e){tmsg(T('e_tts',{e:String(e.message||e).slice(0,140)}),1)}).then(function(){elBusy=0})}
function keyOk(){return !!(K.keys&&K.keys.has('gemini'))}
priceUI();
var gate0=gate;gate=function(){gate0();tq.bTest.disabled=!keyOk();tq.bTts.disabled=!P||!P.scenes.length||!!ttsBusy};
function kstat(){fillVoices();var o=keyOk(),s=$('#kStat');if(s){s.textContent=T(o?'g_on':'g_off',{k:T('b_keys')});s.style.color=o?'var(--free)':''}gate();costs()}W0.addEventListener('apps:keys',kstat);kstat();
function usd(v){return v==null?'–':K.usd(v)}
function spoken(){var sp=NOSP[el.vlang.value]?'':' ',p=plan(el.script.value,{lang:el.vlang.value,speed:+el.speed.value});return {p:p,sp:sp,ws:p.scenes.map(function(s){return s.words.map(function(w){return w.w})}),txt:p.scenes.map(function(s){return s.words.map(function(w){return w.w}).join(sp)})}}
function priceUI(){if(!DAY)return;var rows=[],k,late=new Date().toISOString().slice(0,10)>=PRICE.switch;for(k in DAY.gemini.models){rows.push({id:k,n:k,in:DAY.gemini.models[k][late?1:0][0],out:DAY.gemini.models[k][late?1:0][1]})}
 for(k in DAY.elevenlabs.models)rows.push({id:k,n:k,k:DAY.elevenlabs.models[k]});
 var el0=K.$('#priceFresh');K.fresh(el0,{date:K.oldest([PRICE.verified,EL.verified]),src:[[PRICE.src,'Google Gemini API'],[EL.src,'ElevenLabs']]});K.ov.apply(rows);K.ovPanel(el0,rows,['in','out','k']);window.addEventListener('apps:ov',costs)}
function costs(){if(!P)return;var s=spoken(),ch=s.txt.join(' ').length,sec=Math.max(1,P.speech-LEAD),tc=isEL(tq.tmodel.value)?elCost(ch,tq.tmodel.value):ttsCost(ch,sec,tq.tmodel.value);
 tq.costL.textContent=T('cost_l',{s:usd(genCost(el.gmodel.value.trim())||genCost()),v:usd(tc),d:PRICE.verified});
 tq.ttsCost.textContent=T('tts_cost',{c:usd(tc),s:Math.round(sec),n:s.txt.filter(Boolean).length})}
[tq.tmodel,el.gmodel].forEach(function(x){x.addEventListener('change',costs)});tq.tmodel.addEventListener('change',fillVoices);
tq.bTest.addEventListener('click',function(){if(!keyOk())return;var b=this,m=PRICE[tq.tmodel.value]?tq.tmodel.value:'gemini-3.8-flash-tts';b.disabled=true;tq.testMsg.textContent=T('m_wait');tq.testMsg.style.color='';
 K.keys.fetch('gemini','/v1beta/models/'+encodeURIComponent(m))
 .then(function(r){return r.json().then(function(j){if(!r.ok)throw new Error((j.error&&j.error.message)||('HTTP '+r.status));return j})})
 .then(function(){tq.testMsg.textContent=T('m_test_ok',{m:m})})
 .catch(function(e){tq.testMsg.textContent=T('e_test',{e:String(e.message||e).slice(0,140)});tq.testMsg.style.color='var(--bad)'}).then(function(){b.disabled=!keyOk()})});
var ttsBusy=null;
function tmsg(s,bad){tq.ttsMsg.textContent=s;tq.ttsMsg.style.color=bad?'var(--bad)':''}
function speakOne(text,key,model,voice,style,tries){
 return K.keys.fetch('gemini',TTS_URL.replace(/^https:\/\/[^/]+/,''),{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(ttsBody(text,model,voice,style))})
 .then(function(r){return r.json().catch(function(){return {}}).then(function(j){
  if(r.status===429&&tries<6){var m=/retry in ([\d.]+)s/i.exec((j.error&&j.error.message)||''),w=Math.min(65,Math.ceil(m?+m[1]:10*(tries+1)));tmsg(T('m_tts_wait',{s:w}));
   return new Promise(function(res){setTimeout(res,w*1000)}).then(function(){if(ttsBusy&&ttsBusy.stop)throw new Error('cancelled');return speakOne(text,key,model,voice,style,tries+1)})}
  if(!r.ok)throw new Error((j.error&&j.error.message)||('HTTP '+r.status));var d=ttsAudio(j);if(!d)throw new Error('no audio in the reply');return pcm16(b64bytes(d))})})}
function speakEL(text,model,voice,tries){
 return K.keys.fetch('elevenlabs',elPath(voice),{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(elBody(text,model,el.vlang.value))})
 .then(function(r){return r.json().catch(function(){return {}}).then(function(j){
  if(r.status===429&&tries<6){var w=Math.min(60,5*(tries+1));tmsg(T('m_tts_wait',{s:w}));return new Promise(function(res){setTimeout(res,w*1000)}).then(function(){if(ttsBusy&&ttsBusy.stop)throw new Error('cancelled');return speakEL(text,model,voice,tries+1)})}
  if(!r.ok){var d=j.detail;throw new Error((d&&(d.message||(typeof d==='string'?d:'')))||('HTTP '+r.status))}if(!j.audio_base64)throw new Error('no audio in the reply');
  return {f:pcm16(b64bytes(j.audio_base64)),al:j.alignment||j.normalized_alignment}})})}
tq.bTts.addEventListener('click',function(){
 if(ttsBusy){ttsBusy.stop=true;return}
 var pv=tprov(),ise=pv==='elevenlabs';if(!K.keys||!K.keys.has(pv)){tmsg(T(ise?'e_needel':'e_needkey',{k:T('b_keys')}),1);K.keys&&K.keys.open(pv);return}
 var key='',model=tq.tmodel.value,voice=tq.tvoice.value,style=tq.tstyle.value.trim(),s=spoken(),k=keyOf(),clips=[],wts=[],i=0,btn=this;
 if(ise&&!voice){tmsg(T('m_el_voices',{k:T('b_keys')}),1);return}LS(ise?'elvoice':'voice',voice);LS('tmodel',model);
 ttsBusy={};btn.textContent=T('b_cancel');stop();
 (function next(){if(ttsBusy.stop){done(T('m_cancel'),0);return}
  if(i>=s.txt.length){var mx=mixClips(clips);var f=normalize(mx.f),AC=W0.AudioContext||W0.webkitAudioContext,ctx=new (W0.OfflineAudioContext||W0.webkitOfflineAudioContext)(1,f.length,SR),buf=ctx.createBuffer(1,f.length,SR);buf.getChannelData(0).set(f);
   if(ttsURL)URL.revokeObjectURL(ttsURL);ttsURL=URL.createObjectURL(new Blob([wav(f)],{type:'audio/wav'}));
   TTS={buf:buf,f:f,measured:mx.measured,speech:mx.speech,key:k,loud:level(f),words:ise&&wts.every(function(x,j){return x||!s.ws[j].length})?wts:null};audioBuf=null;if(audioURL){URL.revokeObjectURL(audioURL);audioURL=null}el.audio.value='';el.audInfo.textContent='';aud=null;
   done(T('m_tts_ok',{d:K.num(buf.duration,1)}),0);tq.bWav.hidden=false;rebuild();return}
  var tx=s.txt[i];tmsg(T('m_tts_n',{i:i+1,n:s.txt.length}));
  if(!tx.trim()){clips.push(new Float32Array(Math.round((s.p.scenes[i].end-s.p.scenes[i].start)*SR)));wts.push(null);i++;next();return}
  if(ise){speakEL(tx,model,voice,0).then(function(o){var h=trimHead(o.f,SR),sp2=wordSpans(s.ws[i],s.sp,o.al);clips.push(trimSil(o.f,SR));wts.push(sp2&&sp2.map(function(x){return [Math.max(0,x[0]-h),Math.max(0,x[1]-h)]}));i++;next()}).catch(function(e){done(T('e_tts',{e:String(e.message||e).slice(0,160)}),1)});return}
  speakOne(tx,key,model,voice,style,0).then(function(f){clips.push(trimSil(f,SR));i++;next()}).catch(function(e){done(T('e_tts',{e:String(e.message||e).slice(0,160)}),1)})})();
 function done(m,bad){ttsBusy=null;btn.textContent=T('b_tts');tmsg(m,bad);gate()}});
tq.bWav.addEventListener('click',function(){if(TTS)K.download((topic()||'voice').replace(/[^\p{L}\p{N}]+/gu,'-').slice(0,40)+'.wav',wav(TTS.f),'audio/wav')});
function fmtP(p){var o={};for(var k in p)o[k]=typeof p[k]==='number'?K.num(p[k],1):p[k];return o}
function renderQC(){if(!P||!tq)return;var a=AUD();document.getElementById('silent').hidden=!!a;var loud=a?(a.tts?TTS.loud:(audioBuf?(audioBuf.__l||(audioBuf.__l=level(audioBuf.getChannelData(0)))):null)):null,q=qc(P,{timing:timing(),voice:!!a,loud:loud});
 tq.qcV.textContent=q.score+'/100';tq.qcK.className='kpi '+(q.score>=90?'good':q.score>=75?'feat':'bad');
 var rows=q.rows.slice().sort(function(x,y){return (x.got>=x.w)-(y.got>=y.w)});
 tq.qcL.innerHTML=rows.map(function(r){return '<li class="'+(r.got>=r.w?'ok':'warn')+'">'+esc(T(r.key,fmtP(r.p)))+' <span class="small">('+r.got+'/'+r.w+')</span></li>'}).join('');
 if(TTS&&TTS.key!==keyOf()&&!ttsBusy)tmsg(T('m_tts_stale'));costs();gate()}
renderQC();
})();
