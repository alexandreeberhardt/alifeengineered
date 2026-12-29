"""Check translated batches against their French source.

Usage: python3 -I check.py <batch> [<batch> ...]     e.g. check.py t01 t02 m01
ERR lines must all be fixed. NUM lines must be checked by hand: fix real mistakes, leave legitimate differences.
"""
import json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
FRENCH = {"les", "des", "une", "est", "dans", "avec", "sont", "cette", "leur", "leurs", "aux", "très", "être", "mais",
          "donc", "il", "elle", "ils", "nous", "vous", "ses", "ces", "du", "et", "ne", "faut", "peut", "c'est",
          "n'est", "d'un", "d'une", "qu'il", "pour", "sur", "que", "qui", "pas", "à"}


def french_words(text):
    return FRENCH & set(re.findall(r"[a-zàâçéèêëîïôûùœ']+", text.lower().replace('’', "'")))


def numbers(text):
    text = re.sub(r'(?<=\d)[ \u00a0\u202f.,](?=\d)', '', text)  # 20 000, 20,000 and 1,5, 1.5 compare equal
    return Counter(re.findall(r'\d+', text))


total_err = total_num = total_items = 0
for batch in sys.argv[1:]:
    src = json.load(open(f'{HERE}/fr/{batch}.json'))
    path = f'{HERE}/en/{batch}.json'
    if not os.path.exists(path):
        print(batch, 'ERR missing file', path); total_err += 1; continue
    try:
        out = json.load(open(path))
    except Exception as e:
        print(batch, 'ERR invalid JSON:', e); total_err += 1; continue
    if not isinstance(out, list) or [o.get('id') if isinstance(o, dict) else None for o in out] != [s['id'] for s in src]:
        print(batch, 'ERR ids differ from the source (same ids, same order expected)'); total_err += 1; continue
    for s, o in zip(src, out):
        total_items += 1
        fields = [('title', 'title_fr', 0.45, 1.6, 2)] + ([('detail', 'detail_fr', 0.65, 1.2, 3)] if 'detail_fr' in s else [])
        want = {'id'} | {f[0] for f in fields}
        if set(o) != want:
            print(batch, s['id'], 'ERR keys', sorted(o), 'expected', sorted(want)); total_err += 1; continue
        for en_key, fr_key, low, high, max_french in fields:
            en, fr = o[en_key], s[fr_key]
            if not isinstance(en, str) or not en.strip():
                print(batch, s['id'], f'ERR empty {en_key}'); total_err += 1; continue
            ratio = len(en) / len(fr)
            if len(fr) >= 25 and not low <= ratio <= high:
                print(batch, s['id'], f'ERR {en_key} length is {ratio:.2f}x the French (expected {low} to {high}): nothing dropped, nothing added'); total_err += 1
            found = french_words(en)
            if len(found) >= max_french:
                print(batch, s['id'], f'ERR {en_key} still looks French: {sorted(found)}'); total_err += 1
            if numbers(en) != numbers(fr):
                a, b = numbers(fr), numbers(en)
                print(batch, s['id'], f'NUM {en_key}: only in French {sorted((a - b).elements())}, only in English {sorted((b - a).elements())}'); total_num += 1
print(f'{len(sys.argv) - 1} batches, {total_items} items checked, {total_err} ERR, {total_num} NUM')
