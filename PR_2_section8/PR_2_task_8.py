import json
import math
import re
from collections import Counter
import matplotlib.pyplot as plt

JSON_FILE = 'samsung.json'
STOP_FILE = 'stop.txt'
OUT_FILE = 'words.txt'
M = 50

with open(JSON_FILE, encoding='utf-8') as f:
    data = json.load(f)
hits = data['hits']['hits']
docs = [(h['_source'].get('title', '') or '') + ' ' + (h['_source'].get('textBody', '') or '')
        for h in hits]
print('Кількість документів D:', len(docs))


def tokenize(text):
    text = re.sub(r'[^A-Za-zА-Яа-яІіЇїЄєҐґ\']+', ' ', text).upper()
    return [w.strip("'") for w in text.split() if len(w.strip("'")) >= 3]


tokens_per_doc = [tokenize(d) for d in docs]
all_tokens = [w for ts in tokens_per_doc for w in ts]
print('Усього слів:', len(all_tokens), '| унікальних:', len(set(all_tokens)))

tf = Counter(all_tokens)
print('\nНайчастотніші слова (зі стоп-словами):')
print(tf.most_common(10))

with open(STOP_FILE, encoding='utf-8') as f:
    stop = {w.strip().upper() for w in f if w.strip()}
keywords = [(w, n) for w, n in tf.most_common() if w not in stop][:M]

print(f'\nТоп-{min(20, M)} найвагоміших слів (частотний метод):')
for j, (w, n) in enumerate(keywords[:20], 1):
    print(j, w, n)

with open(OUT_FILE, 'w', encoding='utf-8') as f:
    for w, n in keywords:
        f.write(f'{n} {w}\n')

N = len(docs)
df = Counter(w for ts in tokens_per_doc for w in set(ts))
lens = [max(len(ts), 1) for ts in tokens_per_doc]
cnt = [Counter(ts) for ts in tokens_per_doc]

tfidf = {w: sum(c[w] / L for c, L in zip(cnt, lens) if w in c) * math.log(N / df[w]) for w in tf}

def dispersion(w):
    p = [c[w] / L for c, L in zip(cnt, lens)]
    mean = sum(p) / N
    var = sum((x - mean) ** 2 for x in p) / N
    return math.sqrt(var) / mean if mean else 0.0

cand = [w for w, n in tf.items() if w not in stop and n >= 20]
disp = {w: dispersion(w) for w in cand}

top_tf = [w for w, _ in keywords[:20]]
top_tfidf = [w for w, _ in sorted(((w, v) for w, v in tfidf.items() if w not in stop),
                                  key=lambda x: -x[1])[:20]]
top_disp = sorted(disp, key=disp.get, reverse=True)[:20]
print('\nTop-20 за TF-IDF:      ', top_tfidf)
print('Top-20 за дисперсією:  ', top_disp)
print('Збіг TF і TF-IDF:', len(set(top_tf) & set(top_tfidf)), 'зі 20')
print('Збіг TF і дисперсії:', len(set(top_tf) & set(top_disp)), 'зі 20')

fig, ax = plt.subplots(figsize=(9, 6))
ws, ns = zip(*keywords[:20])
ax.barh(ws[::-1], ns[::-1], color='#3b6ea5')
ax.set_xlabel('Частота tf(t)'); ax.set_title('Найвагоміші слова за запитом «Samsung»')
fig.tight_layout(); fig.savefig('fig_keywords.png', dpi=110)
