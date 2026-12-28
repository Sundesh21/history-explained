import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); L=os.environ['LEMO']; sys.path.insert(0,L); os.chdir(L)
import numpy as np, soundfile as sf
from core.audio import sampler as S
from core.audio.sfx import SR,add,limit,click,clack,thump,whoosh,noise,bp,hp,lp,compress
DUR=json.load(open(H+'/timing.json'))['dur'];N=int(DUR*SR);S.seed(5);m=[]
def n(t,i,p,d,v,pan=0,g=1.,**k): m.append(dict(t=t,inst=i,pitch=p,dur=d,vel=v,pan=pan,gain=g,**k))
# tense opening
for p,pa in(('D2',0),('A2',-.2),('D3',.2)): n(0,'cellos',p,7.9,.42,pa,.8,attack=.8)
n(4.2,'violins','D#4',3.7,.3,.3,.5,attack=1.2); n(0,'contrabass','D2',7.9,.45,0,.8,attack=.5)
for t in(.0,4.2): n(t,'gran_cassa','hit',None,.7,0,.9)
# sly pizzicato once the story starts
B=60/104; seq=['D2','A2','F2','A2','D2','A#2','F2','A2']; t=12.45;k=0
while t<25.2:
    if not 21.4<t<22.75: n(t,'contrabass_pizz' ,seq[k%8][:-1]+'2',.4,.55,0,.8)
    if k%4==3 and t<21: n(t+B/2,'cellos_spic','D3',.15,.3,.3,.5)
    t+=B;k+=1
for i,p in enumerate(('D5','F5','A5')): n(8.15+i*.16,'glockenspiel',p,1.6,.3,.2,.4)
for p,pa in(('D3',-.2),('A3',.2),('F3',0)): n(8.0,'violins' if p=='A3' else 'cellos',p,4.4,.35,pa,.7,attack=.6)
n(25.35,'gran_cassa','hit',None,.8,0,1.)

# --- second half ---
for i,p in enumerate(('A2','A2','A#2','A2')): n(28.0+i*1.1,'contrabass_pizz',p,.5,.55,0,.8)
n(29.5,'violins','E5',1.6,.22,.3,.4,attack=.3)
for p,pa in(('D3',-.2),('F3',0),('A3',.2)): n(32.4,'cellos',p,5.1,.42,pa,.8,attack=.5)
for i in range(18): n(32.6+i*B/2,'violins_spic',('D5','A4','F4','A4')[i%4],.12,.3+.01*i,.25,.5)
n(36.75,'timpani','D3',1.5,.8,0,.8); n(36.75,'glockenspiel','D6',2,.5,.2,.5)
t=37.7;k=0
while t<48.5:
    if not (42.95<t<44.4 or 47.2<t<48.4): n(t,'contrabass_pizz',seq[k%8][:-1]+'2',.4,.55,0,.8); (k%4==3) and n(t+B/2,'cellos_spic','D3',.15,.3,.3,.5)
    t+=B;k+=1
for i in range(14): n(48.7+i*.245,'cellos_spic','D3' if i%4 else 'D#3',.14,.35+.03*i,-.1,.9)
for p,pa in(('D2',0),('A2',-.2),('G#3',.2)): n(48.65,'cellos',p,4.1,.45,pa,.8,attack=1.5)
for i,p in enumerate(('D4','D#4','F4','F#4')): n(50.6+i*.55,'violins',p,.7,.45+.08*i,.3,.6)
n(52.85,'gran_cassa','hit',None,1.,0,1.5);n(52.85,'timpani','D3',2,.95,0,1.1)
for p in('D2','A2'): n(52.85,'cellos',p,1.6,.7,0,.9)
for i,p in enumerate(('D5','F#5','A5')): n(54.9+i*.13,'glockenspiel',p,1,.4,.2,.45)
n(55.68,'contrabass_pizz','G#2',.6,.7,0,1.)
for p,pa in(('D3',-.2),('A#3',.2),('D2',0)): n(56.75,'cellos',p,6.4,.42,pa,.8,attack=.8)
n(59.4,'violins','D5',3.2,.3,.3,.5,attack=1.5)
n(61.85,'glockenspiel','A5',2,.5,.2,.6);n(61.85,'violins','A4',1.7,.4,-.2,.6,attack=.1)
mu=S.room(S.render(m,dur=DUR+2),size=.5,mix=.2)[:N]; mu=np.stack([hp(mu[:,c],38) for c in(0,1)],1)
fx=np.zeros((N,2),np.float32); rng=np.random.default_rng(2)
hum=lp(noise(DUR+.1),240)[:N]; env=np.interp(np.arange(N)/SR,[0,7.9,8.0,12.4,12.5,18,18.2,32.3,32.5,37.5,37.7,59.3,59.5,DUR],[1,1,.25,.25,.9,.9,.4,.4,.1,.1,.9,.9,.4,.4]); fx+= (hum/np.abs(hum).max()*.35*env)[:,None]
t=.2
while t<4.1: add(fx,clack(.7+.3*rng.random(),int(t*97)),t,.42,rng.uniform(-.3,.3)); t+=rng.uniform(.09,.2)
for i in range(10): add(fx,clack(1,i),4.2+.35+i*.17+.08,.75,.2); add(fx,thump(1,120),4.2+.35+i*.17+.08,.25)
add(fx,whoosh(.55,1),10.95,.7)
for i in range(3): tt=np.arange(int(.12*SR))/SR; add(fx,np.sin(2*np.pi*(3100+500*np.sin(2*np.pi*24*tt))*tt)*np.hanning(len(tt)),8.9+i*.2,.10,-.5)
for i in range(4): add(fx,thump(1,150),11.3+i*.37,.18,-.4)
for i in range(14): add(fx,thump(1,95),12.6+i*.4,.42); add(fx,click(.5,i),12.6+i*.4,.12)
for i in range(18): add(fx,click(.35,i),18.3+i*.5,.10,.4)
r=noise(.25); add(fx,bp(r,1500,7000)*np.hanning(len(r)),20.6,.25)
p=noise(1.5); q=np.arange(len(p))/SR; add(fx,bp(p,500,3200)*(.6+.4*np.sin(2*np.pi*13*q))*np.minimum(1,q/.1)*np.minimum(1,(1.5-q)/.1).clip(0),26.07,.5,-.3)

