import json, re, sys

p = 'parts/2026-12-09/'
for f in ['theme', 'chinese', 'poem', 'english', 'listening']:
    try:
        d = json.load(open(p + f + '.json', encoding='utf-8'))
        print(f, 'JSON ok')
    except Exception as e:
        print(f, 'JSON FAIL', e)
        continue

d = json.load(open(p + 'chinese.json', encoding='utf-8'))
body = ''.join(d['body'])
print('  chinese chars_nospace', len(re.sub(r'\s', '', body)),
      'hanzi', len(re.findall(r'[\u4e00-\u9fff]', body)),
      'paras', len(d['body']))
print('  explain', len(d['explain']), 'words', len(d['words']),
      'expr', len(d['expressions']), 'tech', len(d['techniques']))
print('  ascii_dq_in_body', '"' in body)

try:
    e = json.load(open(p + 'english.json', encoding='utf-8'))
    eb = ' '.join(e['body'])
    print('  english words', len(eb.split()), 'paras', len(e['body']),
          'trans', len(e['translation']), 'vocab', len(e['vocab']),
          'collo', len(e['collocations']), 'phr', len(e['phrases']),
          'pat', len(e['patterns']), 'gram', len(e['grammar']),
          'q', len(e['questions']))
    print('  summary chars', len(re.sub(r'\s', '', e['summary'])))
except Exception as ex:
    print('  english skip', ex)

try:
    l = json.load(open(p + 'listening.json', encoding='utf-8'))
    lw = ' '.join(x['en'] for x in l['lines'])
    print('  listening words', len(lw.split()), 'lines', len(l['lines']))
except Exception as ex:
    print('  listening skip', ex)
