"""score.py: music, sound effects and the final mix.   $LEMO/.venv/bin/python cartoon/kit/score.py <episode>
Runs <episode>/audio.py with everything below in scope, then writes out/mix.wav. Needs voice.wav, timing.json, shots.json.
MUSIC  n(time, instrument, pitch, dur, velocity, pan, gain)   pizz(t0,t1,notes,bpm,vel,top)   pad(t0,t1,notes)   arp(t0,t1,chords)   hit(t)   bells(t,notes)
SFX    typ(t0,t1)  popp(t)  ding(t)  boom(t)  boing(t,f0,f1)  zapp(t)  woosh(t)  thud(t)  clk(t)  scratch(t)  paper(t)  rumble(t)  fire(t0,dur)  hiss(t0,dur)
TIMES  A(line, 'word', k) = start of a word, Z(line) = end of a line, s('shotFunctionName', k) = start of a shot
"""
import sys,os,json; H=os.path.abspath(sys.argv[1]); LEMO=os.environ.get('LEMO',os.path.expanduser('~/lemo-opuscar')); sys.path.insert(0,LEMO); os.chdir(LEMO)
import numpy as np, soundfile as sf
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from core.audio import sampler as S
from core.audio.sfx import SR,add,limit,click,clack,thump,whoosh,noise,bp,hp,lp,compress
TM=json.load(open(H+'/timing.json')); DUR=TM['dur']; N=int(DUR*SR); S.seed(5); rng=np.random.default_rng(2); m=[]; LN={}; SHT={}
for q in TM['words']: LN.setdefault(q['line'],[]).append(q)
for a,b,c in json.load(open(H+'/shots.json')): SHT.setdefault(b,[]).append(a)
fx=np.zeros((N+SR*4,2),np.float32)
A=lambda i,w=None,k=0:[q['t0'] for q in LN['l%d'%i] if w is None or q['w'].lower().startswith(w)][k]
Z=lambda i:LN['l%d'%i][-1]['t1']
s=lambda q,k=0:SHT[q][k]
def n(t,i,p,d,v,pan=0,g=1.,**k):
    if t<DUR: m.append(dict(t=max(0,t),inst=i,pitch=p,dur=d,vel=v,pan=pan,gain=g,**k))
