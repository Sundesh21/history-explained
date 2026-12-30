// node make.js <episode> shots            -> shots.json + two stills per shot in st/
// MODE=tall node make.js <episode> short -> short.json (used by short_mix.py) + 32 stills of the Short in st/v_*.jpg
// node make.js <episode> still 1.5,6      -> st/*.jpg          (MODE=tall for the vertical cut)
// node make.js <episode> video out.mp4 [workers]               (MODE=tall for the vertical cut)
// node make.js <episode> art              -> out/thumbnail.jpg, out/cover.jpg
const {chromium}=require('playwright'),{spawn,execFileSync}=require('child_process'),fs=require('fs'),path=require('path');
const D=path.resolve(process.argv[2]),[cmd,a1,a2]=process.argv.slice(3),MODE=cmd==='art'?'art':process.env.MODE||'wide';
(async()=>{fs.mkdirSync(D+'/st',{recursive:true});fs.mkdirSync(D+'/out',{recursive:true});let errs=0;
const open=async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>{errs++;console.log('PAGE ERROR',e.message);});await p.goto('file://'+__dirname+'/page.html?ep='+path.basename(D)+'&mode='+MODE);await p.evaluate(()=>window.ready);return[b,p];};
const shot=(p,t,q=.95)=>p.evaluate(([t,q])=>{frame(t);return c.toDataURL('image/jpeg',q)},[t,q]).then(u=>Buffer.from(u.split(',')[1],'base64'));
const [b,p]=await open();
if(cmd==='short'){fs.writeFileSync(D+'/short.json',JSON.stringify(await p.evaluate(()=>({segs:SEGS,story:STORY,cta:CTA,hook:HD,hookAt:HAT}))));const q=await p.evaluate(()=>[HD+STORY,CTA,SEGS.length,HD]);console.log(`Short: ${(q[0]+q[1]).toFixed(1)} s from ${q[2]} parts`);if(q[0]+q[1]>176){console.log('TOO LONG: the Short must stay under 176 s, use fewer lines in SHORT.lines');errs++;}if(!q[3]){console.log('NO HOOK: add short.hook to meta.json');errs++;}fs.writeFileSync(`${D}/st/first_frame.jpg`,await shot(p,0,.9));const n=await p.evaluate(()=>SHORT.end);let i=0;for(let u=0;u<n;u+=n/32)fs.writeFileSync(`${D}/st/v_${String(i++).padStart(3,'0')}.jpg`,await shot(p,u,.8));}
else if(cmd==='shots'){const S=await p.evaluate(()=>SH.map((s,i)=>[s[0],s[1].name||'anon',(SH[i+1]?.[0]??DUR)-s[0]]));fs.writeFileSync(D+'/shots.json',JSON.stringify(S));let n=0;for(const s of S)for(const k of[.35,.85]){try{fs.writeFileSync(`${D}/st/s_${String(n++).padStart(3,'0')}.jpg`,await shot(p,s[0]+s[2]*k,.8));}catch(e){errs++;console.log('SHOT ERROR',s[1],e.message.split('\n')[0]);}}
  console.log(S.map(s=>`${s[1]}@${s[0].toFixed(1)}+${s[2].toFixed(1)}`).join(' '));}
else if(cmd==='still'){for(const t of a1.split(','))fs.writeFileSync(`${D}/st/t_${MODE}_${(+t).toFixed(2).padStart(6,'0')}.jpg`,await shot(p,+t));}
else if(cmd==='art'){for(const[k,w,h]of[['thumbnail',1280,720],['cover',1080,1920]]){const u=await p.evaluate(([k,w,h])=>still(w,h,k==='cover'?cover:thumbnail),[k,w,h]);fs.writeFileSync(`${D}/out/${k}.jpg`,Buffer.from(u.split(',')[1],'base64'));}}
else if(cmd==='video'){const N=Math.floor(await p.evaluate(()=>length_())*30),w=+(a2||require('os').cpus().length),parts=[];let done=0;const t0=Date.now();
  await Promise.all(Array.from({length:w},async(_,i)=>{const f0=Math.floor(N*i/w),f1=Math.floor(N*(i+1)/w),out=`${a1}.part${i}.mp4`;parts[i]=out;const[b2,q]=await open();const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-vf','scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709','-c:v','libx264','-preset','veryfast','-tune','animation','-crf','18','-g','60',out],{stdio:['pipe','inherit','inherit']});
    for(let f=f0;f<f1;f++){const j=await shot(q,f/30);if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r));if(++done%600===0)console.log(`${done}/${N} frames, ${((Date.now()-t0)/done).toFixed(0)} ms each`);}ff.stdin.end();const code=await new Promise(r=>ff.on('close',r));if(code){errs++;}await b2.close();}));
  fs.writeFileSync(a1+'.txt',parts.map(x=>`file '${path.resolve(x)}'`).join('\n'));execFileSync('ffmpeg',['-y','-v','error','-f','concat','-safe','0','-i',a1+'.txt','-c','copy',a1]);}
await b.close();if(errs){console.log(errs+' error(s)');process.exit(1);}})();
