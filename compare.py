import json, glob

# Βρίσκουμε τα δύο αρχεία αποτελεσμάτων (ό,τι τελειώνει σε _eval_results.json)
phase1_file = glob.glob("evalplus_results/humaneval/*_eval_results.json")[0]
ours_file = "runs/qwen2.5-coder_1.5b_humaneval_samples_eval_results.json"
print("Φάση 1:", phase1_file)
print("Δικό μας:", ours_file)

def load(path):
    data = json.load(open(path))
    # για κάθε πρόβλημα κρατάμε: (base_status, plus_status, solution)
    res = {}
    for task_id, results in data["eval"].items():
        r = results[0]                     # greedy → ένα δείγμα ανά πρόβλημα
        res[task_id] = (r["base_status"], r["plus_status"], r["solution"])
    return res

p1 = load(phase1_file)
us = load(ours_file)

diff = [t for t in p1 if p1[t][:2] != us[t][:2]]    # σύγκριση μόνο των status
print(f"\nΔιαφέρουν {len(diff)} προβλήματα:\n")
for t in diff:
    print(f"{t:16}  Φάση 1: base={p1[t][0]:4} plus={p1[t][1]:4}   |   Δικό μας: base={us[t][0]:4} plus={us[t][1]:4}")