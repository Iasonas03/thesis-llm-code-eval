# Σημειώσεις σφαλμάτων (για RQ3 / RQ5)

Μοντέλο: qwen2.5-coder:1.5b (Q4_K_M), greedy, prompt ίδιο με EvalPlus.

## Format / όνομα συνάρτησης

| Πρόβλημα | Ζητήθηκε | Έγραψε | Αιτία | Κατηγορία |
|---|---|---|---|---|
| Mbpp/233 | `lateralsuface_cylinder` | `lateralsurface_cylinder` | ορθογραφικό λάθος στο benchmark· ο κώδικας είναι σωστός (2πrh) → false negative | Όνομα — λάθος benchmark (RQ5) |
| Mbpp/237 | `check_occurences` | `check_occurrences` | ορθογραφικό λάθος στο benchmark· επιπλέον και λάθος λογική | Όνομα — λάθος benchmark (RQ5) |
| Mbpp/429 | `and_tuples` | `assert_and_tuples` | «κόλλησε» το `assert` του παραδείγματος στο όνομα | Όνομα — παρανάγνωση prompt |

## Λογική

| Πρόβλημα | Τι έκανε λάθος | Κατηγορία |
|---|---|---|
| HumanEval/37 | `even_indices[i]` αντί για `even_indices[i//2]` (μόνο στο «prompt B») | Indexing |
| Mbpp/4 | `heapq.nlargest(...)[::-1]`: αναποδογυρίζει ήδη ταξινομημένη λίστα· το σχόλιο λέει «descending» | Λάθος σειρά / αντίφαση σχολίου-κώδικα |
| Mbpp/429 | `x - y` αντί για `x & y` | Λάθος τελεστής |

## Άλλες παρατηρήσεις

- HumanEval/0: `numbers.sort()` αλλάζει τη λίστα του χρήστη → περνά τα tests, αλλά έχει παρενέργεια.
- HumanEval/100: `timeout` στο δικό μας τρέξιμο, `fail` στο EvalPlus (ίδια απάντηση) → τα timeouts εξαρτώνται από το φορτίο.
- MBPP: το μοντέλο συχνά προσθέτει δικά του `assert` στο τέλος (π.χ. Mbpp/4, 237, 429). Αν το assert είναι λάθος, σκάει ο κώδικας → διαφορά δικού μας parser vs `evalplus.sanitize`.