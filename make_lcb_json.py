import json, re, argparse
from collections import Counter
from pathlib import Path
from lcb_runner.benchmarks.code_generation import load_code_generation_dataset
from parse import extract_code

ap = argparse.ArgumentParser()
ap.add_argument("--model", default="qwen2.5-coder:1.5b")
ap.add_argument("--release", default="v6")
args = ap.parse_args()

name = args.model.replace(":", "_")
raw_path = Path("runs") / f"{name}_lcb_{args.release}_raw.jsonl"
out_path = Path("runs") / f"{name}_lcb_{args.release}_samples.json"

problems = {p.question_id: p for p in load_code_generation_dataset(args.release)}
raws = {r["question_id"]: r for r in map(json.loads, raw_path.open())}

samples, statuses = [], Counter()
for qid, p in problems.items():
    if qid not in raws:                       # δεν τρέξαμε αυτό το πρόβλημα (π.χ. --limit)
        code, status = "", "missing"
    else:
        m = re.search(r"def (\w+)", p.starter_code)   # LeetCode: όνομα μεθόδου · AtCoder: None
        ep = m.group(1) if m else None
        code, status = extract_code(raws[qid]["raw"], ep)
    statuses[status] += 1
    samples.append({"question_id": qid, "code_list": [code], "parse_status": status})

json.dump(samples, out_path.open("w"), indent=2)
print(statuses)
print("->", out_path)