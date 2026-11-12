import json                                   # το ίδιο με step4.py
from collections import Counter               # Python docs: collections.Counter
from pathlib import Path                      # το ίδιο με step4.py
from evalplus.data import get_human_eval_plus # το ίδιο με step2.py
from parse import extract_code                # η ΔΙΚΗ σου συνάρτηση από το parse.py

MODEL = "qwen2.5-coder:1.5b"
name = MODEL.replace(":", "_")                # το ίδιο κόλπο με το step4.py (χωρίς «:»)

raw_path = Path("runs") / f"{name}_humaneval_raw.jsonl"       # ό,τι έγραψε το step4.py
out_path = Path("runs") / f"{name}_humaneval_samples.jsonl"   # αυτό που θα διαβάσει το EvalPlus

problems = get_human_eval_plus()              # για το entry_point κάθε προβλήματος
counts = Counter()                            # μετρητής: πόσες φορές βγήκε κάθε status

with open(raw_path) as fin, open(out_path, "w") as fout:
    for line in fin:                                          # όπως το τεστ στο parse.py
        r = json.loads(line)
        ep = problems[r["task_id"]]["entry_point"]
        code, status = extract_code(r["raw"], ep)

        sample = {                                            # cli.md → «Expected Schema»
            "task_id": r["task_id"],
            "solution": code,                                 # ολόκληρος ο κώδικας → «solution»
            "parse_status": status,                           # δικό μας πεδίο, για το RQ3
        }
        fout.write(json.dumps(sample, ensure_ascii=False) + "\n")   # όπως στο step4.py
        counts[status] += 1

print("Γράφτηκαν", sum(counts.values()), "λύσεις στο", out_path)
for status, n in counts.most_common():
    print(f"  {status}: {n}")