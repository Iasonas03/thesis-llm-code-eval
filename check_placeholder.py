import json
for s in ['0.5b', '1.5b', '3b', '7b', '14b', '32b']:
    r = [json.loads(l) for l in open(f'runs/qwen2.5-coder_{s}_lcb_v6_raw.jsonl')]
    at = [x for x in r if x['platform'] == 'ATCODER']
    ph = [x for x in at if x['raw'].lstrip('`python\n').startswith('# YOUR CODE HERE')]
    no = [x for x in at if x not in ph]
    loops = lambda g: sum(x['completion_tokens'] >= 2000 for x in g)
    print(f"{s:5s} AtCoder={len(at)} | με placeholder: {len(ph):3d} (loops {loops(ph):2d}) | χωρίς: {len(no):3d} (loops {loops(no):2d})")
