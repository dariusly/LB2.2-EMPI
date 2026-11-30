import json, random
random.seed(5)
topic = ['Samsung', 'Galaxy', 'phone', 'smartphone', 'Fold', 'watch', 'display', 'mobile', 'camera',
         'chip', 'screen', 'device', 'market', 'Apple', 'Google', 'India', 'company', 'battery',
         'Android', 'foldable', 'processor', 'launch', 'sales', 'Exynos', 'tablet', 'OLED']
filler = ['the', 'a', 'of', 'and', 'to', 'in', 'is', 'that', 'it', 'for', 'on', 'with', 'as', 'was', 'are',
          'this', 'by', 'at', 'from', 'be', 'has', 'have', 'will', 'new', 'its', 'also', 'said', 'which',
          'an', 'or', 'but', 'not', 'their', 'more', 'than', 'about', 'after', 'one', 'year']
other = ['report', 'price', 'users', 'update', 'software', 'announced', 'customers', 'model', 'series',
         'release', 'features', 'storage', 'memory', 'design', 'industry', 'analysts', 'quarter']
w_topic = [30, 18, 6, 5, 5, 4, 4, 4, 3, 3, 3, 3, 3, 3, 3, 2, 3, 2, 2, 2, 2, 2, 2, 1, 1, 1]
def sent(n):
    ws = []
    for _ in range(n):
        r = random.random()
        ws.append(random.choices(topic, w_topic)[0] if r < .28 else
                  random.choice(other) if r < .45 else random.choice(filler))
    ws[0] = ws[0].capitalize()
    return ' '.join(ws) + random.choice(['.', '.', '!', ';'])
hits = []
for i in range(300):
    title = sent(random.randint(5, 9)).rstrip('.!;')
    body = ' '.join(sent(random.randint(9, 18)) for _ in range(random.randint(6, 14)))
    hits.append({'_index': 'hb', '_id': str(i), '_score': round(random.uniform(1, 9), 3),
                 '_source': {'title': title, 'textBody': body, 'source': 'demo'}})
json.dump({'took': 5, 'timed_out': False, 'hits': {'total': {'value': len(hits), 'relation': 'eq'},
          'hits': hits}}, open('samsung.json', 'w'), ensure_ascii=False, indent=1)
open('stop.txt', 'w').write('\n'.join(filler + ['i', 'you', 'we', 'they', 'he', 'she', 'if', 'so', 'were',
                                                'been', 'had', 'would', 'can', 'could', 'all', 'into']))
