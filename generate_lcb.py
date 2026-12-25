from openai import OpenAI
from lcb_runner.benchmarks.code_generation import load_code_generation_dataset
import json, time, argparse
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("--model",   default="qwen2.5-coder:1.5b")
ap.add_argument("--release", default="v6")
ap.add_argument("--limit",   type=int, default=None)
args = ap.parse_args()

MODEL   = args.model
RELEASE = args.release

client = OpenAI(
    base_url='http://localhost:11434/v1/',
    api_key='ollama',  # required but ignored
)

problems = load_code_generation_dataset(RELEASE)
limit = args.limit or len(problems)

out = Path("runs") / f"{MODEL.replace(':', '_')}_lcb_{RELEASE}_raw.jsonl"
out.parent.mkdir(exist_ok=True)

SYSTEM = "You are a helpful assistant."
INSTR = "You will be given a question (problem specification) and will generate a correct Python program that matches the specification and passes all tests. You will NOT return anything except for the program."
FMT_STARTER = "You will use the following starter code to write the solution to the problem and enclose your code within delimiters."
FMT_STDIN = "Read the inputs from stdin solve the problem and write the answer to stdout (do not directly test on the sample inputs). Enclose your code within delimiters as follows. Ensure that when the python program runs, it reads the inputs, runs the algorithm and writes output to STDOUT."

def build_prompt(p):
    prompt = f"{INSTR}\n\nQuestion: {p.question_content}\n\n"
    if p.starter_code:
        prompt += f"{FMT_STARTER}\n```python\n{p.starter_code}\n```\n\n"
    else:
        prompt += f"{FMT_STDIN}\n```python\n# YOUR CODE HERE\n```\n\n"
    return prompt

with out.open("w") as f:   
    
    for p in problems[:limit]:

        t0 = time.time()
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    'role': 'system',
                    'content': SYSTEM,
                },
                {
                    'role': 'user',
                    'content': build_prompt(p),
                },
            ],
            model = MODEL,
            temperature = 0,    # ← greedy
            max_tokens = 2000,
            top_p = 0.95,
        )

        rec = {
            "question_id": p.question_id,
            "platform": p.platform.name,
            "difficulty": p.difficulty.name,
            "model": MODEL,
            "raw": chat_completion.choices[0].message.content,
            "seconds": round(time.time() - t0, 1),
            "completion_tokens": chat_completion.usage.completion_tokens,
        }
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")   # μία γραμμή JSON ανά πρόβλημα
        f.flush()
        print(p.question_id, rec["seconds"], "s", rec["completion_tokens"], "tokens")        