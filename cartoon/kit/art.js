// art.js: cut-out puppet kit. Original characters, inked by code on a 2D canvas.
const W=1920,H=1080,TAU=Math.PI*2; let X, T=0;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),lerp=(a,b,k)=>a+(b-a)*k,seg=(t,a,b)=>cl((t-a)/(b-a)),es=x=>{x=cl(x);return x*x*(3-2*x)},eo=x=>1-Math.pow(1-cl(x),3);
const hs=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const INK='#120c0a';
function path(P,closed=true,c=.5){ const p=new Path2D(),n=P.length,g=i=>closed?P[(i+n)%n]:P[cl(i,0,n-1)]; p.moveTo(...P[0]); for(let i=0;i<(closed?n:n-1);i++){const a=g(i-1),b=g(i),d=g(i+1),e=g(i+2),k=c/3; p.bezierCurveTo(b[0]+(d[0]-a[0])*k,b[1]+(d[1]-a[1])*k,d[0]-(e[0]-b[0])*k,d[1]-(e[1]-b[1])*k,d[0],d[1]);} if(closed)p.closePath(); return p; }
const poly=P=>path(P,true,0);
// brush stroke: thick in the middle, tapering at both ends
function ink(P,w=6,o={}){ const S=[],n=P.length; for(let i=0;i<n-1;i++){const a=P[Math.max(0,i-1)],b=P[i],d=P[i+1],e=P[Math.min(n-1,i+2)],m=o.c??.5; for(let k=0;k<8;k++){const u=k/8,u2=u*u,u3=u2*u,f=q=>(2*u3-3*u2+1)*b[q]+(u3-2*u2+u)*m*(d[q]-a[q])+(-2*u3+3*u2)*d[q]+(u3-u2)*m*(e[q]-b[q]); S.push([f(0),f(1)]);}} S.push(P[n-1]);
  const L=[],R=[],N=S.length; for(let i=0;i<N;i++){const a=S[Math.max(0,i-1)],b=S[Math.min(N-1,i+1)],dx=b[0]-a[0],dy=b[1]-a[1],d=Math.hypot(dx,dy)||1,u=i/(N-1),q=w/2*(o.flat?1:(.35+.65*Math.pow(Math.sin(Math.PI*cl(u*.92+.06)),.6))); L.push([S[i][0]-dy/d*q,S[i][1]+dx/d*q]);R.unshift([S[i][0]+dy/d*q,S[i][1]-dx/d*q]);}
  X.fillStyle=o.col||INK; X.beginPath(); for(const p of [...L,...R])X.lineTo(...p); X.closePath(); X.fill(); if(o.flat)for(const p of [S[0],S[N-1]]){X.beginPath();X.arc(p[0],p[1],w/2,0,TAU);X.fill();} }
function shp(p,fill,w=7,col=INK){ if(!(p instanceof Path2D))p=path(p); if(fill){X.fillStyle=fill;X.fill(p);} if(w){X.strokeStyle=col;X.lineWidth=w;X.lineJoin='round';X.lineCap='round';X.stroke(p);} return p; }
const clip=(p,f)=>{X.save();X.clip(p);f();X.restore();};
const R=(x,y,w,h)=>poly([[x,y],[x+w,y],[x+w,y+h],[x,y+h]]);
const E=(x,y,a,b=a,r=0)=>{const p=new Path2D();p.ellipse(x,y,Math.max(.1,a),Math.max(.1,b),r,0,TAU);return p;};
const at=(x,y,f,o={})=>{X.save();X.translate(x,y);if(o.r)X.rotate(o.r);if(o.s!=null)X.scale(o.fx?-o.s:o.s,o.s);f();X.restore();};
function grad(x0,y0,x1,y1,...s){const g=X.createLinearGradient(x0,y0,x1,y1);s.forEach((c,i)=>g.addColorStop(i/(s.length-1),c));return g;}
function halo(x,y,r,c,a=1){X.save();X.globalCompositeOperation='screen';X.globalAlpha=a;const g=X.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,c);g.addColorStop(1,'rgba(0,0,0,0)');X.fillStyle=g;X.fillRect(x-r,y-r,2*r,2*r);X.restore();}
const wig=(i,a)=>(hs(i)-.5)*2*a;
// ---------------- head: one drawing for front..3/4. turn -1..1, units: half-width = 1 ----------------
const FACE={ // brow angle, brow height, upper lid 0..1, lower lid, pupil size
  flat:{b:.05,bh:0,u:.42,l:.12,p:1}, worry:{b:-.55,bh:-.12,u:.12,l:.05,p:.8}, grim:{b:.5,bh:.12,u:.34,l:.14,p:.85}, sly:{b:.2,bh:.02,u:.5,l:.26,p:1}, stare:{b:-.15,bh:-.3,u:0,l:0,p:.55}, dull:{b:-.08,bh:-.05,u:.55,l:.1,p:1} };
