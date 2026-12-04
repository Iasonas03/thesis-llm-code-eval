from openai import OpenAI
from evalplus.data import get_human_eval_plus
import json, sys, time
from pathlib import Path

MODEL = "qwen2.5-coder:1.5b"                     #1. ορίζουμε το MODEL

client = OpenAI(
    base_url='http://localhost:11434/v1/',
    api_key='ollama',  # required but ignored
)

# 1. Πρώτα το πρόβλημα
problems = get_human_eval_plus() 
limit = int(sys.argv[1]) if len(sys.argv) > 1 else 5

out = Path("runs") / f"{MODEL.replace(':', '_')}_humaneval_raw.jsonl"		#2. jsonl με L
out.parent.mkdir(exist_ok=True)

# 3. το παλιό «message = (... first[...])» φεύγει από εδώ, πάει μέσα στο loop
with out.open("w") as f:                                   # άνοιξε το αρχείο μία φορά
    for i, (task_id, problem) in enumerate(problems.items()):
        if i >= limit:                                     # σταμάτα μετά από 'limit' προβλήματα
            break

        message = (
            "Please provide a self-contained Python script that solves the following problem "
            "in a markdown code block:" + f"\n```python\n{problem['prompt'].strip()}\n```"
        )

        t0 = time.time()
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    'role': 'system',
                    'content': "You are a helpful assistant good at coding.",
                },
                {
                    'role': 'user',
                    'content': message,
                },
            ],
            model = MODEL,
            temperature = 0,    # ← greedy
            max_tokens = 768,
            top_p = 0.95,
        )

        rec = {
            "task_id": task_id,
            "model": MODEL,
            "raw": chat_completion.choices[0].message.content,
            "seconds": round(time.time() - t0, 1),
            "completion_tokens": chat_completion.usage.completion_tokens,
        }
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")   # μία γραμμή JSON ανά πρόβλημα
        f.flush()
        print(task_id, rec["seconds"], "s", rec["completion_tokens"], "tokens")        