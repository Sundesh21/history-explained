// tall.js: 9:16 cut of the opening (SHORT.end seconds) with a title band and word-by-word captions.
const V=c.getContext('2d'),M=m.getContext('2d'),src=window.frame,top0=232,hh=1210;
const CH=(()=>{const o=[];let k=null;for(const w of TIMING.words){const z=w.w.replace(/[.,?:!]/g,'').toUpperCase();if(!k||k.end||k.line!==w.line||k.ws.length>=3||k.n+z.length>13){k={ws:[],n:0,line:w.line,end:false};o.push(k);}k.ws.push({z,t0:w.t0,t1:w.t1});k.n+=z.length+1;if(/[.,?:!]$/.test(w.w))k.end=true;}return o;})();
function word(str,x,y,fs,col,al='center'){V.font=`${fs}px Anton`;V.textAlign=al;V.lineJoin='round';V.strokeStyle='#120c0a';V.lineWidth=fs*.22;V.strokeText(str,x,y+fs*.04);V.fillStyle=col;V.fillText(str,x,y);}
const fit=(str,fs,w)=>{V.font=`${fs}px Anton`;const q=V.measureText(str).width;return q>w?fs*w/q:fs;};
window.frame=t=>{src(t);const i=shotAt(t),o=SH[i][2]||{},z=o.z||1.12,fx=typeof o.x==='function'?o.x(t-SH[i][0]):o.x??960;
  M.drawImage(s,cl(fx-304,0,1312),0,608,1080,0,0,54,96);V.imageSmoothingQuality='high';V.filter='blur(22px)';V.drawImage(m,-40,-40,1160,2000);V.filter='none';V.fillStyle='rgba(14,8,18,.62)';V.fillRect(0,0,1080,1920);
  const sw=Math.min(1920,1080/z),sh=Math.min(1080,hh/z),dh=sh*z,y0=top0+(hh-dh)/2,sx=cl(fx-sw/2,0,1920-sw),sy=(1080-sh)*(o.y??.3);V.drawImage(s,sx,sy,sw,sh,0,y0,1080,dh);V.fillStyle='#120c0a';V.fillRect(0,y0-9,1080,9);V.fillRect(0,y0+dh,1080,9);
  word(SHORT.title[0],540,118,fit(SHORT.title[0],88,960),'#f7ead0');word(SHORT.title[1],540,214,fit(SHORT.title[1],88,960),'#ffb52e');
  let k=-1;while(k+1<CH.length&&t>=CH[k+1].ws[0].t0-.05)k++;const Y=1370;
  if(SHORT.tail&&t>=SHORT.tail[0]){const a=cl((t-SHORT.tail[0])/.18),q=Math.max(.01,pop(a));V.save();V.translate(500,Y);V.scale(q,q);word(SHORT.tail[1],0,0,fit(SHORT.tail[1],150,800),'#ffc23a');V.restore();}
  else if(k>=0){const K=CH[k],L=K.ws[K.ws.length-1];if(t<L.t1+.7){let fs=132;V.font=`${fs}px Anton`;const W0=()=>K.ws.reduce((p,q)=>p+V.measureText(q.z).width,0)+fs*.26*(K.ws.length-1);let w=W0();if(w>800){fs*=800/w;V.font=`${fs}px Anton`;w=W0();}const a=cl((t-K.ws[0].t0+.05)/.12);V.save();V.translate(500,Y);const q=.82+.18*eo(a);V.scale(q,q);let x=-w/2;K.ws.forEach((o,j)=>{const on=t>=o.t0-.05&&(j+1>=K.ws.length||t<K.ws[j+1].t0-.05);V.font=`${fs}px Anton`;const ww=V.measureText(o.z).width;word(o.z,x,0,fs,on?'#ffc23a':'#fff8e8','left');x+=ww+fs*.26;});V.restore();}}
  const e=(t-(SHORT.end-.25))/.25;if(e>0){V.fillStyle=`rgba(6,3,8,${cl(e)})`;V.fillRect(0,0,1080,1920);} };
