(function(){var K=AppKit,$=K.$,ta=$('#txt'),tm=$('#tmp');
var CAND=['c1','c2','c3','c4','c5','c6'].map(function(k){return K.t(k)}),LOG=[4.0,3.2,2.5,1.6,1.3,-0.5];
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;')}
function draw(){var t=ta.value,ps=K.pieces(t.slice(0,20000)),n=0;ps.forEach(function(p){n+=p.n});
 $('#kTok').textContent='≈ '+K.num(n);$('#kChr').textContent=K.num(t.length);$('#kRat').textContent=n?K.num(t.length/n,1):'–';
 var shown=ps.slice(0,1500);$('#toks').innerHTML=shown.map(function(p,i){return '<span class="tk k'+p.k+' c'+(i%5)+'" title="'+(p.n>1?K.t('tok_many',{n:p.n}):K.t('tok_one'))+'">'+esc(p.t)+(p.n>1?'<sup>'+p.n+'</sup>':'')+'</span>'}).join('')+(ps.length>1500?'<span class="small"> … +'+K.num(ps.length-1500)+'</span>':'')||'<span class="small">'+K.t('empty')+'</span>';
 save()}
function temp(){var T=+tm.value,pr=K.softmax(LOG,T);$('#tmpV').textContent=T.toFixed(1);
 $('#probs').innerHTML=CAND.map(function(c,i){var p=pr[i]*100;return '<div class="pr"><span>'+esc(c)+'</span><div class="bar"><i style="width:'+p.toFixed(1)+'%"></i></div><b>'+K.num(p,1)+'%</b></div>'}).join('');save();return pr}
function sample(){var pr=temp(),cnt=CAND.map(function(){return 0});for(var j=0;j<20;j++){var r=Math.random(),a=0;for(var i=0;i<pr.length;i++){a+=pr[i];if(r<=a||i===pr.length-1){cnt[i]++;break}}}
 $('#smpOut').textContent=K.t('sample_res')+' '+CAND.map(function(c,i){return cnt[i]?c+' ×'+cnt[i]:''}).filter(Boolean).join(', ')}
function save(){var s={T:tm.value};if(ta.value.length<1200)s.t=ta.value;K.state.set(s)}
var s0=K.state.get();ta.value=s0.t!=null?s0.t:K.t(K.lang==='en'?'ex1_text':'ex2_text');if(s0.T)tm.value=s0.T;
draw();temp();
ta.addEventListener('input',K.debounce(draw,80));tm.addEventListener('input',temp);
document.addEventListener('click',function(e){var b=e.target.closest('[data-x]');if(b){ta.value=K.t('ex'+b.getAttribute('data-x')+'_text');draw()}if(e.target.closest('[data-clear]')){ta.value='';draw();ta.focus()}});
$('#smp').addEventListener('click',sample);

/* hand current values to the "Continue with" links */
K.next(function(){var t=ta.value,o=t.length<1200?{t:t}:{};return {'ai-token-counter':o,'context-window-checker':t.length<1200?{t:t}:{n:K.estimate(t)}}});
})();
