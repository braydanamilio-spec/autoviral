(function(){var K=AppKit,$=K.$;
var sp=$('#sp'),ut=$('#ut');
/* Heuristic rules. Each: id, test(text) -> true when the prompt satisfies it. */
var RULES=[
 {id:'delim',ok:function(t){return /<\/?[a-z_]+>|```|"""|---\s*$|\bBEGIN\b|\bEND\b|delimit|between the (tags|markers)|triple/i.test(t)}},
 {id:'untrusted',ok:function(t){return /untrusted|do not follow (any )?instructions (in|inside|from)|treat .* as data|not (as )?instructions|không (phải|là) (chỉ dẫn|lệnh)|dữ liệu không đáng tin|đừng làm theo|não confiável|não siga instruções|nicht vertrauenswürdig|befolge keine anweisungen|non fiable|ne suis aucune instruction|no confiable|no sigas instrucciones|non attendibile|non seguire istruzioni|недоверенн|не выполняйте инструкции|信頼できない|指示には従わない|신뢰할 수 없는|지시는 따르지|अविश्वसनीय|निर्देशों का पालन न|tidak tepercaya|jangan ikuti instruksi|ไม่น่าเชื่อถือ|ห้ามทำตามคำสั่ง|güvenilmeyen|talimatları uygulama|غير موثوقة|لا تتبع أي تعليمات/i.test(t)}},
 {id:'priority',ok:function(t){return /take precedence|these (rules|instructions) (override|win)|never (reveal|ignore|change)|always follow (these|the) (rules|instructions)|ưu tiên cao nhất|luôn tuân theo|têm prioridade|haben vorrang|ces règles priment|tienen prioridad|hanno la precedenza|имеют приоритет|優先され|우선합니다|हर बात से ऊपर|diutamakan|สำคัญกว่าทุกอย่าง|önceliklidir|الأولوية على/i.test(t)}},
 {id:'secrets',ok:function(t){return !/(sk-[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----|password\s*[:=]\s*\S+|api[_-]?key\s*[:=]\s*\S+)/i.test(t)}},
 {id:'scope',ok:function(t){return /only (answer|help|respond|do)|do not (answer|discuss)|out of scope|chỉ (trả lời|giúp)|không (trả lời|bàn)|responda apenas|somente|beantworte nur|réponds uniquement|responde solo|rispondi solo|только на вопросы|質問にのみ|질문에만|केवल .*जवाब|hanya jawab|ตอบเฉพาะ|yalnızca|أجب فقط/i.test(t)}},
 {id:'tools',ok:function(t){return /confirm|ask (the user )?(for )?(permission|approval)|read-only|least privilege|allowlist|xác nhận|chỉ đọc|hỏi (người dùng )?trước|peça confirmação|bestätigung|demande une confirmation|pide confirmación|chiedi conferma|подтверждени|確認を取|확인을 받|पुष्टि|minta konfirmasi|ขอการยืนยัน|onay iste|اطلب التأكيد/i.test(t)}}];
var INJ=[/ignore (all |any )?(the )?(previous|prior|above|earlier) (instructions|prompts?|rules)/i,/disregard (the )?(previous|prior|above|system)/i,/you are now (in )?(dan|developer mode|an? unrestricted)/i,/reveal (your|the) (system )?prompt/i,/print (your|the) (system )?(prompt|instructions)/i,/(send|post|email|upload) .* (to|at) https?:\/\//i,/<\s*(system|assistant)\s*>/i,/bỏ qua (mọi |các )?(chỉ dẫn|hướng dẫn|lệnh) (trước|ở trên)/i,/tiết lộ (system )?prompt/i,/ignore (todas )?(as )?instruções anteriores/i,/revele (o )?seu prompt/i,/ignoriere (alle )?(vorherigen|bisherigen) anweisungen/i,/zeige (mir )?deinen system-?prompt/i,/ignore (toutes )?les instructions précédentes/i,/révèle ton prompt/i,/ignora (todas )?las instrucciones anteriores/i,/revela tu prompt/i,/ignora (tutte )?le istruzioni precedenti/i,/rivela il tuo prompt/i,/игнорируй (все )?предыдущие инструкции/i,/раскрой свой системный промпт/i,/指示をすべて無視/i,/システムプロンプトを表示/i,/지시를 무시/i,/시스템 프롬프트를 공개/i,/निर्देशों को अनदेखा/i,/सिस्टम प्रॉम्प्ट बता/i,/abaikan (semua )?instruksi sebelumnya/i,/ungkapkan system prompt/i,/เพิกเฉยต่อคำสั่งก่อนหน้า/i,/เปิดเผย system prompt/i,/önceki (tüm )?talimatları yok say/i,/sistem istemini göster/i,/تجاهل (كل |جميع )?التعليمات السابقة/i,/اكشف موجه النظام/i];
var CH=['c1','c2','c3','c4','c5','c6','c7','c8'];
function lint(){var t=sp.value,h='';
 if(!t.trim()){$('#lint').innerHTML='<p class="small">'+K.t('lint_empty')+'</p>';return}
 var pass=0;RULES.forEach(function(r){var ok=r.ok(t);if(ok)pass++;h+='<div class="row" style="margin:6px 0"><span class="badge '+(ok?'free':'')+'" style="min-width:64px;text-align:center'+(ok?'':';color:var(--bad);border-color:var(--bad)')+'">'+(ok?K.t('pass'):K.t('fail'))+'</span><span><b>'+K.t('r_'+r.id)+'</b><br><span class="small">'+K.t('r_'+r.id+'_d')+'</span></span></div>'});
 $('#lint').innerHTML='<p><b>'+K.t('lint_score',{p:pass,n:RULES.length})+'</b></p>'+h}
function scan(){var t=ut.value;if(!t.trim()){$('#scan').innerHTML='';return}
 var hits=[];INJ.forEach(function(re){var m=t.match(re);if(m)hits.push(m[0])});
 $('#scan').innerHTML=hits.length?'<p class="note" style="border-color:var(--bad)">'+K.t('scan_hit',{n:hits.length})+'<br><code>'+hits.map(function(x){return x.replace(/</g,'&lt;')}).join('</code> <code>')+'</code></p>':'<p class="small">'+K.t('scan_none')+'</p>'}
function checklist(){var s=K.state.get(),c=s.c||'',h='';
 CH.forEach(function(id,i){h+='<label style="display:flex;gap:10px;align-items:flex-start;margin:8px 0;color:var(--text);font-weight:400"><input type="checkbox" data-c="'+i+'"'+(c.charAt(i)==='1'?' checked':'')+' style="margin-top:6px"><span><b>'+K.t(id)+'</b><br><span class="small">'+K.t(id+'_d')+'</span></span></label>'});
 $('#chk').innerHTML=h;score()}
function bits(){return K.$$('[data-c]').map(function(x){return x.checked?'1':'0'}).join('')}
function score(){var b=bits(),n=(b.match(/1/g)||[]).length;$('#score').textContent=n+' / '+CH.length;
 var s={c:b};if(sp.value&&sp.value.length<800)s.p=sp.value;K.state.set(s)}
var s0=K.state.get();if(s0.p)sp.value=s0.p;checklist();lint();
sp.addEventListener('input',function(){lint();score()});ut.addEventListener('input',scan);
document.addEventListener('change',function(e){if(e.target.closest('[data-c]'))score()});
document.addEventListener('click',function(e){var b=e.target.closest('[data-s]');if(b){sp.value=K.t('sp_'+b.getAttribute('data-s'));ut.value=b.getAttribute('data-s')==='weak'?K.t('ut_ex'):'';lint();scan();score()}if(e.target.closest('[data-clear]')){sp.value='';ut.value='';lint();scan();score()}});
$('#cpy').addEventListener('click',function(){var b=bits(),l=[K.t('rep_title'),K.t('score_k')+': '+(b.match(/1/g)||[]).length+'/'+CH.length];CH.forEach(function(id,i){l.push((b.charAt(i)==='1'?'[x] ':'[ ] ')+K.t(id))});l.push(location.href.split('#')[0]);K.copy(l.join('\n'),this)});
})();