const mix=(a,b,k)=>Object.fromEntries(Object.keys(a).map(q=>[q,lerp(a[q],b[q],k)]));
function head(o){ const t=o.turn||0,F=typeof o.f==='string'?FACE[o.f]:o.f,sk=o.skin||'#ead9c3',sh=o.shade||'rgba(60,38,60,.38)',hw=o.w||1,hh=o.h||1,lw=.062,[lx,ly]=o.look||[0,0],bl=o.blink||0,m=o.mouth||'frown',op=o.open||0;
  X.save();X.scale(hw,hh); const jaw=op*.12,cx=t*.36;
  const out=[[0,-1.42],[.55,-1.3],[.92,-.92],[1.0,-.4],[.95-.06*Math.max(0,t),.12],[.86+.03*t,.55],[.6+.1*t,1.05+jaw],[.26+.14*t,1.4+jaw],[-.02+.17*t,1.46+jaw],[-.28+.14*t,1.38+jaw],[-.6+.06*t,1.0+jaw],[-.88+.03*t,.5],[-.95-.06*Math.min(0,t),.12],[-1.0,-.4],[-.92,-.92],[-.55,-1.3]];
  if(o.back)o.back();
  for(const k of[-1,1]){ if(k*t>.25)continue; const ex=k*(.98-Math.abs(t)*.28); at(ex,.06,()=>{X.scale(k,1);shp([[-.05,-.3],[.12,-.42],[.3,-.3],[.27,.02],[.16,.2],[.08,.36],[-.05,.28]],sk,lw);ink([[.04,-.2],[.15,-.28],[.2,-.12],[.1,0],[.13,.1],[.05,.16]],lw*.75);clip(path([[-.05,-.3],[.12,-.42],[.3,-.3],[.27,.02],[.16,.2],[.08,.36],[-.05,.28]]),()=>{X.fillStyle=sh;X.fillRect(-1,-1,2,1.02)});}); }
  const p=path(out); shp(p,sk,0);
  clip(p,()=>{ X.fillStyle=sh; const y=o.shadeY??.18; X.fill(path([[-1.3,-1.8],[1.3,-1.8],[1.3,y-.05],[.62+cx,y+.1],[.3+cx,y+.02],[cx,y+.16],[-.35+cx,y-.02],[-.7+cx,y+.06],[-1.3,y+.2]],true,.5)); X.fill(path([[-1.3,.6],[-.78,.7],[-.5+.1*t,1.05],[-.1+.1*t,1.32],[.4,1.6],[-1.3,1.9]])); if(o.lit){X.globalCompositeOperation='screen';X.fillStyle=o.lit;X.fillRect(-2,-2,4,4);} });
  shp(p,null,lw*1.5);
  // brow and cheek creases
  for(let i=0;i<3;i++)ink([[cx-.42+wig(i,.06),-.78+i*.12-F.bh*-.25],[cx-.05,-.83+i*.12+F.bh*.2],[cx+.36+wig(i+5,.08),-.78+i*.12]],.026);
  // eyes
  for(const k of[-1,1]){ const far=cl(k*t),sq=1-far*.38,ex=cx+k*(.43-.05*Math.abs(t)-far*.04),ey=-.1,rx=.335*sq,ry=.235; const e=path([[-rx,.02],[-rx*.62,-ry*.82],[0,-ry],[rx*.66,-ry*.78],[rx,.03],[rx*.6,ry*.78],[0,ry],[-rx*.6,ry*.8]].map(q=>[q[0]+ex,q[1]+ey]));
    shp(e,'#fbf7ee',0); const u=lerp(F.u,1.02,bl),l=F.l; clip(e,()=>{ X.fillStyle='rgba(40,30,60,.16)';X.fill(E(ex,ey-ry*.9,rx*1.2,ry*.7)); const pr=.062*F.p; X.fillStyle=INK; X.fill(E(ex+lx*rx*.62,ey+ly*ry*.55+(u-.3)*ry*.35,pr*1.15,pr)); X.fillStyle=sk; const a=F.b*k*.12,uy=ey-ry+u*ry*2; X.fill(poly([[ex-rx-.1,ey-ry-.2],[ex+rx+.1,ey-ry-.2],[ex+rx+.1,uy-a],[ex-rx-.1,uy+a]])); X.fillStyle=sh; X.fill(poly([[ex-rx-.1,ey-ry-.2],[ex+rx+.1,ey-ry-.2],[ex+rx+.1,uy-a],[ex-rx-.1,uy+a]])); ink([[ex-rx-.05,uy+a],[ex,uy-.01],[ex+rx+.05,uy-a]],.055,{flat:1}); X.fillStyle=sk; X.fillRect(ex-rx-.1,ey+ry-l*ry*1.6,rx*2+.2,.4); ink([[ex-rx-.05,ey+ry-l*ry*1.6],[ex+rx+.05,ey+ry-l*ry*1.6]],.035,{flat:1}); });
    shp(e,null,lw*.8); ink([[ex-rx*.7,ey+ry+.07],[ex,ey+ry+.12],[ex+rx*.75,ey+ry+.05]],.03); ink([[ex-rx*.4,ey+ry+.15],[ex+rx*.45,ey+ry+.14]],.02);
    const by=ey-ry-.11+F.bh*.5, ang=F.b*k*-.22, bw=rx*1.12, bt=o.browT||.1; X.fillStyle=o.browCol||o.hair||'#2c1c16'; const inn=-k*bw,ou=k*bw; X.fill(path([[ex+inn,by-ang*-1+bt*.55],[ex+inn,by+ang-bt*.6],[ex+k*bw*.2,by-bt*.85+ang*.2],[ex+ou,by-ang*.9],[ex+k*bw*.2,by+bt*.35+ang*.2]].map(q=>[q[0],q[1]]),true,.4)); }
  if(o.glasses){ X.strokeStyle='#1c1210';X.lineWidth=.075; for(const k of[-1,1]){const far=cl(k*t),q=1-far*.36,ex=cx+k*(.44-.05*Math.abs(t)-far*.03),g=path([[-.4,-.27],[0,-.31],[.4,-.27],[.42,.02],[.32,.3],[0,.34],[-.32,.3],[-.42,.02]].map(v=>[ex+v[0]*q,-.07+v[1]]),true,.7); X.fillStyle='rgba(190,220,215,.10)';X.fill(g); clip(g,()=>{X.fillStyle='rgba(255,255,255,.13)';X.fill(poly([[ex-.1+.2*lx,-.5],[ex+.08+.2*lx,-.5],[ex-.14+.2*lx,.4],[ex-.3+.2*lx,.4]]))}); X.stroke(g);} ink([[cx-.07,-.12],[cx,-.17],[cx+.07,-.12]],.07,{flat:1}); for(const k of[-1,1])if(k*t<=.25)ink([[cx+k*.84,-.14],[k*(.97-.2*Math.abs(t)),-.1]],.07,{flat:1}); }
  // nose
  const nd=t<0?-1:1,nx=cx+t*.12; ink([[nx-nd*.02,-.12],[nx+nd*.09,.14],[nx+nd*.17,.38],[nx+nd*.15,.5],[nx,.53]],.05); ink([[nx-nd*.05,.54],[nx-nd*.17,.52],[nx-nd*.2,.42],[nx-nd*.13,.34]],.042); ink([[nx-nd*.1,.49],[nx-nd*.02,.47]],.04);
  if(o.stache){ X.fillStyle=o.hair; const s=path([[cx-.42,.86],[cx-.3,.68],[cx-.06,.62],[cx+.1,.62],[cx+.32,.68],[cx+.44,.86],[cx+.2,.8],[cx,.78],[cx-.2,.8]]);X.fill(s);shp(s,null,.03); }
  // nasolabial folds and mouth
  ink([[cx-.27,.5],[cx-.4,.68],[cx-.42,.8]],.03);ink([[cx+.28,.5],[cx+.4,.68],[cx+.41,.8]],.03);
  const my=.95+jaw*.4,mw=o.mw||.3; if(op>.08){ const q=path([[cx-mw*(.75+.2*(1-op)),my-.02],[cx,my-.07],[cx+mw*(.8+.2*(1-op)),my-.02],[cx+mw*.62,my+op*.24],[cx,my+op*.32],[cx-mw*.62,my+op*.24]]); shp(q,'#4a1c22',0); clip(q,()=>{X.fillStyle='#f3ead9';X.fillRect(cx-mw,my-.12,mw*2,.05+.07*op);X.fillStyle='#a4535a';X.fill(E(cx,my+op*.34,mw*.5,op*.13));}); shp(q,null,.045); }
  else if(m==='teeth'){ const q=path([[cx-.42,my-.1],[cx,my-.13],[cx+.42,my-.12],[cx+.46,my+.06],[cx+.1,my+.12],[cx-.3,my+.15],[cx-.45,my+.05]]); shp(q,'#f6f0e2',.05); clip(q,()=>{ink([[cx-.45,my+.02],[cx,my-.01],[cx+.45,my-.01]],.03,{flat:1});for(let i=-3;i<4;i++)ink([[cx+i*.12,my-.14],[cx+i*.125,my+.14]],.018,{flat:1});}); }
  else ink(m==='smirk'?[[cx-.24,my+.03],[cx+.05,my+.04],[cx+.3,my-.09]]:m==='line'?[[cx-.27,my],[cx+.02,my-.015],[cx+.27,my+.01]]:[[cx-.29,my+.07],[cx-.02,my-.05],[cx+.27,my+.07]],.055);
  ink([[cx-.12,my+.2+jaw*.4],[cx+.02,my+.23+jaw*.4],[cx+.13,my+.19+jaw*.4]],.026);
  if(o.sweat)for(const[a,b,s]of[[-.74,-.5,1],[.72,-.62,.8],[-.72,.32,.9],[.66,.42,.7]]){const y=b+.1*((T*.35+a*3)%1+1)%1*.6;ink([[a,y],[a-.04*s,y+.1*s],[a+.01,y+.15*s],[a+.045*s,y+.1*s],[a+.01,y+.05*s]],.022,{col:'rgba(255,255,255,.9)'});}
  if(o.front)o.front(cx,t); X.restore(); }
