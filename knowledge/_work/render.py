import json,re,glob,os,collections,shutil
K='../';T='../../transcriptions/'
A={r['id']:r for r in json.load(open('all.json'))}
src={f[-14:-3]:f for f in glob.glob(T+'*/*.md')}
ti={i:open(f).readline()[2:].strip() for i,f in src.items()}
def sec(t):
    n=0
    for x in t.split(':'): n=n*60+int(x)
    return n
who=lambda r:r['who']+(' (name inferred)' if 'inferred' in r else '')
esc=lambda s:s.replace('[','(').replace(']',')')
link=lambda r:f"[{esc(ti[r['video']])}, {r['t']}](https://www.youtube.com/watch?v={r['video']}&t={sec(r['t'])}s)"
pl=lambda n,one,many:f"{n} {one if n==1 else many}"
def entry(R,title,detail,h):
    o=f"{h} {title}\n\n*{'; '.join(dict.fromkeys(who(r) for r in R))} · {', '.join(dict.fromkeys(r['type'] for r in R))}*\n\n{detail}\n\n"
    for r in sorted(R,key=lambda r:r['who']!='Steve Huynh'):
        if r['quote']: o+=f"> {r['quote']}"+(f" ({r['who']})" if len({x['who'] for x in R})>1 else '')+"\n\n"
    return o+('Sources: ' if len(R)>1 else 'Source: ')+'; '.join(link(r) for r in R)+'\n\n'
C=dict(re.findall(r'^- ([a-z-]+): (.*)$',open('prompt-extract.md').read().split('## Topics')[1],re.M))
NAME={'promotion':'Promotion and levels','visibility':'Visibility','communication':'Communication','leadership':'Leadership','manager-and-politics':'Manager and office politics','behavioral-interview':'Behavioral interview','technical-interview':'Technical interview','job-search':'Job search','salary-negotiation':'Negotiation and salary','money':'Money','network-and-mentors':'Network and mentors','career-choices':'Career choices','ai':'AI','engineering-craft':'Engineering craft','learning':'Learning','productivity':'Productivity','mindset-and-balance':'Mindset and balance','entrepreneurship-and-content':'Entrepreneurship and content creation','company-culture':'Company culture'}
for d in('by-topic','by-video'): shutil.rmtree(K+d,ignore_errors=True); os.makedirs(K+d)
idx=[];seen=collections.Counter();tf=0
for s in C:
    D=json.load(open(f'sort/{s}.json'));n=f=0;b='';toc=''
    for t in D['subtopics']:
        b+=f"## {t['title']}\n\n"; toc+=f"- {t['title']} ({len(t['entries'])})\n"
        for x in t['entries']:
            ids=[x] if isinstance(x,int) else x['ids']; R=[A[i] for i in ids]; seen.update(ids); n+=len(ids); f+=1
            b+=entry(R,*( (R[0]['title'],R[0]['detail']) if isinstance(x,int) else (x['title'],x['detail'])),'###')
    txt=f"# {NAME[s]}\n\n{C[s][0].upper()+C[s][1:]}.\n\nSubtopics, with their number of entries and the line where they start:\n\n{toc}\n{b}"
    li={l[3:]:n for n,l in enumerate(txt.split('\n'),1) if l.startswith('## ')}
    for t in D['subtopics']: txt=txt.replace(f"- {t['title']} ({len(t['entries'])})\n",f"- {t['title']} ({pl(len(t['entries']),'entry','entries')}, line {li[t['title']]})\n",1)
    open(f'{K}by-topic/{s}.md','w').write(txt)
    idx.append((s,f,n,[t['title'] for t in D['subtopics']])); tf+=f
assert set(seen)==set(A) and max(seen.values())==1
V=collections.defaultdict(list)
for r in A.values(): V[r['video']].append(r)
for i,R in V.items():
    b=f"# {ti[i]}\n\n[Watch the video](https://www.youtube.com/watch?v={i}) · {pl(len(R),'takeaway','takeaways')}\n\n"
    for r in R: b+=f"## {r['title']}\n\n*{r['t']} · {who(r)} · {r['type']} · {NAME[r['topic']]}*\n\n{r['detail']}\n\n"+(f"> {r['quote']}\n\n" if r['quote'] else '')
    open(K+'by-video/'+os.path.basename(src[i]),'w').write(b)
o=f"""# Knowledge base: A Life Engineered

{len(A)} takeaways from {len(V)} videos by Steve Huynh, grouped into {tf} entries sorted by topic.

## How to use it

- Open the topic file, read the list of subtopics at the top, then read from the line given. The files are long: do not read them whole.
- To give advice: look for the "advice", "method" and "anecdote" entries of the topic.
- For a mock interview: `by-topic/behavioral-interview.md` and `by-topic/technical-interview.md`, "question", "criterion" and "example" entries.
- Each entry says who is speaking. Only the entries by Steve Huynh are his own ideas. A guest's ideas are quoted with the guest's name. "Uncertain" and "Guest (name unknown)" are not to be attributed to Steve.
- "(name inferred)": a Short whose speaker comes from the video it was cut from.
- Quotes come from automatic subtitles and may contain mistakes. Figures and opinions date from the video.
- Titles and details were written in French, then translated into English by a model. The quotes are the original English.

## Topics

"""
for s,f,n,L in idx: o+=f"### [{NAME[s]}](by-topic/{s}.md)\n\n{pl(f,'entry','entries')} ({pl(n,'takeaway','takeaways')}). {'; '.join(L)}.\n\n"
o+="## By video\n\n| Video | Takeaways |\n|---|---|\n"
for i in sorted(V,key=lambda i:os.path.basename(src[i]),reverse=True): o+=f"| [{esc(ti[i]).replace('|','/')}](by-video/{os.path.basename(src[i])}) | {len(V[i])} |\n"
open(K+'index.md','w').write(o)
print(len(A),'takeaways',tf,'entries',len(V),'videos')
