"""pack.py <episode>: subtitles and the upload text (out/captions.srt, out/upload.md) from meta.json and timing.json."""
import sys,json,os
H=os.path.abspath(sys.argv[1]); M=json.load(open(H+'/meta.json')); T=json.load(open(H+'/timing.json')); L={}
for q in T['words']: L.setdefault(q['line'],[]).append(q)
f=lambda t:"%02d:%02d:%02d,%03d"%(t//3600,t%3600//60,t%60,int(t%1*1000)); out=[]; n=0
for v in L.values():
    c=[]
    for i,q in enumerate(v):
        c.append(q)
        if len(c)>=7 or q['w'][-1] in '.?!' or (q['w'][-1] in ',:' and len(c)>3) or i==len(v)-1:
            n+=1; e=v[i+1]['t0'] if i+1<len(v) else q['t1']+.25; out.append(f"{n}\n{f(c[0]['t0'])} --> {f(e)}\n{' '.join(x['w'] for x in c)}\n"); c=[]
os.makedirs(H+'/out',exist_ok=True); open(H+'/out/captions.srt','w').write('\n'.join(out))
ch=[(0 if i==0 else L[k][0]['t0'],t) for i,(k,t) in enumerate(M['chapters'])]; mm=lambda t:"%d:%02d"%(int(t)//60,int(t)%60)
assert all(b[0]-a[0]>=10 for a,b in zip(ch,ch[1:])),'YouTube needs chapters at least 10 seconds apart: %s'%[(mm(a),b) for a,b in ch]
tags=', '.join(M['tags']); assert len(tags)<=480,'too many tags: %d characters'%len(tags); assert len(M['title'])<=70,'title too long'
b=lambda s:"```\n"+s.strip()+"\n```\n"; h=' '.join([json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','channel.json')))['brand_hashtag']]+M['hashtags']); S=M['short']
desc=M['description'].strip()+"\n\nCHAPTERS\n"+'\n'.join(mm(t)+' '+x for t,x in ch)+"\n\nSOURCES\n"+'\n'.join('- '+x for x in M['sources'])+"\n\nCartoon re-creation: the characters are not real likenesses. "+M.get('jokes','').strip()+"\nNarration uses an AI voice.\n\n"+h
open(H+'/out/upload.md','w').write(f"""# {M['title']}

**Full episode:** {mm(T['dur'])} (`episode.mp4`). **Vertical video:** `short.mp4`. Watch both once with sound before posting.

## YouTube: full episode
Thumbnail: `thumbnail.jpg`. Subtitles: `captions.srt`. Category: Education. Not made for kids.

**Title**
{b(M['title'])}
**Other title ideas:** {' / '.join(M.get('titles',[]))}

**Description**
{b(desc)}
**Tags**
{b(tags)}
**Pinned comment**
{b(M['comment'])}
**End screen:** last 8 seconds, video card on the left, subscribe button on the right.

## YouTube Shorts (`short.mp4`)
Set **Related video** to the full episode once it is public.
{b(S['title']+' '+M['hashtags'][0])}{b(S['caption']+chr(10)+'Narration uses an AI voice.'+chr(10)+'#shorts '+h)}
## TikTok (cover: `cover.jpg`, turn on the AI-generated label)
{b(S['caption']+chr(10)+'#learnontiktok '+h)}
## Instagram and Facebook Reels (cover: `cover.jpg`)
{b(S['caption']+chr(10)+M['comment']+chr(10)+h)}
## X
{b(S.get('x',S['caption']))}
## Double-check before posting
{chr(10).join('- '+x for x in M.get('check',['Nothing flagged.']))}
""")
print('pack ok',n,'subtitles;',mm(T['dur']))
