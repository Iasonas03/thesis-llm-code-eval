import json, glob

for f in sorted(glob.glob("runs/*_samples_eval_results.json")):
    d = json.load(open(f))["eval"]
    base = sum(r[0]["base_status"] == "pass" for r in d.values()) / len(d)
    plus = sum(r[0]["base_status"] == "pass" and r[0]["plus_status"] == "pass" for r in d.values()) / len(d)
    name = f.split("/")[-1].replace("_samples_eval_results.json", "")
    print(f"{name:55} base={base*100:5.1f}  plus={plus*100:5.1f}")