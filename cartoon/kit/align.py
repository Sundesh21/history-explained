# usage: python align.py <episode folder>   (reads lines.json + voice/, writes voice.wav, timing.json, timing.js)
# Unusual names need a pronunciation in the table below (CMU phonemes), or they are aligned as 'AH'.
# offline forced alignment (pocketsphinx, bundled en-us model) -> exact word times; also trims/gaps the lines into one track
import sys,json,re,os,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder
D=os.path.abspath(sys.argv[1]); L=json.load(open(D+'/lines.json')); SR=48000
PRON={'ethan\'s':'IY TH AH N Z','zuckerman':'Z AH K ER M AH N','zuckerman\'s':'Z AH K ER M AH N Z','geocities':'JH IY OW S IH T IY Z','williamstown':'W IH L Y AH M Z T AW N','utf':'Y UW T IY EH F','unicode':'Y UW N IH K OW D','mojibake':'M OW JH IY B AA K EY','morris':'M AO R AH S','bostic':'B AA S T IH K','berkeley':'B ER K L IY','cornell':'K AO R N EH L','yahoo':'Y AA HH UW','phd':'P IY EY CH D IY','cert':'S ER T','tomlinson':'T AA M L IH N S AH N','email':'IY M EY L','arpanet':'AA R P AH N EH T','massachusetts':'M AE S AH CH UW S AH T S','scribbled':'S K R IH B AH L D','bbn':'B IY B IY EH N','vleck':'V L EH K','multics':'M AH L T IH K S','lapi':'L AA P IY','francesco':'F R AE N CH EH S K OW','amphoras':'AE M F ER AH Z','seville':'S AH V IH L','croydon':'K R OY D AH N','faa':'EH F EY EY','lockheed':'L AA K HH IY D','weiler':'W AY L ER','lizzie\'s':'L IH Z IY Z','magie':'M AH G IY','anspach':'AE N S P AA K','marven':'M AA R V AH N','anti-monopoly':'AE N T IY M AH N AA P AH L IY','antimonopoly':'AE N T IY M AH N AA P AH L IY','darrow':'D EH R OW','quakers':'K W EY K ER Z','oilcloth':'OY L K L AO TH','typo':'T AY P OW','newton':'N UW T AH N','newtons':'N UW T AH N Z'}

GAP=[l.get('gap',.5) for l in L]; t=.45; out=[]; words=[]
for l,g in zip(L,GAP):
    x,sr=sf.read(f"{D}/voice/{l['id']}.wav"); y=resample_poly(x,16000,sr); pcm=(np.clip(y/np.abs(y).max()*.9,-1,1)*32767).astype(np.int16).tobytes()
    ws=[re.sub(r"[^a-z']","",w.lower()) for w in l['text'].split()]
    d=Decoder(lm=None,loglevel='FATAL')
    for w in ws:
        if d.lookup_word(w) is None: d.add_word(w,PRON.get(w,'AH'),True); w in PRON or print('no pronunciation for',w)
    d.set_align_text(' '.join(ws)); d.start_utt(); d.process_raw(pcm,full_utt=True); d.end_utt()
    segs=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if not s.word.startswith('<') and s.word!='(NULL)' and not s.word.startswith('[')]
    if len(segs)!=len(ws):   # alignment slipped: keep what matched, spread the rest over the remaining time
        ok=0
        while ok<min(len(segs),len(ws)) and segs[ok][0].split('(')[0]==ws[ok]: ok+=1
        a0=segs[ok-1][2] if ok else 0; rest=ws[ok:]; tot=sum(len(w)+2 for w in rest); T1=len(x)/sr-.08; c=a0; segs=segs[:ok]
        for w in rest: e=c+(T1-a0)*(len(w)+2)/tot; segs.append((w,c,e)); c=e
        print('estimated the last',len(rest),'word(s) of',l['id'])
    for (w,a,b),orig in zip(segs,l['text'].split()): words.append({'w':orig,'t0':round(t+a,3),'t1':round(t+b,3),'line':l['id']})
    out.append((t,resample_poly(x,SR,sr))); t+=len(x)/sr+g
DUR=round(t,2); buf=np.zeros(int(DUR*SR))
for a,x in out: i=int(a*SR); buf[i:i+len(x)]+=x
sf.write(D+'/voice.wav',buf/np.abs(buf).max()*.9,SR); json.dump({'dur':DUR,'words':words},open(D+'/timing.json','w'))
open(D+'/timing.js','w').write('const TIMING='+json.dumps({'dur':DUR,'words':words})+';')
print(DUR); print(' '.join(f"{w['w']}@{w['t0']}" for w in words))
