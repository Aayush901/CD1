# Predictive Parsing Table (Short but Full Output)

prod = {
    ('S','a'): 'S->A',
    ('S','b'): 'S->A',
    ('S','c'): 'S->A',
    ('S','d'): 'S->A',

    ('A','a'): 'A->Bb',
    ('A','b'): 'A->Bb',
    ('A','c'): 'A->Cd',
    ('A','d'): 'A->Cd',

    ('B','a'): 'B->aB',
    ('B','b'): 'B->@',
    ('B','$'): 'B->@',

    ('C','c'): 'C->Cc',
    ('C','d'): 'C->@',
    ('C','$'): 'C->@'
}

rows = ['S','A','B','C']
cols = ['a','b','c','d','$']

# Grammar display
print("The following grammar is used:\n")
grammar = [
    "S -> A",
    "A -> Bb",
    "A -> Cd",
    "B -> aB",
    "B -> @",
    "C -> Cc",
    "C -> @"
]

for g in grammar:
    print(g)

# Table header
print("\nPredictive Parsing Table\n")

print(f"{'':<10}", end="")
for c in cols:
    print(f"{c:<10}", end="")
print()

print("-"*60)

# Table printing
for r in rows:
    print(f"{r:<10}", end="")
    for c in cols:
        print(f"{prod.get((r,c),' '):<10}", end="")
    print("\n" + "-"*60)