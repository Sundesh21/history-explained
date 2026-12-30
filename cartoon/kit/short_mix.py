"""short_mix.py <episode>: soundtrack of the full-story Short. Joins the chosen parts, fades the music across each join, adds the closing line."""
import sys,os,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
H=os.path.abspath(sys.argv[1]);K=os.path.dirname(os.path.abspath(__file__));S=json.load(open(H+'/short.json'))
v,SR=sf.read(H+'/out/voice_fx.wav');m,_=sf.read(H+'/out/music.wav');HD=S.get('hook',0);N=int((HD+S['story']+S['cta'])*SR);out=np.zeros((N,2));F=int(.4*SR);q=int(.03*SR);pos=0
def put(x,a): 
    a0=max(0,a);x=x[a0-a:];n=min(len(x),N-a0);out[a0:a0+n]+=x[:n]
if HD:   # the hook: spoken line, a hit on the first frame and a whoosh into the story
    sys.path.insert(0,os.environ.get('LEMO',os.path.expanduser('~/lemo-opuscar')));from core.audio.sfx import thump,whoosh
    h,_=sf.read(H+'/hook/voice.wav');h=h[int(.4*SR):][:int(HD*SR)];h=h/np.sqrt((h[np.abs(h)>.01]**2).mean())*.15;put(np.stack([h,h],1),0)
    t=np.arange(int(1.2*SR))/SR;bm=np.sin(2*np.pi*np.cumsum(46+90*np.exp(-t*24))/SR)*np.exp(-t*3.2)*.30;put(np.stack([bm,bm],1),0)
    w=np.asarray(whoosh(.4,1));w=w/np.abs(w).max()*.12;put(np.stack([w,w],1),int((HD-.32)*SR));i=int(S['hookAt']*SR);y=m[i:i+int(HD*SR)+F].copy();y[-F:]*=np.linspace(1,0,F)[:,None];put(y,0);pos=int(HD*SR)
for a,b in S['segs']:
    i,j=int(a*SR),int(b*SR);x=v[i:j].copy();x[:q]*=np.linspace(0,1,q)[:,None];x[-q:]*=np.linspace(1,0,q)[:,None];put(x,pos)
    i2,j2=max(0,i-F),min(len(m),j+F);y=m[i2:j2].copy();r=2*F
    if pos>int(HD*SR) and i-i2==F:y[:r]*=np.sqrt(np.linspace(0,1,r))[:,None]
    y[-r:]*=np.sqrt(np.linspace(1,0,r))[:,None];put(y,pos-(i-i2));pos+=j-i
y=m[-int(8.3*SR):][:N-pos].copy();y[:F]*=np.linspace(0,1,F)[:,None];put(y*1.15,pos)     # the episode's own closing music
c,cr=sf.read(K+'/cta.wav');c=resample_poly(c,SR,cr);c=c/np.sqrt((c[np.abs(c)>.01]**2).mean())*.13;put(np.stack([c,c],1),pos+int(.35*SR))
f=int(.3*SR);out[-f:]*=np.linspace(1,0,f)[:,None];sf.write(H+'/out/short.wav',np.tanh(out/.9)*.9,SR);print('short sound %.1f s'%(N/SR))
