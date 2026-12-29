"""Build the English data from the French repository and the translated batches.

Usage: python3 -I apply.py [path to the alifeengineered_fr repo]
Reads en/*.json (see make_batches.py and prompt.md), writes ../jsonl/, ../shorts_source.json and ../sort/*.json.
Then run prepare.py and render.py from the _work folder.
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '../../../../alifeengineered_fr')
SRC = os.path.join(FR, 'connaissances/_travail/')
OUT = os.path.join(HERE, '../')

TOPIC = {
    'promotion': 'promotion', 'visibilite': 'visibility', 'communication': 'communication', 'leadership': 'leadership',
    'manager-et-politique': 'manager-and-politics', 'entretien-comportemental': 'behavioral-interview',
    'entretien-technique': 'technical-interview', 'recherche-emploi': 'job-search',
    'negociation-salaire': 'salary-negotiation', 'argent': 'money', 'reseau-et-mentors': 'network-and-mentors',
    'choix-de-carriere': 'career-choices', 'ia': 'ai', 'technique-et-metier': 'engineering-craft',
    'apprentissage': 'learning', 'productivite': 'productivity', 'mental-et-equilibre': 'mindset-and-balance',
    'entreprendre-et-contenu': 'entrepreneurship-and-content', 'culture-entreprise': 'company-culture',
}
TYPE = {'conseil': 'advice', 'methode': 'method', 'critere': 'criterion', 'question': 'question',
        'exemple': 'example', 'anecdote': 'anecdote', 'opinion': 'opinion', 'chiffre': 'figure'}
WHO = {'Incertain': 'Uncertain', 'Invité (nom inconnu)': 'Guest (name unknown)'}

en = {}
for path in glob.glob(f'{HERE}/en/*.json'):
    for item in json.load(open(path)):
        assert item['id'] not in en, item['id']
        en[item['id']] = item

# Takeaways: one file per video, same rows in the same order.
# A takeaway's id is its rank across the sorted files, as prepare.py numbers them.
french = json.load(open(SRC + 'tous.json'))
os.makedirs(OUT + 'jsonl', exist_ok=True)
n = 0
for path in sorted(glob.glob(SRC + 'jsonl/*.jsonl')):
    rows = []
    for line in open(path):
        if not line.strip():
            continue
        r = json.loads(line)
        n += 1
        assert french[n - 1]['id'] == n and french[n - 1]['titre'] == r['titre'], (path, n)
        rows.append({'video': r['video'], 't': r['t'], 'who': WHO.get(r['qui'], r['qui']), 'topic': TOPIC[r['sujet']],
                     'type': TYPE[r['type']], 'title': en[n]['title'], 'detail': en[n]['detail'], 'quote': r['citation']})
    with open(OUT + 'jsonl/' + os.path.basename(path), 'w') as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + '\n' for r in rows)
assert n == len(french)

shorts = json.load(open(SRC + 'shorts_origine.json'))
json.dump({k: {'video': v['video'], 'share': v['part'], 't': v['t']} for k, v in shorts.items()},
          open(OUT + 'shorts_source.json', 'w'), indent=1)

# Sorting: same subtopics, same entries, same merges, with translated titles and details.
os.makedirs(OUT + 'sort', exist_ok=True)
merges = 0
for fr_topic, topic in TOPIC.items():
    subtopics, k = [], 0
    for s_index, s in enumerate(json.load(open(f'{SRC}tri/{fr_topic}.json'))['sous_themes']):
        entries = []
        for e in s['fiches']:
            if isinstance(e, int):
                entries.append(e)
            else:
                t = en[f'M-{fr_topic}-{k}']
                k += 1
                entries.append({'ids': e['ids'], 'title': t['title'], 'detail': t['detail']})
        subtopics.append({'title': en[f'S-{fr_topic}-{s_index}']['title'], 'entries': entries})
    titles = [s['title'] for s in subtopics]
    assert len(set(titles)) == len(titles), f'two subtopics of {topic} have the same title'
    merges += k
    json.dump({'subtopics': subtopics}, open(f'{OUT}sort/{topic}.json', 'w'), ensure_ascii=False, indent=1)
print(n, 'takeaways,', merges, 'merged entries,', len(TOPIC), 'topics')