SLY=['D2','A2','F2','A2','D2','A#2','F2','A2'];SUN=['G2','D2','B2','D2','C2','G2','E2','G2'];MIN=['A2','E2','C2','E2','F2','C2','G2','D2'];TENSE=['E2','B2','E2','A#2']
def pizz(a,b,sq=SLY,bpm=104,v=.52,top=None):
    t=a;k=0;q=60/bpm
    while t<b:
        n(t,'contrabass_pizz',sq[k%len(sq)],.4,v,0,.8)
        if top and k%2: n(t+q/2,top[0],top[1][k//2%len(top[1])],.2,.3,.3,.5)
        t+=q;k+=1
def pad(a,b,ps,v=.36,i='cellos',g=.7):
    for j,p in enumerate(ps): n(a,i,p,b-a,v,(-.25,.2,0,.3)[j%4],g,attack=.7)
def arp(a,b,chs,i='harp',q=.28,v=.42,g=.7):
    t=a;k=0
    while t<b: c=chs[int((t-a)/(q*8))%len(chs)];n(t,i,c[(0,1,2,3,2,1,2,1)[k%8]],1.4,v*(1.1 if k%8==0 else .9),.2*(-1)**k,g);t+=q;k+=1
def hit(t,v=.9,p='D3'): n(t,'gran_cassa','hit',None,v,0,1.1); n(t,'timpani',p,1.6,v*.8,0,.9)
def bells(t,ps=('D5','F#5','A5'),gap=.12,v=.45):
    for i,p in enumerate(ps): n(t+i*gap,'glockenspiel',p,1.3,v,.2,.45)
def put(x,t,g,pan=0):
    if 0<=t<DUR: add(fx,x,t,g,pan)
def typ(a,b,g=.32,pan=0):
    t=a
    while t<b: put(clack(.6+.4*rng.random(),int(t*97)%97),t,g,pan+rng.uniform(-.2,.2)); t+=rng.uniform(.08,.17)
def _sw(f0,f1,d,wob=0): t=np.arange(int(d*SR))/SR; f=f0+(f1-f0)*(t/d)**.6+wob*np.sin(2*np.pi*14*t); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5/d*.7)*np.minimum(1,t/.006)
def boing(t,f0=300,f1=900,d=.3,g=.3,wob=0,pan=0): put(_sw(f0,f1,d,wob),t,g,pan)
def popp(t,g=.35,f=420,pan=0): put(_sw(f,f*2.4,.09),t,g,pan)
def ding(t,g=.35,f=1900,pan=0): q=np.arange(int(1.1*SR))/SR; put(np.sin(2*np.pi*f*q)*np.exp(-q*5)+.4*np.sin(2*np.pi*f*2.7*q)*np.exp(-q*9),t,g,pan)
def beep(t,g=.2,f=880,d=.12,pan=0): q=np.arange(int(d*SR))/SR; put(np.sign(np.sin(2*np.pi*f*q))*.5*np.minimum(1,(d-q)/.01),t,g,pan)
def boom(t,g=.9,f=46,d=1.4): q=np.arange(int(d*SR))/SR; put(np.sin(2*np.pi*np.cumsum(f+90*np.exp(-q*24))/SR)*np.exp(-q*3),t,g)
def zapp(t,g=.35,d=.35,pan=0): q=np.arange(int(d*SR))/SR; x=noise(d)[:len(q)]; put(bp(x,900,7000)*(np.sign(np.sin(2*np.pi*57*q))*.5+.5)*np.exp(-q*4),t,g,pan)
def woosh(t,g=.5,d=.5,pan=0): put(whoosh(d,1),t,g,pan)
def thud(t,g=.8,f=70,pan=0): put(thump(1,f),t,g,pan)
def clk(t,g=.4,pan=0): put(click(.9,int(t*31)%31),t,g,pan)
def clunk(t,g=.8,pan=0): put(clack(1,int(t*31)%31),t,g,pan)
def _nz(d,a,b): r=bp(noise(d),a,b); return r*np.hanning(len(r))
def scratch(t,g=.3,d=.2,pan=0): put(_nz(d,1800,6500),t,g,pan)
def paper(t,g=.3,pan=0): put(_nz(.22,1500,8000),t,g,pan)
def rumble(t,g=.6,d=1.2): r=lp(noise(d),420); put(r*np.hanning(len(r)),t,g)
def hiss(t,d,g=.3): r=noise(d);q=np.arange(len(r))/SR; put(bp(r,2500,8000)*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.3).clip(0),t,g)
def fire(t,d,g=.4): r=noise(d);q=np.arange(len(r))/SR; put((lp(r,700)*.8+bp(r,1500,5000)*(rng.random(len(q)//400+1).repeat(400)[:len(q)]>.86)*1.2)*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.2).clip(0),t,g)
def crowd(t,d,g=.3): r=noise(d);q=np.arange(len(r))/SR; put(bp(r,250,1400)*(.6+.4*np.sin(2*np.pi*3.1*q)*np.sin(2*np.pi*.7*q))*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.4).clip(0),t,g)
exec(compile(open(H+'/audio.py').read(),'audio.py','exec'))
mu=S.room(S.render(m,dur=DUR+2),size=.5,mix=.2)[:N]; mu=np.stack([hp(mu[:,c],38) for c in(0,1)],1); fx=fx[:N]
hum=lp(noise(DUR+.1),240)[:N]; fx+=(hum/np.abs(hum).max()*.2)[:,None]
v,_=sf.read(H+'/voice.wav'); v=v[:N]; v=np.pad(v,(0,N-len(v))); v=compress(hp(v,75),.15,3.5); v=v+.15*bp(v,2500,7000)
en=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); sp=np.clip(en/(en.max()*.15),0,1); du=1-.45*sp; rms=lambda x:np.sqrt((x[np.abs(x)>1e-3]**2).mean())
fe=uniform_filter1d(maximum_filter1d(np.abs(fx*.32).max(1),int(.02*SR)),int(.012*SR)); fx=fx*np.minimum(1,(.26*(1-sp)+.085*sp)/(fe+1e-6))[:,None]   # effects stay under the voice
V=(v/rms(v)*.16)[:,None]; B=mu/rms(mu)*.05*du[:,None]+fx*.32*(1-.3*sp*.45)[:,None]; mix=V+B; f=int(.2*SR); mix[-f:]*=np.linspace(1,0,f)[:,None]
MU=mu/rms(mu)*.05*du[:,None]; stem=mix.copy()-MU*np.minimum(1,np.arange(N)[::-1]/f)[:,None]
for c in(0,1): mix[:,c]=limit(mix[:,c],.8)
os.makedirs(H+'/out',exist_ok=True); sf.write(H+'/out/mix.wav',mix.astype(np.float32),SR); sf.write(H+'/out/music.wav',MU.astype(np.float32),SR); sf.write(H+'/out/voice_fx.wav',stem.astype(np.float32),SR); L=[]
for i in range(0,N-SR,SR//2):
    a=np.sqrt((V[i:i+SR]**2).mean()); c=np.sqrt((B[i:i+SR].mean(1)**2).mean())
    if a>.05: L.append((round(float(20*np.log10(a/(c+1e-6))),1),i/SR))
print('voice over background: median %.1f dB (want 10 or more); lowest'%np.median([x for x,_ in L]),sorted(L)[:5])
