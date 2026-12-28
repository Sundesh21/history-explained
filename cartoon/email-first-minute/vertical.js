// 9:16 cut for TikTok, Reels and Shorts: reframes every shot, adds a title band and word-by-word captions.
const TITLE=['THE FIRST EMAIL','WAS GIBBERISH'],TAIL=[62.0,'HE PICKED @'];
// per shot: zoom of the 1920x1080 picture, focus x (number or function of local time)
const VF=[[1.34,960],[.95,900],[.98,960],[1.3,960],[.84,955],[1.12,1010],[1.2,850],[1.12,960],[1.02,lt=>lerp(760,1180,es(lt/4.6))],[.95,960],[.86,960],[1.18,990],[.82,970],[1.2,830],[1.08,800],[1.15,1010]];
const V=c.getContext('2d'),M=m.getContext('2d'),src=window.frame;
const CH=(()=>{const o=[];let k=null;for(const w of TIMING.words){const z=w.w.replace(/[.,?:]/g,'').toUpperCase();if(!k||k.end||k.line!==w.line||k.ws.length>=3||k.n+z.length>13){k={ws:[],n:0,line:w.line,end:false};o.push(k);}k.ws.push({z,t0:w.t0,t1:w.t1});k.n+=z.length+1;if(/[.,?:]$/.test(w.w))k.end=true;}return o;})();
function word(str,x,y,fs,col,al='center'){V.font=`${fs}px Anton`;V.textAlign=al;V.lineJoin='round';V.strokeStyle='#120c0a';V.lineWidth=fs*.22;V.strokeText(str,x,y+fs*.04);V.fillStyle=col;V.fillText(str,x,y);}
window.frame=t=>{ src(t); let i=0;while(i+1<SH.length&&t>=SH[i+1][0])i++; const[z,f]=VF[i],fx=typeof f==='function'?f(t-SH[i][0]):f,top=232,h=1210;
  M.drawImage(s,cl(fx-304,0,1312),0,608,1080,0,0,54,96); V.filter='blur(22px)';V.drawImage(m,-40,-40,1160,2000);V.filter='none';V.fillStyle='rgba(14,8,18,.62)';V.fillRect(0,0,1080,1920);
  const sw=Math.min(1920,1080/z),sh=Math.min(1080,h/z),dh=sh*z,y0=top+(h-dh)/2,sx=cl(fx-sw/2,0,1920-sw),sy=(1080-sh)*.3; V.drawImage(s,sx,sy,sw,sh,0,y0,1080,dh); V.fillStyle='#120c0a';V.fillRect(0,y0-9,1080,9);V.fillRect(0,y0+dh,1080,9);
  word(TITLE[0],540,118,88,'#f7ead0');word(TITLE[1],540,214,88,'#ffb52e');
  let k=-1;while(k+1<CH.length&&t>=CH[k+1].ws[0].t0-.05)k++; const Y=1370;
  if(t>=TAIL[0]){const a=cl((t-TAIL[0])/.18),q=.7+.3*(1+1.9*Math.pow(a-1,3)+.9*Math.pow(a-1,2));V.save();V.translate(500,Y);V.scale(q,q);word(TAIL[1],0,0,150,'#ffc23a');V.restore();}
  else if(k>=0){const K=CH[k],L=K.ws[K.ws.length-1];if(t<L.t1+.7){let fs=132;V.font=`${fs}px Anton`;const W0=()=>K.ws.reduce((p,q)=>p+V.measureText(q.z).width,0)+fs*.26*(K.ws.length-1);let w=W0();if(w>800){fs*=800/w;V.font=`${fs}px Anton`;w=W0();}const a=cl((t-K.ws[0].t0+.05)/.12);V.save();V.translate(500,Y);const q=.82+.18*eo(a);V.scale(q,q);let x=-w/2;K.ws.forEach((o,j)=>{const on=t>=o.t0-.05&&(j+1>=K.ws.length||t<K.ws[j+1].t0-.05);V.font=`${fs}px Anton`;const ww=V.measureText(o.z).width;word(o.z,x,0,fs,on?'#ffc23a':'#fff8e8','left');x+=ww+fs*.26;});V.restore();}} };