// hairstyles
const hairRay=c=>(cx,t)=>{ const p=path([[-1.04,.12],[-1.1,-.5],[-.98,-1.12],[-.55,-1.56],[.05,-1.68],[.65,-1.52],[1.02,-1.05],[1.08,-.45],[1.0,.12],[.88,-.12],[.86,-.55],[.62+t*.05,-.86],[.2,-.78],[-.2+t*.1,-.98],[-.45,-1.02],[-.7,-.72],[-.86,-.5],[-.88,-.1]],true,.45); shp(p,c,.075); clip(p,()=>{X.fillStyle='rgba(255,220,180,.13)';X.fill(path([[-.5,-1.55],[.3,-1.62],[.8,-1.2],[.3,-1.25],[-.3,-1.32]]));}); for(let i=0;i<6;i++)ink([[-.42+i*.06,-1.12+i*.02],[-.1+i*.13,-1.42+i*.03],[.35+i*.11,-1.3+i*.09]],.022); ink([[-.45,-1.03],[-.5,-1.3],[-.4,-1.5]],.04); };
const hairBald=c=>(cx,t)=>{for(const k of[-1,1]){ if(k*t>.3)continue; shp([[k*1.02,.2],[k*1.16,-.1],[k*1.13,-.6],[k*.98,-.85],[k*.9,-.5],[k*.92,-.1]],c,.06);} ink([[-.3,-1.44],[-.1,-1.58],[.2,-1.5]],.03);ink([[-.1,-1.44],[.15,-1.6],[.42,-1.42]],.03);};
const hairCurly=c=>()=>{const P=[];for(let i=0;i<=22;i++){const a=Math.PI*(1.05+i/22*.9)-0,b=1.14+(i%2?.13:0);P.push([Math.cos(a)*b*1.02,Math.sin(a)*b*1.35-.18]);}P.push([.92,-.2],[.8,-.7],[.4,-.92],[0,-.86],[-.4,-.95],[-.8,-.7],[-.92,-.2]);shp(P,c,.07);for(let i=0;i<7;i++)ink([[-.7+i*.22,-1.05],[-.62+i*.22,-1.2],[-.5+i*.22,-1.1]],.028);};
const hairLong=c=>()=>{shp([[-1.05,.95],[-1.2,-.1],[-1.05,-1.05],[-.5,-1.55],[.2,-1.62],[.85,-1.3],[1.15,-.6],[1.18,.3],[1.05,.95],[.9,.6],[.88,-.3],[.55,-.85],[.1,-.98],[-.35,-.85],[-.85,-.3],[-.88,.6]],c,.07);ink([[.05,-1.55],[.02,-1.25],[.08,-1.0]],.035);};
// ---------------- stick limbs ----------------
const limb=(P,w=30)=>{ink(P,w,{flat:1,c:.35,col:'#0d0908'});};
function mitt(x,y,s=1,r=0){at(x,y,()=>{X.fillStyle='#0d0908';X.fill(E(0,0,26,30));limb([[14,-6],[34,-20]],17);limb([[-8,14],[-12,34]],16);limb([[6,16],[7,38]],16);},{s,r});}
function walkLegs(x,y,s,ph){for(const k of[0,.5]){const a=(ph+k)*TAU,fx=Math.sin(a)*s*.42,lift=Math.max(0,Math.cos(a))*s*.24;limb([[x,y],[x+fx*.5+s*.1*(lift>0?1:.3),y+s*.5-lift*.5],[x+fx,y+s-lift]],s*.11);limb([[x+fx,y+s-lift],[x+fx+s*.17,y+s-lift+3]],s*.1);}}
// torso: 1970s shirt, tie, pocket protector
function torso(s,o={}){ const c=o.col||'#c9c3b0'; at(0,0,()=>{ const p=path([[-95,-20],[-172,28],[-196,150],[-182,360],[-178,640],[178,640],[184,360],[196,150],[172,28],[95,-20]],true,.45); shp(p,c,11); clip(p,()=>{X.fillStyle='rgba(45,32,58,.34)';X.fill(path([[-220,-40],[-70,10],[-110,180],[-60,330],[-120,640],[-260,640]]));X.fill(path([[30,250],[120,300],[200,260],[200,400],[90,360]])); X.fillStyle='rgba(45,32,58,.4)';X.fill(path([[-130,-40],[130,-40],[90,50],[0,84],[-90,48]]));});
  ink([[-150,170],[-120,250],[-128,330]],7);ink([[150,180],[128,250],[136,320]],7);ink([[-60,430],[0,452],[70,436]],6); if(o.tie!==0){shp([[-20,30],[22,30],[16,70],[46,300],[2,350],[-42,300],[-14,70]],o.tie||'#7d3b34',8);for(let i=0;i<4;i++)ink([[-26-i*2,130+i*48],[24+i*3,108+i*48]],7,{col:'rgba(240,210,150,.55)'});}
  shp([[-92,-24],[-14,36],[-62,96],[-118,16]],c,9);shp([[92,-24],[14,36],[62,96],[118,16]],c,9); if(o.pens!==0){shp(R(72,168,78,84),c,7);for(let i=0;i<3;i++)shp(R(82+i*21,136+i%2*8,10,46),['#a33','#2b4c7a','#222'][i],4);} ink([[0,360],[2,630]],5); },{s}); }
