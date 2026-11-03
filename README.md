# Αξιολόγηση Μεγάλων Γλωσσικών Μοντέλων σε Ανάπτυξη Λογισμικού

Διπλωματική εργασία — ΕΛΜΕΠΑ, Τμήμα ΗΜΜΥ (2026-27)

Αξιολόγηση open-weight LLMs διαφορετικού μεγέθους σε ανάπτυξη κώδικα,
debugging και testing (LiveCodeBench, HumanEval+/MBPP+), με μελέτη
κλιμάκωσης, quantization και ταξινομία σφαλμάτων.

## Περιβάλλον
- WSL2 (Ubuntu), Python 3.14
- Ollama (τοπικά μοντέλα), EvalPlus 0.3.1

## Πρώτο πείραμα
    ollama serve    # σε ξεχωριστό παράθυρο
    source .venv/bin/activate
    evalplus.evaluate --model "qwen2.5-coder:1.5b" --dataset humaneval \
      --backend openai --base-url http://localhost:11434/v1 --greedy
