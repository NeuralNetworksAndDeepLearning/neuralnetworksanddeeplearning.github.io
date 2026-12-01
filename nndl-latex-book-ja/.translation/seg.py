"""Split a chapter .tex into blocks; mark which need translation."""
import re, json, sys, os
ENV_RE = r'\s*\\begin\{(lstlisting|equation\*?|align\*?)\}'
def split_blocks(text):
    lines = text.split('\n')
    blocks, cur, env = [], [], None
    for ln in lines:
        if env:
            cur.append(ln)
            if re.search(r'\\end\{' + re.escape(env) + r'\}', ln):
                env = None
                blocks.append('\n'.join(cur)); cur = []
            continue
        m = re.match(ENV_RE, ln)
        if m:
            if cur: blocks.append('\n'.join(cur)); cur = []
            env = m.group(1); cur.append(ln)
            if re.search(r'\\end\{' + re.escape(env) + r'\}', ln):
                env = None; blocks.append('\n'.join(cur)); cur = []
            continue
        if ln.strip() == '':
            if cur: blocks.append('\n'.join(cur)); cur = []
            blocks.append('')
        else:
            cur.append(ln)
    if cur: blocks.append('\n'.join(cur))
    return blocks

STRIP_ARGS = r'\\(begin|end|label|hypertarget|hyperlink|href|url|ref|eqref|color|textcolor|colorbox|vspace|hspace|fontsize|def|newgeometry|nndlimg|nndlfig|nndltikz|nndldiagram|parbox|thispagestyle|setlength|includegraphics)(\[[^\]]*\])?\{[^{}]*\}(\{[0-9.a-z]*pt\})?'
def needs_translation(b):
    s = b.strip()
    if not s: return False
    if re.match(ENV_RE, s): return False
    lines = [l for l in s.split('\n') if not l.strip().startswith('%')]
    if not lines: return False
    t = '\n'.join(lines)
    t = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]|\$[^$]*\$', ' ', t, flags=re.S)
    t = re.sub(STRIP_ARGS, ' ', t)
    t = re.sub(r'\\[a-zA-Z]+', ' ', t)
    t = re.sub(r'\[[^\]]*\]', ' ', t)
    return bool(re.search(r'[A-Za-z]{2,}', t))

if __name__ == '__main__':
    src = sys.argv[1]
    text = open(src, encoding='utf-8').read()
    blocks = split_blocks(text)
    assert '\n'.join(blocks) == text, 'round-trip failed'
    out = [{'id': i, 'tr': needs_translation(b), 'en': b} for i, b in enumerate(blocks)]
    json.dump(out, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    n = sum(1 for o in out if o['tr']); c = sum(len(o['en']) for o in out if o['tr'])
    print(f"{os.path.basename(src)}: {len(blocks)} blocks, {n} to translate, {c} chars")
