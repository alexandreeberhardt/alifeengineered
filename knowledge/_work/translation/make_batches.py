"""Split the French knowledge base into batches for translation.

Usage: python3 -I make_batches.py [path to the alifeengineered_fr repo]
Writes fr/tNN.json (takeaways) and fr/mNN.json (merged entries and subtopic headings).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FR = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '../../../../alifeengineered_fr')
W = os.path.join(FR, 'connaissances/_travail/')
TAKEAWAYS_PER_BATCH = 100
MERGED_PER_BATCH = 60

topics = re.findall(r'^- ([a-z-]+) : ', open(W + 'consigne.md').read().split('## Sujets')[1], re.M)
all_takeaways = json.load(open(W + 'tous.json'))

takeaways = [
    {'id': r['id'], 'who': r['qui'], 'type': r['type'], 'title_fr': r['titre'], 'detail_fr': r['detail'], 'quote': r['citation']}
    for topic in topics for r in all_takeaways if r['sujet'] == topic
]
assert len(takeaways) == len(all_takeaways)

merged = []  # per topic: its subtopic headings, then its merged entries
for topic in topics:
    subtopics = json.load(open(f'{W}tri/{topic}.json'))['sous_themes']
    merged += [{'id': f'S-{topic}-{k}', 'title_fr': s['titre']} for k, s in enumerate(subtopics)]
    entries = [e for s in subtopics for e in s['fiches'] if not isinstance(e, int)]
    merged += [{'id': f'M-{topic}-{k}', 'title_fr': e['titre'], 'detail_fr': e['detail']} for k, e in enumerate(entries)]

os.makedirs(os.path.join(HERE, 'fr'), exist_ok=True)
os.makedirs(os.path.join(HERE, 'en'), exist_ok=True)


def write(prefix, items, size):
    for n in range(0, len(items), size):
        name = f'{prefix}{n // size + 1:02}'
        json.dump(items[n:n + size], open(f'{HERE}/fr/{name}.json', 'w'), ensure_ascii=False, indent=1)
        print(name, len(items[n:n + size]), 'items')


write('t', takeaways, TAKEAWAYS_PER_BATCH)
# Count a heading as a fraction of a merged entry so that batches stay the same size.
sized, weight = [[]], 0
for item in merged:
    w = 1 if 'detail_fr' in item else 0.15
    if weight + w > MERGED_PER_BATCH:
        sized.append([]); weight = 0
    sized[-1].append(item); weight += w
for n, items in enumerate(sized, 1):
    json.dump(items, open(f'{HERE}/fr/m{n:02}.json', 'w'), ensure_ascii=False, indent=1)
    print(f'm{n:02}', len(items), 'items')
