from openai import OpenAI
from evalplus.data import get_human_eval_plus

client = OpenAI(
    base_url='http://localhost:11434/v1/',
    api_key='ollama',  # required but ignored
)

# 1. Πρώτα το πρόβλημα
problems = get_human_eval_plus() 
first = problems["HumanEval/0"]

# 2. Τυλίγουμε το prompt με την οδηγία του EvalPlus
message = (
    "Please provide a self-contained Python script that solves the following problem "
    "in a markdown code block:\n```\n" + first["prompt"].strip() + "\n```\n"
)

# 3. Μετά το στέλνουμε στο μοντέλο
chat_completion = client.chat.completions.create(
    messages=[
        {
            'role': 'user',
            'content': message,
        }
    ],
    model='qwen2.5-coder:1.5b',
    temperature = 0,    # ← greedy
)

print("----- ΠΡΟΒΛΗΜΑ:", first["task_id"], "-----")
print(first["prompt"])
print("----- ΑΠΑΝΤΗΣΗ ΜΟΝΤΕΛΟΥ -----")
print(chat_completion.choices[0].message.content)