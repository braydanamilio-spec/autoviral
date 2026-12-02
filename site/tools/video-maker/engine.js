/* Canvas scene renderer: pure function draw(ctx,W,H,scene,p,theme,wm) ; p = 0..1 progress in scene.
   Mirrors the repo's scene-JSON idea (hook/point/stat/cta) with themes ported from render/templates/themes.py. */
window.THEMES={
 neon:{bg:"#0a0e1a",bg2:"#16213a",acc:"#22d3ee",hi:"#facc15",ink:"#e6edf7",dim:"#5a6987",font:"system-ui,Segoe UI,Arial,sans-serif"},
 sunrise:{bg:"#1c0e26",bg2:"#6e263a",acc:"#ff8a65",hi:"#ffd56e",ink:"#fff0e8",dim:"#a0788c",font:"ui-rounded,system-ui,sans-serif"},
 matrix:{bg:"#030c06",bg2:"#00281a",acc:"#00ff78",hi:"#beff3c",ink:"#c8ffd7",dim:"#28784c",font:"ui-monospace,Menlo,Consolas,monospace"},
 paper:{bg:"#f4eee0",bg2:"#ebe2cc",acc:"#1a56a0",hi:"#cd7600",ink:"#222028",dim:"#968e7d",font:"Georgia,serif",light:1},
 candy:{bg:"#fce8f0",bg2:"#f0dcfa",acc:"#8c46dc",hi:"#e69600",ink:"#321e46",dim:"#b092b0",font:"ui-rounded,system-ui,sans-serif",light:1},
 ember:{bg:"#0e0808",bg2:"#5a1408",acc:"#ff7828",hi:"#ffd250",ink:"#ffeee1",dim:"#8c6258",font:"system-ui,Arial,sans-serif"}
};
(function(){
function ease(x){return x<0?0:x>1?1:1-Math.pow(1-x,3);}
function wrap(ctx,text,maxW){var w=String(text).split(/\s+/),lines=[],cur="";w.forEach(function(x){var tr=cur?cur+" "+x:x;if(ctx.measureText(tr).width>maxW&&cur){lines.push(cur);cur=x;}else cur=tr;});if(cur)lines.push(cur);return lines;}
function fit(ctx,text,maxW,maxLines,size,min,weight,font){var s=size,L;for(;s>=min;s-=2){ctx.font=weight+" "+s+"px "+font;L=wrap(ctx,text,maxW);if(L.length<=maxLines)return{size:s,lines:L};}ctx.font=weight+" "+min+"px "+font;L=wrap(ctx,text,maxW).slice(0,maxLines);return{size:min,lines:L};}
function bg(ctx,W,H,th,tt){var g=ctx.createLinearGradient(0,0,W*.4,H);g.addColorStop(0,th.bg);g.addColorStop(1,th.bg2);ctx.fillStyle=g;ctx.fillRect(0,0,W,H);
 ctx.strokeStyle=th.light?"rgba(0,0,0,.05)":"rgba(255,255,255,.04)";ctx.lineWidth=1;var s=Math.round(W/15),off=(tt*8)%s;for(var x=-off;x<W;x+=s){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke();}for(var y=-off;y<H;y+=s){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke();}}
function rr(ctx,x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.arcTo(x+w,y,x+w,y+h,r);ctx.arcTo(x+w,y+h,x,y+h,r);ctx.arcTo(x,y+h,x,y,r);ctx.arcTo(x,y,x+w,y,r);ctx.closePath();}
window.drawScene=function(ctx,W,H,sc,p,idx,total,th,wmText,tt){
 var v=H>W,m=Math.round(W*.07),u=W/720,font=th.font;bg(ctx,W,H,th,tt);
 // progress bar + HUD
 ctx.fillStyle=th.dim;ctx.globalAlpha=.35;ctx.fillRect(m,m*.7,W-2*m,6*u);ctx.globalAlpha=1;ctx.fillStyle=th.acc;ctx.fillRect(m,m*.7,(W-2*m)*((idx+p)/total),6*u);
 var a=ease(p*5),cx=W/2,top=v?H*.22:H*.2;ctx.textAlign="center";ctx.textBaseline="alphabetic";
 var body=sc.text||"",title=sc.title||"";
 if(sc.type==="cta"){
  ctx.globalAlpha=a;var f=fit(ctx,title,W-2*m,3,78*u,40*u,"800",font);ctx.fillStyle=th.ink;ctx.font="800 "+f.size+"px "+font;var y=H*.34;f.lines.forEach(function(l){ctx.fillText(l,cx,y);y+=f.size*1.15;});
  ctx.fillStyle=th.acc;ctx.font="700 "+(44*u)+"px "+font;ctx.fillText(sc.sub||"",cx,y+30*u);
  var bw=W-4*m,bh=96*u,by=y+90*u;ctx.fillStyle=th.hi;rr(ctx,m*2,by,bw,bh,bh/2);ctx.fill();ctx.fillStyle=th.light?"#fff":"#111";ctx.font="800 "+(38*u)+"px "+font;ctx.fillText(sc.btn||"",cx,by+bh*.65);
  ctx.globalAlpha=1;
 } else if(sc.type==="stat"){
  var big=sc.big||"";ctx.globalAlpha=a;var sc2=.6+.4*ease(p*3);ctx.save();ctx.translate(cx,H*.4);ctx.scale(sc2,sc2);var f2=fit(ctx,big,W-2*m,1,220*u,70*u,"900",font);ctx.font="900 "+f2.size+"px "+font;ctx.fillStyle=th.hi;ctx.shadowColor=th.hi;ctx.shadowBlur=th.light?0:30*u;ctx.fillText(big,0,0);ctx.restore();ctx.shadowBlur=0;
  var f3=fit(ctx,body,W-2*m,4,56*u,30*u,"700",font);ctx.fillStyle=th.ink;ctx.font="700 "+f3.size+"px "+font;var y3=H*.5;f3.lines.forEach(function(l){ctx.fillText(l,cx,y3);y3+=f3.size*1.25;});ctx.globalAlpha=1;
 } else {
  var isHook=sc.type==="hook";
  if(title){var f4=fit(ctx,title,W-2*m,isHook?4:2,(isHook?92:64)*u,38*u,"800",font);ctx.globalAlpha=a;ctx.fillStyle=isHook?th.hi:th.acc;ctx.font="800 "+f4.size+"px "+font;var y4=top+f4.size;f4.lines.forEach(function(l){ctx.fillText(l,cx,y4+(1-a)*30*u);y4+=f4.size*1.15;});top=y4;}
  var f5=fit(ctx,body,W-2*m,v?8:5,(isHook?50:54)*u,28*u,"600",font);ctx.font="600 "+f5.size+"px "+font;
  // card with caption words revealed progressively
  var words=body.split(/\s+/),shown=Math.max(1,Math.ceil(words.length*Math.min(1,p*1.6))),txt=words.slice(0,shown).join(" ");
  var lines=wrap(ctx,txt,W-2*m-60*u),full=f5.lines.length,ch=full*f5.size*1.3+60*u,cy=Math.max(top+40*u,H*.4);
  ctx.globalAlpha=a;ctx.fillStyle=th.light?"rgba(255,255,255,.75)":"rgba(255,255,255,.07)";rr(ctx,m,cy,W-2*m,ch,28*u);ctx.fill();ctx.strokeStyle=th.acc;ctx.globalAlpha=a*.5;ctx.lineWidth=2*u;ctx.stroke();ctx.globalAlpha=a;
  ctx.fillStyle=th.ink;ctx.textAlign="left";var yy=cy+30*u+f5.size;lines.forEach(function(l){ctx.fillText(l,m+30*u,yy);yy+=f5.size*1.3;});ctx.textAlign="center";ctx.globalAlpha=1;
  // mascot dot pulse
  ctx.fillStyle=th.acc;ctx.beginPath();ctx.arc(cx,cy+ch+60*u,10*u*(1+.25*Math.sin(tt*6)),0,7);ctx.fill();
 }
 // watermark
 ctx.textAlign="center";ctx.font="600 "+(24*u)+"px "+font;ctx.fillStyle=th.light?"rgba(0,0,0,.55)":"rgba(255,255,255,.6)";ctx.fillText(wmText,cx,H-(v?H*.045:H*.05));
};
})();
