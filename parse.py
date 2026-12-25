import re

def extract_code(raw: str, entry_point: str | None = None) -> tuple[str, str]:
    # επιστρέφει (κώδικας, status)

    # 1. Βρες όλα τα code blocks
    blocks = re.findall(r"```(?:python)?\n(.*?)```", raw, re.DOTALL)

    # 2. Κανένα block → όλο το κείμενο ως έχει
    if len(blocks) == 0:
        code, status = raw, "no_block"

    # 3. Ακριβώς ένα block → αυτό
    elif len(blocks) == 1:
        code, status = blocks[0], "one_block"

    # 4. Πολλά blocks → αυτό που έχει τη συνάρτηση
    else:
        code, status = (blocks[0] if entry_point else blocks[-1]), "multi_block"
        if entry_point:
            for b in blocks:
                if f"def {entry_point}" in b:
                    code = b
                    break

    # 5. ΝΕΟ: η γλώσσα σε δική της γραμμή ("```\npython\n") → τη βγάζουμε
    first, _, rest = code.partition("\n")
    if first.strip().lower() in ("python", "py", "python3") and rest:
        code = rest
        status = "lang_line"

    # 6. Υπάρχει η συνάρτηση που ζητήθηκε;
    if entry_point and f"def {entry_point}" not in code:
        status = "missing_entry_point"

    # 7. ΝΕΟ: είναι έγκυρη Python;
    try:
        compile(code, "<solution>", "exec")
    except SyntaxError:
        status = "syntax_error"

    return code, status


if __name__ == "__main__":
    import json
    from evalplus.data import get_human_eval_plus
    problems = get_human_eval_plus()

    for line in open("runs/qwen2.5-coder_1.5b_humaneval_raw.jsonl"):
        r = json.loads(line)
        ep = problems[r["task_id"]]["entry_point"]
        code, status = extract_code(r["raw"], ep)
        print(r["task_id"], status, len(code), "χαρακτήρες")