def boom(f=44,d=1.6): q=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*np.cumsum(f+90*np.exp(-q*24))/SR)*np.exp(-q*3)
def zap(d=.3): q=np.arange(int(d*SR))/SR; x=noise(d)[:len(q)]; return bp(x,900,7000)*(np.sign(np.sin(2*np.pi*57*q))*.5+.5)*np.exp(-q*4)
add(fx,whoosh(.5,1),29.45,.5)
for i in range(8): add(fx,thump(1,110),32.7+i*.5,.35,-.6+i*.17); add(fx,click(.9,i),32.7+i*.5,.35,-.6+i*.17)
add(fx,boom(60,.8),36.75,.6); add(fx,zap(.4),36.75,.4,.4)
for x in(39.55,41.2): add(fx,bp(noise(.22),1500,8000)*np.hanning(len(bp(noise(.22),1500,8000))),x,.4,-.3 if x<40 else .3)
fi=noise(4.2);q=np.arange(len(fi))/SR; add(fx,(lp(fi,700)*.8+bp(fi,1500,5000)*(rng.random(len(q)//400+1).repeat(400)[:len(q)]>.86)*1.2)*np.minimum(1,q/.2)*np.minimum(1,(4.2-q)/.1).clip(0),44.45,.5)
add(fx,whoosh(.6,1),46.45,.6); add(fx,whoosh(.7,1),47.15,.9); add(fx,boom(55,.7),47.25,.5)
ra=noise(8.1);q=np.arange(len(ra))/SR; add(fx,bp(ra,900,6000)*np.minimum(1,q/.3)*np.minimum(1,(8.1-q)/.3).clip(0),48.65,.10)
for x in(48.75,50.7,51.6): r=noise(1.6);q=np.arange(len(r))/SR; add(fx,lp(r,260)*np.exp(-q*2.2)*np.minimum(1,q/.03),x+.05,1.3); add(fx,zap(.35),x,.35)
for i in range(9): add(fx,zap(.2),49.1+i*.4,.16,rng.uniform(-.6,.6))
add(fx,clack(1,3),51.85,1.1,.4);add(fx,thump(1,80),52.05,.7,.4)
ro=noise(.75);q=np.arange(len(ro))/SR; add(fx,lp(ro,400)*(q/.75)**2,52.1,1.0); add(fx,zap(.7),52.12,.5)
add(fx,boom(40,1.9),52.85,1.5); r=noise(1.5);q=np.arange(len(r))/SR; add(fx,bp(r,200,5000)*np.exp(-q*3.4),52.85,1.0)
for i in range(9): add(fx,clack(1,i),53.0+i*.13+rng.uniform(0,.05),.5*(1-i/11),rng.uniform(-.7,.7))
add(fx,zap(.4),55.67,.6,.4)
for i in range(13): add(fx,click(.8,i),57.25+i*.09,.35)
for x in(59.9,60.6,61.2): add(fx,whoosh(.35,1),x,.3)
v,_=sf.read(H+'/voice.wav'); v=v[:N]; v=np.pad(v,(0,N-len(v))); v=compress(hp(v,75),.15,3.5); v=v+.15*bp(v,2500,7000)
en=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); du=1-.45*np.clip(en/(en.max()*.15),0,1); rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean())
mix=mu/rms(mu)*.05*du[:,None]+fx*.32*(1-.3*(1-du))[:,None]+(v/rms(v)*.16)[:,None]; f=int(.2*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]
for c in(0,1): mix[:,c]=limit(mix[:,c],.8)
sf.write(H+'/out/mix.wav',mix.astype(np.float32),SR); print('audio',DUR)