const blinkAt=(t,s=0)=>{const q=((t+s)*.31)%1;return q<.035?Math.sin(q/.035*Math.PI):0;};
// ---------------- props ----------------
function cabinet(x,y,w,h,i,o={}){ const c=o.col||['#54706c','#7a6a4c','#5b6478'][i%3]; at(x,y,()=>{ if(o.side){X.fillStyle=c;const p=poly([[w,0],[w+o.side,h*.03],[w+o.side,h*.93],[w,h]]);shp(p,c,6);X.fillStyle='rgba(15,8,25,.45)';X.fill(p);} shp(R(0,0,w,h),grad(0,0,0,h,c,c),7);X.fillStyle='rgba(20,12,30,.28)';X.fillRect(0,h*.45,w,h*.55); shp(R(w*.07,h*.05,w*.86,h*.36),'#1d1a20',5);
  for(const k of[0,1]){const cx=w*(.29+.42*k),cy=h*.2,r=w*.165,a=T*(o.spin??2.2)*(k?1:.8)+i;shp(E(cx,cy,r),'#b9ab8b',5);shp(E(cx,cy,r*.34),'#3a3030',4);for(let j=0;j<3;j++){const b=a+j*TAU/3;shp(E(cx+Math.cos(b)*r*.66,cy+Math.sin(b)*r*.66,r*.17),'#1d1a20',0);}} ink([[w*.29,h*.2+w*.165],[w*.42,h*.36],[w*.58,h*.36],[w*.71,h*.2+w*.165]],4,{flat:1,c:0});
  for(let a=0;a<3;a++)for(let b=0;b<8;b++){const on=hs(i*31+a*9+b+Math.floor(T*(2+hs(b+a*3)*4)))>.52;X.fillStyle=on?['#ffb13d','#ff6a3d','#d8f0a0'][(a+b)%3]:'#2a2226';X.fill(E(w*(.14+b*.103),h*(.475+a*.035),w*.022));} for(let a=0;a<2;a++){shp(R(w*.09,h*(.62+a*.17),w*.82,h*.14),c,4);ink([[w*.4,h*(.69+a*.17)],[w*.6,h*(.69+a*.17)]],7);} }); }
