// node cartoon/brand/make.js  -> cartoon/brand/out/*
const {chromium}=require('playwright'),fs=require('fs');(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/index.html');await p.evaluate(()=>window.ready);fs.mkdirSync(__dirname+'/out',{recursive:true});
for(const k of await p.evaluate(()=>Object.keys(ART))){const u=await p.evaluate(k=>draw(k),k);fs.writeFileSync(`${__dirname}/out/${k}.${u.startsWith('data:image/jpeg')?'jpg':'png'}`,Buffer.from(u.split(',')[1],'base64'));}await b.close()})();
