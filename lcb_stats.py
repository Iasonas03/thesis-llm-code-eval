import json, argparse
from collections import Counter, defaultdict

ap = argparse.ArgumentParser()
ap.add_argument("--model", default="qwen2.5-coder:1.5b")
ap.add_argument("--release", default="v6")
args = ap.parse_args()

name = args.model.replace(":", "_")
path = f"runs/{name}_lcb_{args.release}_samples_codegeneration_output_eval_all.json"
data = json.load(open(path))

LABELS = {-2: "wrong_answer", -3: "timeout", -4: "runtime_error"}
by_group = defaultdict(lambda: [0, 0])          # (πέρασαν, σύνολο)
errors = Counter()

for x in data:
    ok = x["graded_list"][0]
    for key in (x["difficulty"], x["platform"], "ALL"):
        by_group[key][0] += ok
        by_group[key][1] += 1
    if not ok:
        meta = json.loads(x["metadata"][0]) if x.get("metadata") else {}
        errors[LABELS.get(meta.get("error_code"), f"other({meta.get('error_code')})")] += 1

print(f"== {args.model} · LCB {args.release} ==")
for key in ("easy", "medium", "hard", "atcoder", "leetcode", "ALL"):
    if key in by_group:
        p, n = by_group[key]
        print(f"{key:10s} {p:3d}/{n:3d} = {100*p/n:5.1f}%")
print("αποτυχίες:", dict(errors))

# --- από το raw: degeneration και template echo ---
raw_path = f"runs/{name}_lcb_{args.release}_raw.jsonl"
raws = [json.loads(l) for l in open(raw_path)]
truncated = [r["question_id"] for r in raws if r["completion_tokens"] >= 2000]
echo = [r["question_id"] for r in raws
        if r["raw"].strip().replace("```python", "").replace("```", "").strip() == "# YOUR CODE HERE"]
print(f"κομμένα στα 2000 (degeneration): {len(truncated)}", truncated)
print(f"template echo: {len(echo)}", echo)