function teletype(o={}){ // front-3/4 view of an original 1970s printing terminal, origin = centre of keyboard front edge
  const n=o.txt||''; shp([[-330,-300],[330,-300],[372,-60],[420,60],[-420,60],[-372,-60]],'#8f8567',11); X.fillStyle='rgba(20,10,30,.25)';X.fill(poly([[-372,-60],[372,-60],[420,60],[-420,60]])); 
  const pp=poly([[-215,-300],[-222,-560],[222,-566],[215,-300]]);shp(pp,'#f1e6c9',8);X.save();X.clip(pp);X.fillStyle='rgba(120,90,50,.16)';for(let i=0;i<9;i++)if(i%2)X.fillRect(-240,-580+i*34,480,34);X.fillStyle=INK;X.font='bold 46px "Courier New",monospace';X.textAlign='left';X.fillText(n,-190,-345);X.fillStyle='rgba(18,12,10,.45)';X.font='bold 26px "Courier New",monospace';for(let i=0;i<4;i++)X.fillText(['LOGIN','TENEX','READY','OK'][i],-190,-520+i*34);X.restore();
  shp([[-345,-330],[345,-330],[352,-268],[-352,-268]],'#6d6450',9); shp(R(-190+n.length*28,-352,34,34),'#2a2226',6);
  for(let r=0;r<4;r++)for(let i=0;i<11-(r===3?4:0);i++){const x=-300+r*13+i*56+(r===3?100:0),y=-190+r*50,dn=o.key===r*11+i;shp(E(x,y+(dn?8:0),21,16),dn?'#ffd27a':'#e8dcbd',5);X.fillStyle='rgba(20,10,30,.35)';X.fill(E(x,y+22,19,5));} }
function dust(n,c='rgba(255,215,160,.5)',s=1){for(let i=0;i<n;i++){const x=(hs(i)*W+T*(12+20*hs(i+3)))%W,y=(hs(i+40)*H+Math.sin(T*.5+i)*40-T*9*hs(i+8)+H)%H;halo(x,y,(7+26*hs(i+9))*s,c,.25+.4*hs(i+2));}}
function vig(a=.6,c='8,4,14'){const g=X.createRadialGradient(W/2,H/2,H*.42,W/2,H/2,H*1.12);g.addColorStop(0,`rgba(${c},0)`);g.addColorStop(1,`rgba(${c},${a})`);X.fillStyle=g;X.fillRect(0,0,W,H);}
