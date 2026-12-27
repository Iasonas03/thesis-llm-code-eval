import json, sys
from collections import Counter
for s in sys.argv[1:]:
    print('######', s)
    for l in open(f'runs/qwen2.5-coder_{s}_lcb_v6_raw.jsonl'):
        x = json.loads(l)
        if x['completion_tokens'] < 2000:
            continue
        raw = x['raw']
        lines = [t for t in raw.splitlines() if t.strip()]
        top, n = Counter(lines).most_common(1)[0]
        print(f"{x['question_id']:10s} {x['difficulty']:6s} γραμμές={len(lines):4d} συχνότερη={n:3d}x  αρχή={repr(raw[:40])}")
        print('    συχνότερη γραμμή:', repr(top[:70]))
        print('    τέλος:', repr(raw[-150:]))
