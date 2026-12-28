# usage: python align.py <episode folder>   (reads lines.json + voice/, writes voice.wav, timing.json, timing.js)
# Unusual names need a pronunciation in the table below (CMU phonemes), or they are aligned as 'AH'.
# offline forced alignment (pocketsphinx, bundled en-us model) -> exact word times; also trims/gaps the lines into one track
import sys,json,re,os,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from pocketsphinx import Decoder
D=os.path.abspath(sys.argv[1]); L=json.load(open(D+'/lines.json')); SR=48000
GAP=[l.get('gap',.5) for l in L]; t=.45; out=[]; words=[]
for l,g in zip(L,GAP):
    x,sr=sf.read(f"{D}/voice/{l['id']}.wav"); y=resample_poly(x,16000,sr); pcm=(np.clip(y/np.abs(y).max()*.9,-1,1)*32767).astype(np.int16).tobytes()
    ws=[re.sub(r"[^a-z']","",w.lower()) for w in l['text'].split()]
    d=Decoder(lm=None,loglevel='FATAL')
    for w in ws:
        if d.lookup_word(w) is None: d.add_word(w,{'tomlinson':'T AA M L IH N S AH N','email':'IY M EY L','arpanet':'AA R P AH N EH T','massachusetts':'M AE S AH CH UW S AH T S'}[w] if w in('tomlinson','email','arpanet','massachusetts') else 'S K R IH B AH L D' if w=='scribbled' else 'AH',True); print('added',w)
    d.set_align_text(' '.join(ws)); d.start_utt(); d.process_raw(pcm,full_utt=True); d.end_utt()
    segs=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if not s.word.startswith('<') and s.word!='(NULL)' and not s.word.startswith('[')]
    assert len(segs)==len(ws),(l['id'],segs,ws)
    for (w,a,b),orig in zip(segs,l['text'].split()): words.append({'w':orig,'t0':round(t+a,3),'t1':round(t+b,3),'line':l['id']})
    out.append((t,resample_poly(x,SR,sr))); t+=len(x)/sr+g
DUR=round(t,2); buf=np.zeros(int(DUR*SR))
for a,x in out: i=int(a*SR); buf[i:i+len(x)]+=x
sf.write(D+'/voice.wav',buf/np.abs(buf).max()*.9,SR); json.dump({'dur':DUR,'words':words},open(D+'/timing.json','w'))
open(D+'/timing.js','w').write('const TIMING='+json.dumps({'dur':DUR,'words':words})+';')
print(DUR); print(' '.join(f"{w['w']}@{w['t0']}" for w in words))
