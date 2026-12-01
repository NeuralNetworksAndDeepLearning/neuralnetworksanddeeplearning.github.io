"""show.py CH START [BUDGET] : print translatable blocks of chapter CH from id START, up to BUDGET chars."""
import json, sys
ch, start = sys.argv[1], int(sys.argv[2]); budget = int(sys.argv[3]) if len(sys.argv) > 3 else 16000
d = json.load(open(f'/home/claude/work/{ch}.json'))
used = 0; last = None
for b in d:
    if b['id'] < start or not b['tr']: continue
    if used and used + len(b['en']) > budget: break
    print(f"@@@ {b['id']}\n{b['en']}"); used += len(b['en']); last = b['id']
rest = [b['id'] for b in d if b['tr'] and b['id'] > (last if last is not None else start)]
print(f"=== shown up to {last}; next start: {rest[0] if rest else 'DONE'}; remaining blocks {len(rest)}, chars {sum(len(d[i]['en']) for i in rest)}")
