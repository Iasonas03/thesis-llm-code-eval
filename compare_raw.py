import json, glob

DIFF = ["HumanEval/37", "HumanEval/65", "HumanEval/89", "HumanEval/117", "HumanEval/118",
        "HumanEval/122", "HumanEval/128", "HumanEval/100", "HumanEval/141",
        "HumanEval/148", "HumanEval/161"]

def load_jsonl(path, key):
    return {json.loads(l)["task_id"]: json.loads(l)[key] for l in open(path)}

p1_raw = load_jsonl(glob.glob("evalplus_results/humaneval/*.raw.jsonl")[0], "solution")
us_raw = load_jsonl("runs/qwen2.5-coder_1.5b_humaneval_raw.jsonl", "raw")

for t in DIFF:
    same = p1_raw[t].strip() == us_raw[t].strip()
    print(f"{t:16} ωμή απάντηση: {'ΙΔΙΑ' if same else 'ΔΙΑΦΟΡΕΤΙΚΗ'}")

# Δείξε δίπλα-δίπλα το πρώτο
t = DIFF[0]
print("\n" + "=" * 30, t, "— ΦΑΣΗ 1 (ωμή)", "=" * 30)
print(p1_raw[t])
print("\n" + "=" * 30, t, "— ΔΙΚΟ ΜΑΣ (ωμή)", "=" * 30)
print(us_raw[t])

"""
Το load_jsonl φτιάχνει dictionary task_id → απάντηση. 
Είναι το ίδιο μοτίβο με το make_samples.py
Στο raw αρχείο της Φάσης 1 το πεδίο λέγεται "solution"
η συνάρτηση παίρνει το κλειδί ως παράμετρο
"""