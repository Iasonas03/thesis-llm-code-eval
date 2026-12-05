"""
McNemar (ακριβές) ανάμεσα σε δύο μοντέλα/συνθήκες στα ίδια προβλήματα.
Παράδειγμα: python mcnemar.py --a qwen2.5-coder:0.5b --b qwen2.5-coder:0.5b-instruct-fp16 --dataset humaneval --metric plus
"""
import json, argparse
from math import comb

def load(model, dataset, metric):
    name = model.replace(":", "_")
    d = json.load(open(f"runs/{name}_{dataset}_samples_eval_results.json"))["eval"]
    out = {}
    for task_id, results in d.items():
        r = results[0]
        if metric == "base":
            out[task_id] = r["base_status"] == "pass"
        else:   # plus = πέρασε τα αρχικά ΚΑΙ τα επιπλέον tests (όπως μετράει το EvalPlus)
            out[task_id] = r["base_status"] == "pass" and r["plus_status"] == "pass"
    return out

def mcnemar_exact(b, c):
    # Αν δεν υπάρχει διαφορά, κάθε διαφωνία είναι κέρμα πιθανοτήτων 50-50.
    # p = πιθανότητα να δούμε τόσο άνισο μοίρασμα (ή πιο άνισο) και προς τις δύο μεριές.
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(comb(n, i) for i in range(k + 1)) / 2**n
    return min(1.0, 2 * tail)

ap = argparse.ArgumentParser()
ap.add_argument("--a", required = True)
ap.add_argument("--b", required = True)
ap.add_argument("--dataset", default = "humaneval", choices = ["humaneval", "mbpp"])
ap.add_argument("--metric", default = "plus", choices = ["base", "plus"])
args = ap.parse_args()

A = load(args.a, args.dataset, args.metric)
B = load(args.b, args.dataset, args.metric)

both    = sum(A[t] and B[t]         for t in A)
only_a  = sum(A[t] and not B[t]     for t in A)
only_b  = sum(B[t] and not A[t]     for t in A)
neither = sum(not A[t] and not B[t] for t in A)
p = mcnemar_exact(only_a, only_b)

print(f"{args.dataset} ({args.metric}) | A={args.a}  B={args.b}")
print(f"  pass@1: A={sum(A.values())/len(A):.3f}  B={sum(B.values())/len(B):.3f}")
print(f"  και τα δύο: {both} | μόνο A: {only_a} | μόνο B: {only_b} | κανένα: {neither}")
print(f"  p = {p:.3f}  →  {'ΣΗΜΑΝΤΙΚΗ διαφορά' if p < 0.05 else 'όχι σημαντική διαφορά'}")