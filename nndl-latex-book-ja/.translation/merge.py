"""merge.py CH : build /home/claude/vi/chapters/CH.tex from blocks + translations; report checks."""
import json, sys, re, glob, collections, os
ch = sys.argv[1]
LANG = os.environ.get("NNDL_LANG", "vi")
d = json.load(open(f'/home/claude/work/{ch}.json'))
vi = {}
for f in sorted(glob.glob(f'/home/claude/{LANG}_work/{ch}/*.txt')):
    txt = open(f, encoding='utf-8').read()
    parts = re.split(r'^@@@ (\d+)[ \t]*\n', txt, flags=re.M)
    for i in range(1, len(parts), 2):
        vi[int(parts[i])] = parts[i+1].rstrip('\n')

EQ_SUBS = {'vi': [(r'\textrm{output}', r'\textrm{đầu ra}'), (r'\textrm{if}', r'\textrm{nếu}'),
           (r'\mathrm{threshold}', r'\textrm{ngưỡng}')],
           'zh': [(r'\textrm{output}', r'\textrm{输出}'), (r'\textrm{if}', r'\textrm{若}'),
           (r'\mathrm{threshold}', r'\textrm{阈值}')],
           'ja': [(r'\textrm{output}', r'\textrm{出力}'), (r'\textrm{if}', r'\textrm{if}'),
           (r'\mathrm{threshold}', r'\textrm{閾値}')],
           'ko': [(r'\textrm{output}', r'\textrm{출력}'), (r'\textrm{if}', r'\textrm{if}'),
           (r'\mathrm{threshold}', r'\textrm{임계값}')]}[LANG]
def sig(s):
    """structural signature that must survive translation"""
    m = re.findall(r'\\\((.*?)\\\)', s, flags=re.S) + re.findall(r'\\\[(.*?)\\\]', s, flags=re.S) \
        + re.findall(r'(?<!\\)\$(.+?)(?<!\\)\$', s, flags=re.S)
    m = [re.sub(r'\\(textrm|text|mbox)\{[^{}]*\}', '', x) for x in m]   # allow words inside math to change
    m = [re.sub(r'\s+', '', x) for x in m]
    links = re.findall(r'\\(href|url|hyperlink|label|ref|eqref|hypertarget|nndlimg|nndlfig|nndltikz|nndldiagram)\{([^{}]*)\}', s)
    envs = re.findall(r'\\(begin|end)\{([a-z*]+)\}', s)
    return collections.Counter(m), collections.Counter(links), collections.Counter(envs), s.count(r'\footnote{'), s.count(r'\item')
out, problems, done, todo = [], [], 0, 0
for b in d:
    en = b['en']
    if b['tr']:
        if b['id'] in vi:
            v = vi[b['id']]; done += 1
            se, sv = sig(en), sig(v)
            names = ['math', 'links', 'envs', 'footnotes', 'items']
            for n, a, c in zip(names, se, sv):
                if a != c:
                    if isinstance(a, collections.Counter):
                        problems.append(f"  block {b['id']} {n}: missing {dict(a-c)} extra {dict(c-a)}")
                    else:
                        problems.append(f"  block {b['id']} {n}: en {a} vi {c}")
            if v.count('{') - v.count('}') != en.count('{') - en.count('}'):
                problems.append(f"  block {b['id']} braces: vi {v.count('{')}/{v.count('}')} en {en.count('{')}/{en.count('}')}")
            out.append(v)
        else:
            todo += 1; out.append(en)
    else:
        for a, c in EQ_SUBS:
            en = en.replace(a, c)
        out.append(en)
open(f'/home/claude/{LANG}/chapters/{ch}.tex', 'w', encoding='utf-8').write('\n'.join(out))
extra = set(vi) - {b['id'] for b in d if b['tr']}
print(f"{ch}: translated {done}, untranslated {todo}" + (f", unknown ids {sorted(extra)}" if extra else ''))
print('\n'.join(problems) if problems else '  checks OK')
