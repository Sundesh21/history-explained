"""Score and sound effects for the whole episode. The first 64 s reuse the approved first-minute score."""
import os,sys,json
HERE=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(HERE,'..','email-first-minute','audio.py')).read().replace("os.path.dirname(os.path.abspath(__file__))",repr(HERE))
MUSIC='''
W=json.load(open(H+'/timing.json'))['words'];LN={}
for q in W: LN.setdefault(q['line'],[]).append(q)
A=lambda i,w=None,k=0:[q['t0'] for q in LN['l%d'%i] if w is None or q['w'].lower().startswith(w)][k]
Z=lambda i:LN['l%d'%i][-1]['t1']
def pizz(a,b,sq,bpm=104,v=.52,top=None):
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
SLY=['D2','A2','F2','A2','D2','A#2','F2','A2'];SUN=['G2','D2','B2','D2','C2','G2','E2','G2'];MIN=['A2','E2','C2','E2','F2','C2','G2','D2']
# 1960s
pad(63.9,A(14),['D3','A3','F4'],.3); 
for i,p in enumerate(('A5','F5','D5','C5','A4')): n(64.6+i*.45,'glockenspiel',p,1,.35,.2,.4)
pizz(A(14),A(17)-.3,SUN,108,.52,('clarinet_stac',['D4','G4','B4','G4']))
pizz(A(17),A(19)-.2,SLY,100,.5,('marimba',['A4','D5','F4','A4']))
pizz(A(19),A(19,'it')+0,MIN,92,.45); pad(A(19,'it')+.1,A(20)-.3,['A2','E3','C4'],.38); n(A(19,'leave'),'violin','E5',2.2,.35,.2,.6,attack=.3)
pad(A(20),A(20,'joined'),['D2','A2','D3','F3'],.45); n(A(20,'arpanet'),'timpani','D3',1.5,.7,0,.8); n(A(20,'arpanet'),'horn','A3',3.2,.4,-.2,.6,attack=.2)
pizz(A(20,'joined'),A(21)-.1,SUN,104,.5,('bassoon_stac',['G2','D3','B2','D3'])); pizz(A(21),A(21)+6.2,SUN,96,.45,('clarinet_stac',['B4','D5','G4','D5']))
# building it
pizz(A(22),A(23)-.2,SLY,112,.52,('violins_spic',['D5','A4','F4','A4'])); pad(A(23),A(23)+2.5,['D3','A3'],.3)
for i,p in enumerate(('D5','F#5','A5','D6')): n(A(23)+2.62+i*.09,'glockenspiel',p,1.4,.5,.2,.5)
pad(A(23)+2.7,A(24)-.3,['D3','F#3','A3'],.4)
pizz(A(24),A(26)-.1,SUN,104,.5,('marimba',['D5','B4','G4','B4'])); arp(A(26),A(27)-.2,[['G3','B3','D4','G4'],['C4','E4','G4','C5']],'marimba',.2,.4)
pizz(A(27),A(27)+1.4,SUN,116,.5); 
for i in range(10): n(A(27)+1.6+i*.11,'violins_spic',('G4','A4','B4','C5','D5','E5','F#5','G5','A5','B5')[i],.12,.5,.2,.7)
pizz(A(27)+2.9,A(28)-.7,SUN,104,.45)
# the symbol
pad(A(28),A(29)-.1,['D2','A2','D3'],.42); pizz(A(29),A(29,'must'),SLY,96,.45); pizz(A(29,'must'),A(30,'what')-.1,MIN,132,.55,('tuba_stac',['A1','E2','A1','C2'])); pad(A(30,'what'),A(31)-.3,['A2','E3'],.32)
pad(A(31),A(31,'symbol'),['D3','F3','A3'],.32); 
for i,p in enumerate(('A5','D6','F6')): n(A(31,'symbol')+i*.14,'glockenspiel',p,2,.45,.2,.5)
pad(A(31,'symbol'),A(32),['D3','F#3','A3','D4'],.38,'violas')
n(A(32),'timpani','D3',2,.85,0,1);n(A(32),'gran_cassa','hit',None,.8,0,1)
for p in('D3','A3','F#4','D4'): n(A(32),'violins' if p[-1]=='4' else 'cellos',p,4.1,.6,.1,.8,attack=.05)
for p in('D4','F#4','A4'): n(A(32),'trumpet',p,1.6,.45,-.1,.5)
pizz(A(33),A(34)-1.2,SUN,100,.48,('bassoon_stac',['G2','B2','D3','B2']))
# sent
for i in range(int((A(34,'sent')-A(34))/.2)): n(A(34)+i*.2,'cellos_spic','D3' if i%3 else 'D#3',.13,.4+.03*i,0,.9)
n(A(34,'sent'),'gran_cassa','hit',None,1,0,1.2); pad(A(34,'sent'),A(35),['D2','G#2','D3'],.5)
for i in range(12): n(A(34,'sent')+.1+i*.12,'violins_spic',('D4','F4','G#4','B4','D5','F5','G#5','B5','D6','B5','D6','F6')[i],.1,.35+.03*i,.2,.7)
pad(A(35),A(35,'the',1)-.1,['D3','F3','A3'],.35)
q0=A(35,'the',1)
for j,(c,l) in enumerate(((['D3','F#3','A3','D4'],1.7),(['G2','B3','D4','G4'],1.4),(['D3','A3','D4','F#4'],2.3))):
    for p in c: n(q0+sum((1.7,1.4)[:j]),'violins' if int(p[-1])>3 else 'cellos',p,l,.55,.1,.8,attack=.08)
for i,p in enumerate(('D5','F#5','A5','D6','A5','D6')): n(q0+1.7+i*.12,'glockenspiel',p,1.2,.45,.2,.45)
pad(A(36),A(37)-.1,['A2','E3','G3'],.35); n(A(37),'contrabass_pizz','D2',.7,.7,0,1); pizz(A(37)+1.2,Z(37)-1.6,SLY,96,.45,('clarinet_stac',['A4','F4','D4','F4'])); n(Z(37)-.4,'bassoon','D3',.9,.45,0,.8)
# Multics
pizz(A(38),A(38,'it'),['E2','B2','E2','A#2'],100,.55,('bassoon_stac',['E2','G2','A#2','G2'])); pad(A(38,'it'),A(39)-.1,['E2','A#2','E3'],.42)
pizz(A(39),A(39)+2.7,['E2','F2','E2','F2'],150,.55); r0=A(39)+2.75; n(r0,'gran_cassa','hit',None,1,0,1.3)
for i in range(18): n(r0+i*.12,'timpani','E2' if i%2 else 'F2',.2,.6,0,.7); n(r0+i*.12,'violins_spic','E5' if i%2 else 'F5',.1,.5,.2,.6)
# spreading
SW=('violins_spic',['B4','D5','G5','D5']);pizz(A(40),A(42)-.3,SUN,120,.55,SW); pad(A(40),A(41)-.1,['G2','D3','B3'],.33); 
for i,p in enumerate(('G4','B4','D5','G5')): n(A(40,'loved')+i*.13,'glockenspiel',p,1,.4,.2,.4)
for i in range(3): n(A(41)+2.3+i*.02,'contrabass_pizz','G#1',.8,.7,0,1)
pad(A(42),Z(42)+.7,['G2','D3','B3','D4'],.42); n(Z(42)+.38,'gran_cassa','hit',None,.9,0,1.1); n(Z(42)+.38,'timpani','G2',1.6,.8,0,.8)
# older than computers: harp, recorder, frame drum
OLD=[['D3','A3','D4','F4'],['C3','G3','C4','E4'],['A#2','F3','A#3','D4'],['A2','E3','A3','C#4']]
arp(A(43),A(49)-.8,OLD,'harp',.29,.45,.8); pad(A(43),A(44)-.2,['D2','A2'],.35)
MEL=[('D5',.58),('E5',.29),('F5',.87),('E5',.58),('D5',.58),('C5',.87),('E5',.29),('G5',.87),('F5',.58),('D5',1.16)]
for st in(A(44),A(45),A(47),A(48)):
    t=st+.1
    for p,l in MEL: n(t,'recorder',p,l*.95,.34,.25,.4); t+=l
t=A(44)+2.6
while t<A(48)+4: n(t,'gran_cassa','hit',None,.32,-.1,.4);t+=1.74
# nicknames
pizz(A(49),A(54)-.8,SUN,126,.55,('clarinet_stac',['G4','B4','D5','B4']))
for i,(p,k) in enumerate((('tuba_stac','G2'),('xylophone','D5'),('tuba_stac','C2'),('trombone','A2'))): n(A(50+i),p,k,.5,.6,.1,.8)
# legacy
arp(A(54),A(55)-.4,[['G3','B3','D4','G4'],['E3','G3','B3','E4']],'harp',.3,.38); pad(A(54),A(55)-.4,['G2','D3','B3'],.3,'violas')
pad(A(55),A(56)-.3,['D3','F#3','A3'],.34); n(A(55),'violin','F#4',2.1,.4,.1,.7,attack=.3); n(A(55)+2.1,'violin','E4',2.0,.36,.1,.7,attack=.2)
arp(A(56),A(57)-.5,[['D3','A3','D4','F#4'],['G3','B3','D4','G4'],['A3','C#4','E4','A4']],'harp',.27,.45); pad(A(56),A(57)-.4,['D3','F#3','A3','D4'],.42)
pizz(A(57),A(58)-.6,SLY,96,.45); n(A(58),'gran_cassa','hit',None,.8,0,1); pad(A(58),A(59)-.5,['D2','A2','D3','F#3'],.5)
for i,p in enumerate(('D5','F#5','A5')): n(Z(58)+.1+i*.13,'glockenspiel',p,1.2,.45,.2,.45)
pad(A(59),A(59)+5.8,['D2','G#2','D3','F3'],.45); n(A(59,'and'),'gran_cassa','hit',None,.9,0,1.1)
pizz(A(59)+6.0,DUR-.7,SUN,116,.55,SW); pad(A(59)+6.0,DUR-.3,['G2','D3','B3'],.33)
mu=S.room('''
FX='''
SHT={}
for a,b,c in json.load(open(H+'/shots.json')): SHT.setdefault(b,[]).append(a)
s=lambda q,k=0:SHT[q][k]
def typ(a,b,g=.32,pan=0):
    t=a
    while t<b: add(fx,clack(.6+.4*rng.random(),int(t*97)%97),t,g,pan+rng.uniform(-.2,.2)); t+=rng.uniform(.08,.17)
def boing(f0,f1,d=.3,wob=0): t=np.arange(int(d*SR))/SR; f=f0+(f1-f0)*(t/d)**.6+wob*np.sin(2*np.pi*14*t); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*5/d*.7)*np.minimum(1,t/.006)
def popp(t,g=.3,f=420): add(fx,boing(f,f*2.4,.09),t,g)
def ding(t,g=.3,f=1900): q=np.arange(int(1.1*SR))/SR; add(fx,np.sin(2*np.pi*f*q)*np.exp(-q*5)+.4*np.sin(2*np.pi*f*2.7*q)*np.exp(-q*9),t,g)
def paper(t,g=.3,pan=0): r=noise(.22); r=bp(r,1500,8000); add(fx,r*np.hanning(len(r)),t,g,pan)
def crackle(a,d,g): r=noise(d);q=np.arange(len(r))/SR; add(fx,(lp(r,700)*.8+bp(r,1500,5000)*(rng.random(len(q)//400+1).repeat(400)[:len(q)]>.86)*1.2)*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.2).clip(0),a,g)
rw=boing(900,150,2.6,40); add(fx,rw,64.6,.12); add(fx,whoosh(.8,1),64.5,.5); add(fx,boom(50,.8),67.6,.6)
for i in range(9): r=bp(noise(.28),900,4500); add(fx,r*np.hanning(len(r)),s('p2')+.2+i*.4,.2)
for i in range(5): ding(s('p2')+2.0+i*.33,.12,2300+i*160)
typ(s('p3b'),s('p4')-.1,.3); typ(s('p3b'),s('p4')-.1,.22,.4)
for i in range(30): paper(s('p4')+.4+i*.085,.13,rng.uniform(-.4,.4))
typ(s('p5'),s('p5b'),.34); typ(s('p5b')+.15,s('p5b')+.9,.55); popp(s('p5b')+1.0,.5,260)
for x in(.25,2.15): add(fx,thump(1,120),s('p6')+x,.55); add(fx,whoosh(.35,1),s('p6')+x-.1,.3)
add(fx,whoosh(.8,1),s('p6')+.75,.5); ding(s('p6')+2.55,.32)
for i in range(4): add(fx,thump(1,170),s('p7')+2.85+i*.55,.6,(-.4,.4)[i%2]); add(fx,boing(420,260,.16),s('p7')+2.85+i*.55,.2)
add(fx,boom(46,1.5),A(20,'arpanet'),1.0)
for i in range(7): ding(s('p8')+3.5+i*.45,.1,2200+130*i)
sq=noise(1.8);q=np.arange(len(sq))/SR; add(fx,bp(sq,900,2600)*(np.sin(2*np.pi*5.5*q)>0.2)*.6,s('p8b')+.1,.25); add(fx,thump(1,60),s('p8b')+1.9,.9)
add(fx,bp(noise(.5),500,1600)*np.linspace(0,1,len(bp(noise(.5),500,1600))),s('p9')+2.5,.3)
for i in range(6): add(fx,thump(1,110),s('p9')+2.7+i*.33,.35,.3)
for i in range(3): add(fx,whoosh(.5,1),s('p10b')+.1+i*1.8,.25)
for i in range(12): add(fx,thump(1,130),s('p10c')+.2+i*.4,.22,-.5+i*.08)
add(fx,zap(.25),s('p11')+2.3,.35); ding(s('p11')+2.56,.5,1700)
r=bp(noise(.8),2000,7000); add(fx,r*np.hanning(len(r)),s('p12')+2.6,.3); popp(s('p12')+3.4,.5,240)
add(fx,zap(.5),s('p13')+1.75,.3); add(fx,whoosh(4.2,1),s('p14')+1.0,.3); add(fx,zap(.3),s('p14')+2.9,.25); ding(s('p14')+5.4,.45)
typ(s('p15'),s('p15')+1.5,.42,-.4); r=noise(1.2);q=np.arange(len(r))/SR; add(fx,lp(r,500)*np.hanning(len(r)),s('p15')+1.6,.9); add(fx,boing(500,900,.7,60),s('p15')+1.7,.12); add(fx,thump(1,100),s('p15')+2.75,.6,.4); typ(s('p15')+3.3,s('p15')+3.9,.42,.4)
popp(A(28,'who')-.1,.5,260); popp(A(28,'where')-.1,.5,340); popp(s('p17')+.95,.4,300)
for i,h in enumerate((1.0,1.75,2.5)): t=s('anon')+h; add(fx,thump(1,60),t,1.1); add(fx,clack(1,i),t,.6)
for i,h in enumerate((.55,1.15,1.75)): t=s('anon',1)+h; add(fx,thump(1,60),t,1.1); add(fx,clack(1,i),t,.6)
add(fx,thump(1,55),A(30,'made')-.02,1.2); add(fx,clack(1,5),A(30,'made'),.7)
add(fx,whoosh(.5,1),s('p19')+1.6,.3); ding(s('p19')+2.0,.4,2400); add(fx,boom(48,1.2),s('p20'),.9); popp(A(32,'this')-.1,.45); popp(A(32,'that')-.1,.45,300)
for i in range(4): add(fx,clack(.8,i),s('p21')+.5+i*.7,.25,.3)
typ(s('p22'),A(34,'sent')-.15,.5); add(fx,clack(1,3),A(34,'sent'),1.3); add(fx,thump(1,70),A(34,'sent'),1.0)
r=noise(1.4);q=np.arange(len(r))/SR; add(fx,bp(r,300,3000)*np.hanning(len(r)),s('p22b'),.9); add(fx,zap(.9),s('p22b')+.1,.35)
r=lp(noise(1.0),500); add(fx,r*np.hanning(len(r)),s('p23')+.5,.8); typ(s('p23')+.3,s('p23')+1.9,.5,.4); ding(s('p23')+2.0,.55)
for i in range(4): popp(s('p24')+1.75+i*.16,.4,300+70*i)
for i in range(3): r=lp(noise(1.1),260); add(fx,r*np.hanning(len(r)),s('p24')+.2+i*1.9,.35,.5)
for i in range(9): add(fx,click(1,i),s('p25')+.1+i*.19,.45,rng.uniform(-.6,.6))
for i in range(6): r=bp(noise(.05),1000,9000); add(fx,r,s('p25')+.15+i*.27,.35,rng.uniform(-.6,.6))
popp(A(37,'people')+.2,.45); add(fx,whoosh(.4,1),A(37,'but')-.1,.4)
typ(s('p27'),s('p27')+6.8,.36); typ(s('p28')+.1,s('p28')+1.0,.6); add(fx,boing(800,120,.5,20),s('p28')+1.3,.45); add(fx,whoosh(.6,1),s('p28')+1.3,.8)
typ(s('p29'),s('p29')+2.8,.5)
for i in range(4): add(fx,boing(700,160,.28),s('p29')+.65+i*.75,.3)
for i in range(14): t=s('p29')+3.25+i*.15; add(fx,clack(1,i),t,1.0,rng.uniform(-.4,.4)); add(fx,thump(1,85),t,.5)
r=noise(2.2);q=np.arange(len(r))/SR; add(fx,bp(r,2500,8000)*np.minimum(1,q/.05)*np.exp(-q*1.2),s('p29')+2.85,.4)
for i in range(16): popp(s('p30')+.6+i*.36,.13,380+40*(i%6))
typ(s('p31'),s('p31')+3.4,.26); typ(s('p32'),s('p32')+2.3,.3)
add(fx,bp(noise(.3),400,1500),s('p32')+2.3,.35); add(fx,thump(1,75),s('p32')+2.35,.8); add(fx,thump(1,75),s('p32')+4.6,.6)
t=A(42,'computer')-.12+.65; add(fx,thump(1,50),t,1.4); add(fx,boom(50,.8),t,.8)
for i in range(18): r=bp(noise(.2),700,3500); add(fx,r*np.hanning(len(r)),s('p34')+.2+i*.38,.28,(-.4,.3)[i%2])
add(fx,whoosh(.6,1),s('p35')+2.6,.7); r=lp(noise(4.6),700);q=np.arange(len(r))/SR; add(fx,r*(.5+.5*np.sin(2*np.pi*.4*q))*np.minimum(1,q/.5),s('p35'),.3)
for i in range(16): r=bp(noise(.13),1800,6500); add(fx,r*np.hanning(len(r)),s('p36')+.2+i*.32,.22,.2)
for i in range(5): add(fx,boing(260,420,.1),s('p37')+1.75+i*.24,.3)
r=bp(noise(.4),1500,6000); add(fx,r*np.hanning(len(r)),s('p38')+.95,.5)
for i in range(10): r=bp(noise(.22),1800,6500); add(fx,r*np.hanning(len(r)),s('p38')+2.7+i*.25,.34)
for i in range(12): popp(A(47,'twelve')-.1+i*.05,.2,300+25*i)
typ(s('p40')+.2,s('p40')+5.8,.4); ding(s('p40')+2.6,.35)
for i in range(4): popp(s('anon',2+i)+.02,.5,(260,520,220,160)[i])
add(fx,boing(170,430,.7,30),s('anon',5)+.9,.35)
for i in range(4): add(fx,click(.8,i),s('p46')+.8+i*1.3,.25,rng.uniform(-.5,.5))
for w in('person','sign','place'): popp(A(56,w)-.1,.4,300)
add(fx,boom(46,1.6),s('p50')+.5,1.0); add(fx,whoosh(.9,1),s('p50')+.1,.7); add(fx,boing(300,900,.25),s('p50')+1.7,.3)
for i in range(6): add(fx,boing(200+40*i,120,.35,25),s('p51')+.3+i*.55,.2,rng.uniform(-.5,.5))
add(fx,boing(520,90,.9,30),A(59,'and'),.35); popp(s('p51')+6.1,.5,260)
v,_=sf.read('''
src=src.replace("mu=S.room(",MUSIC.lstrip('\n'),1).replace("v,_=sf.read(",FX.lstrip('\n'),1)
TAME='''
from scipy.ndimage import maximum_filter1d,uniform_filter1d
fe=uniform_filter1d(maximum_filter1d(np.abs(fx*.32).max(1),int(.02*SR)),int(.012*SR)); sp=np.clip((1-du)/.45,0,1)   # effects stay under the voice
lim=.26*(1-sp)+.085*sp; fx=fx*np.minimum(1,lim/(fe+1e-6))[:,None]
mix='''
i=src.index("mix=mu/rms(mu)"); src=src[:i]+TAME.strip('\n')+src[i+4:]
exec(compile(src,'audio','exec'))
if os.environ.get('CHECK'):
    sp=(v/rms(v)*.16); bg=mu/rms(mu)*.05*du[:,None]+fx*.32*(1-.3*(1-du))[:,None]; bg=bg.mean(1); R=[]
    for i in range(0,N-SR,SR//2):
        a=np.sqrt((sp[i:i+SR]**2).mean()); c=np.sqrt((bg[i:i+SR]**2).mean())
        if a>.05: R.append((round(float(20*np.log10(a/(c+1e-6))),1),i/SR))
    print('median',np.median([x for x,_ in R]),'first minute',np.median([x for x,t in R if t<64]),'low',sorted(R)[:24])
if os.environ.get('CHECK'):
    for t in (1,2,3,16,75,198,224,230,233,299,301): 
        w=slice(int(t*SR),int((t+1)*SR)); r=lambda x:round(float(20*np.log10(np.sqrt((x[w]**2).mean())+1e-9)),1); print(t,'voice',r(v/rms(v)*.16),'music',r((mu/rms(mu)*.05*du[:,None]).mean(1)),'fx',r((fx*.32).mean(1)))
