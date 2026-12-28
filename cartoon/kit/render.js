// PAGE=vertical.html renders the 9:16 cut instead of index.html
// usage: node render.js <episode folder> still 1.5,6.2   |   node render.js <episode folder> video <firstFrame> <lastFrame> out.mp4
const {chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs');(async()=>{const D=require('path').resolve(process.argv[2]),a=process.argv.slice(3),b=await chromium.launch(),mk=async()=>{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+D+'/'+(process.env.PAGE||'index.html'));await p.evaluate(()=>window.ready);return p};
const shot=async(p,t)=>Buffer.from((await p.evaluate(t=>{frame(t);return c.toDataURL('image/jpeg',.95)},t)).split(',')[1],'base64');
if(a[0]==='still'){const p=await mk();fs.mkdirSync(D+'/st',{recursive:true});for(const t of a[1].split(',')){fs.writeFileSync(`${D}/st/${(+t).toFixed(2).padStart(5,'0')}.jpg`,await shot(p,+t));}}
else{const [f0,f1,out]=[+a[1],+a[2],a[3]],p=await mk(),ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','16','-preset','medium','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});for(let f=f0;f<f1;f++){const j=await shot(p,f/30);if(!ff.stdin.write(j))await new Promise(r=>ff.stdin.once('drain',r));}ff.stdin.end();await new Promise(r=>ff.on('close',r));}
await b.close()})();
