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
 ctx.strokeStyle=th.light?"rgba(0,0,0,.05)":"rgba(255,255,255,.04)";ctx.lineWidth=1;var s=Math.round(Math.min(W,H)/15),off=(tt*8)%s;for(var x=-off;x<W;x+=s){ctx.beginPath();ctx.moveTo(x,0);ctx.lineTo(x,H);ctx.stroke();}for(var y=-off;y<H;y+=s){ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke();}}
function rr(ctx,x,y,w,h,r){ctx.beginPath();ctx.moveTo(x+r,y);ctx.arcTo(x+w,y,x+w,y+h,r);ctx.arcTo(x+w,y+h,x,y+h,r);ctx.arcTo(x,y+h,x,y,r);ctx.arcTo(x,y,x+w,y,r);ctx.closePath();}
/* AI Step Guide mark (brand/final3/logo/mark-dark.svg, 120-unit grid) drawn natively: no image load, no network. */
function mark(ctx,cx,y,s){var k=s/100,x0=cx-s/2;ctx.save();ctx.translate(x0-10*k,y-10*k);ctx.scale(k,k);
 var g=ctx.createLinearGradient(10,110,110,10);g.addColorStop(0,"#00f3ff");g.addColorStop(1,"#6d7dff");ctx.fillStyle=g;rr(ctx,10,10,100,100,26);ctx.fill();
 ctx.fillStyle="#fff";[[20,78],[38,63],[56,48]].forEach(function(b){rr(ctx,b[0],b[1],34,13,4);ctx.fill();});
 ctx.beginPath();ctx.moveTo(90,19);ctx.lineTo(92.18,27.82);ctx.lineTo(101,30);ctx.lineTo(92.18,32.18);ctx.lineTo(90,41);ctx.lineTo(87.82,32.18);ctx.lineTo(79,30);ctx.lineTo(87.82,27.82);ctx.closePath();ctx.fill();ctx.restore();}
window.drawScene=function(ctx,W,H,sc,p,idx,total,th,wmText,tt){
 var v=H>W,m=Math.round(W*.07),u=Math.min(W,H)/720,font=th.font;bg(ctx,W,H,th,tt);
 ctx.fillStyle=th.dim;ctx.globalAlpha=.35;ctx.fillRect(m,m*.5,W-2*m,6*u);ctx.globalAlpha=1;ctx.fillStyle=th.acc;ctx.fillRect(m,m*.5,(W-2*m)*((idx+p)/total),6*u);
 var a=ease(p*5),cx=W/2,top=v?H*.22:H*.2;ctx.textAlign="center";ctx.textBaseline="alphabetic";
 var body=sc.text||"",title=sc.title||"";
 if(sc.type==="cta"){
  ctx.globalAlpha=a;var ms=v?130*u:80*u,my=v?H*.13:H*.1;mark(ctx,cx,my,ms);
  var f=fit(ctx,title,W-2*m,v?3:2,78*u,40*u,"800",font);ctx.fillStyle=th.ink;ctx.font="800 "+f.size+"px "+font;var y=my+ms+(v?90*u:62*u);f.lines.forEach(function(l){ctx.fillText(l,cx,y);y+=f.size*1.15;});
  ctx.fillStyle=th.acc;ctx.font="700 "+(44*u)+"px "+font;ctx.fillText(sc.sub||"",cx,y+10*u);
  var bw=Math.min(W-4*m,760*u),bh=(v?96:84)*u,by=y+(v?60:44)*u;ctx.fillStyle=th.hi;rr(ctx,cx-bw/2,by,bw,bh,bh/2);ctx.fill();ctx.fillStyle=th.light?"#fff":"#111";var fb=fit(ctx,sc.btn||"",bw-40*u,1,38*u,22*u,"800",font);ctx.font="800 "+fb.size+"px "+font;ctx.fillText(fb.lines[0]||"",cx,by+bh*.64);
  ctx.globalAlpha=1;
 } else if(sc.type==="stat"){
  var big=sc.big||"";ctx.globalAlpha=a;var sc2=.6+.4*ease(p*3);ctx.save();ctx.translate(cx,H*.4);ctx.scale(sc2,sc2);var f2=fit(ctx,big,W-2*m,1,220*u,70*u,"900",font);ctx.font="900 "+f2.size+"px "+font;ctx.fillStyle=th.hi;ctx.shadowColor=th.hi;ctx.shadowBlur=th.light?0:30*u;ctx.fillText(big,0,0);ctx.restore();ctx.shadowBlur=0;
  var f3=fit(ctx,body,W-2*m,v?4:3,56*u,30*u,"700",font);ctx.fillStyle=th.ink;ctx.font="700 "+f3.size+"px "+font;var y3=H*.5;f3.lines.forEach(function(l){ctx.fillText(l,cx,y3);y3+=f3.size*1.25;});ctx.globalAlpha=1;
 } else {
  var isHook=sc.type==="hook";
  if(title){var f4=fit(ctx,title,W-2*m,v?(isHook?4:2):(isHook?2:1),(isHook?(v?92:72):(v?64:56))*u,34*u,"800",font);ctx.globalAlpha=a;ctx.fillStyle=isHook?th.hi:th.acc;ctx.font="800 "+f4.size+"px "+font;var y4=top+f4.size;f4.lines.forEach(function(l){ctx.fillText(l,cx,y4+(1-a)*30*u);y4+=f4.size*1.15;});top=y4;}
  var f5=fit(ctx,body,W-2*m-60*u,v?8:3,(isHook?50:54)*u*(v?1:.85),26*u,"600",font);ctx.font="600 "+f5.size+"px "+font;
  /* wrap the FULL text once so lines never reflow while words are revealed */
  var lines=f5.lines,wordsTotal=lines.reduce(function(n,l){return n+l.split(/\s+/).length},0),reveal=Math.max(1,Math.ceil(wordsTotal*Math.min(1,p*1.6)));
  var ch=lines.length*f5.size*1.3+60*u,cy=Math.max(top+40*u,H*.4);
  ctx.globalAlpha=a;ctx.fillStyle=th.light?"rgba(255,255,255,.75)":"rgba(255,255,255,.07)";rr(ctx,m,cy,W-2*m,ch,28*u);ctx.fill();ctx.strokeStyle=th.acc;ctx.globalAlpha=a*.5;ctx.lineWidth=2*u;ctx.stroke();ctx.globalAlpha=a;
  var rtl=window.LANG==="ar";ctx.fillStyle=th.ink;ctx.direction=rtl?"rtl":"ltr";ctx.textAlign=rtl?"right":"left";var tx=rtl?W-m-30*u:m+30*u,yy=cy+30*u+f5.size,left=reveal;lines.forEach(function(l){if(left<=0)return;var ws=l.split(/\s+/);ctx.fillText(ws.slice(0,left).join(" "),tx,yy);left-=ws.length;yy+=f5.size*1.3;});ctx.direction="ltr";ctx.textAlign="center";ctx.globalAlpha=1;
  ctx.fillStyle=th.acc;ctx.beginPath();ctx.arc(cx,cy+ch+40*u,10*u*(1+.25*Math.sin(tt*6)),0,7);ctx.fill();
 }
 ctx.textAlign="center";ctx.font="600 "+(24*u)+"px "+font;ctx.fillStyle=th.light?"rgba(0,0,0,.55)":"rgba(255,255,255,.6)";ctx.fillText(wmText,cx,H-(v?H*.045:H*.05));
};
})();
