from evalplus.data import get_human_eval_plus

problems = get_human_eval_plus() 

print("Πλήθος προβλημάτων: ", len(problems))

first = problems["HumanEval/0"]
print("Κλειδιά: ", list(first.keys()))
print("Entry point: ", first["entry_point"])
print("-----PROMPT---------")
print(first["prompt"])

#get_human_eval_plus(): φορτώνει όλα τα προβλήματα.
# Την πρώτη φορά μπορεί να κατεβάσει το dataset, οπότε 
# θέλει λίγα δευτερόλεπτα.

#len(problems): πόσα κλειδιά έχει το dictionary, δηλαδή 
# πόσα προβλήματα. Πρέπει να βγει 164.

#problems["HumanEval/0"]: παίρνεις ένα πρόβλημα με βάση 
#το κλειδί του.

#.keys(): τι πεδία έχει: task_id, prompt, entry_point, 
# canonical_solution, base_input, plus_input, 
# όπως στο Note του cli.md.

#first["prompt"]: αυτό που θα στέλνεις στο μοντέλο,
# δηλαδή υπογραφή συνάρτησης και docstring.