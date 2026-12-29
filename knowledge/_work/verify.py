import json,re,sys,glob,os
B=os.path.dirname(os.path.abspath(__file__))+'/../../';J=B+'knowledge/_work/jsonl/'
S=set(re.findall(r'^- ([a-z-]+): ',open(B+'knowledge/_work/prompt-extract.md').read().split('## Topics')[1],re.M))
T={'advice','method','criterion','question','example','anecdote','opinion','figure'}
K={'video','t','who','topic','type','title','detail','quote'}
n=lambda s:' '.join(re.findall(r"[a-z0-9]+",s.lower().replace('’',"'").replace("'",'')))
ids=sys.argv[1:] or [os.path.basename(f)[:-3][-11:] for f in glob.glob(B+'transcriptions/*/*.md')]
err=tot=0
for i in ids:
    e=[]; src=[f for f in glob.glob(B+'transcriptions/*/*.md') if f.endswith('_'+i+'.md')]
    p=J+i+'.jsonl'
    if not src or not os.path.exists(p): print(i,'MISSING FILE');err+=1;continue
    x=open(src[0]).read(); stamps=set(re.findall(r'^\[([\d:]+)\]',x,re.M)); nx=n(re.sub(r'\n\n\[[\d:]+\]',' ',re.sub(r'\[(?!\d)[^\]]*\]',' ',x)))
    par={a:n(re.sub(r'\[(?!\d)[^\]]*\]',' ',b)) for a,b in re.findall(r'^\[([\d:]+)\] (.*)$',x,re.M)}
    rows=[l for l in open(p) if l.strip()]
    if not rows: e.append('empty')
    last=0
    for k,l in enumerate(rows,1):
        try:o=json.loads(l)
        except Exception as z: e.append(f'l.{k} JSON {z}');continue
        if set(o)!=K: e.append(f'l.{k} fields {set(o)^K}');continue
        if o['video']!=i: e.append(f'l.{k} video')
        if o['t'] not in stamps: e.append(f"l.{k} timestamp {o['t']} missing")
        if o['topic'] not in S: e.append(f"l.{k} topic {o['topic']}")
        if o['type'] not in T: e.append(f"l.{k} type {o['type']}")
        if len(o['detail'])<70: e.append(f'l.{k} detail too short')
        if o['quote'] and n(o['quote']) not in nx: e.append(f"l.{k} quote not found: {o['quote'][:70]}")
        elif o['quote'] and n(o['quote']) not in par.get(o['t'],''): e.append(f"l.{k} quote outside paragraph {o['t']} (fix t, or shorten the quote if it spans two paragraphs): {o['quote'][:60]}")
        tot+=1
    for z in e: print(i,z)
    err+=len(e)
print(f'{len(ids)} videos, {tot} takeaways, {err} errors')
