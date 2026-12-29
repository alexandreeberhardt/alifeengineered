import json,re,sys,os,collections
T=os.path.dirname(os.path.abspath(__file__))+'/sort/'
for s in sys.argv[1:]:
    E=[];want=set(map(int,re.findall(r'^#(\d+) \|',open(T+s+'.txt').read(),re.M)));c=collections.Counter();f=0
    try:D=json.load(open(T+s+'.json'))
    except Exception as e: print(s,'JSON',e);continue
    for t in D['subtopics']:
        if not t.get('title') or not t.get('entries'): E.append('empty subtopic')
        for x in t['entries']:
            if isinstance(x,int): c[x]+=1
            else:
                f+=1;c.update(x['ids'])
                if len(set(x['ids']))<2: E.append(f'merge of 1 item {x["ids"]}')
                if not x.get('title') or len(x.get('detail',''))<100: E.append(f'merge without title or detail {x["ids"]}')
    if want-set(c): E.append(f'missing {sorted(want-set(c))}')
    if set(c)-want: E.append(f'unknown {sorted(set(c)-want)}')
    d=[k for k,v in c.items() if v>1]
    if d: E.append(f'duplicated {d}')
    print(s,len(want),'takeaways,',len(D['subtopics']),'subtopics,',f,'merges,',len(E),'errors',*E,sep=' ')
