import json,glob,os,collections
o=json.load(open('shorts_source.json')); V={}
for f in sorted(glob.glob('jsonl/*.jsonl')): V[os.path.basename(f)[:-6]]=[json.loads(l) for l in open(f) if l.strip()]
FL={'Uncertain','Guest (name unknown)'}
def sec(t):
    n=0
    for x in t.split(':'): n=n*60+int(x)
    return n
fix=rest=0
for i,R in V.items():
    for r in R:
        if r['who'] in FL and i in o:
            src=V.get(o[i]['video'],[]); ts=[sec(t) for t in o[i]['t']]
            near={x['who'] for x in src if min(abs(sec(x['t'])-t) for t in ts)<=45}
            allq={x['who'] for x in src}
            q=near if near else (allq if len(allq)==1 else set())
            if len(q)==1 and not q&FL: r['who']=q.pop(); r['inferred']=o[i]['video']; fix+=1
        if r['who'] in FL: rest+=1
mv=0
for i,R in V.items():
    if i not in o: continue
    src=V.get(o[i]['video'],[]); ts=[sec(t) for t in o[i]['t']]
    near=[x for x in src if min(abs(sec(x['t'])-t) for t in ts)<=45]
    if not near: continue
    N=collections.Counter(x['topic'] for x in near)
    for r in R:
        if r['topic'] not in N: r['topic']=N.most_common(1)[0][0]; mv+=1
print(mv,'takeaways from clips moved next to their source')
A=[r for i in sorted(V) for r in V[i]]
for n,r in enumerate(A,1): r['id']=n
json.dump(A,open('all.json','w'),ensure_ascii=False,indent=0)
os.makedirs('sort',exist_ok=True); S=collections.defaultdict(list)
for r in A: S[r['topic']].append(r)
for s,R in S.items(): open(f'sort/{s}.txt','w').write('\n'.join(f"#{r['id']} | {r['who']}{' (name inferred)' if 'inferred' in r else ''} | {r['type']} | {r['video']} {r['t']}{' (clip from '+o[r['video']]['video']+')' if r['video'] in o else ''} | {r['title']}\n{r['detail']}" for r in R)+'\n')
print(len(A),'takeaways,',fix,'speakers recovered,',rest,'still uncertain')
