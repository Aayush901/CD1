from collections import defaultdict

# ---------- INPUT ----------
grammar = defaultdict(list)

n = int(input("No. of productions: "))
print("Enter productions (A -> aB | ε):")

for _ in range(n):
    left, right = input().split("->")
    grammar[left.strip()] = [p.strip().split() for p in right.split("|")]

start = input("Start symbol: ")

# ---------- FIRST ----------
first = defaultdict(set)

def FIRST(X):
    if X not in grammar:
        return {X}

    for prod in grammar[X]:
        for s in prod:
            f = FIRST(s)
            first[X] |= (f - {'ε'})
            if 'ε' not in f:
                break
        else:
            first[X].add('ε')
    return first[X]

# ---------- FOLLOW ----------
follow = defaultdict(set)
follow[start].add('$')

def FOLLOW():
    changed = True
    while changed:
        changed = False
        for A in grammar:
            for prod in grammar[A]:
                for i, B in enumerate(prod):
                    if B in grammar:
                        nxt = prod[i+1:]

                        temp = set()
                        if nxt:
                            for s in nxt:
                                temp |= FIRST(s) - {'ε'}
                                if 'ε' not in FIRST(s):
                                    break
                            else:
                                temp.add('ε')
                        else:
                            temp = {'ε'}

                        old = len(follow[B])
                        follow[B] |= temp - {'ε'}
                        if 'ε' in temp:
                            follow[B] |= follow[A]

                        if len(follow[B]) > old:
                            changed = True

FOLLOW()

# ---------- PARSING TABLE ----------
table = {}

for A in grammar:
    for prod in grammar[A]:

        fset = set()
        for s in prod:
            if s in grammar:
                fset |= FIRST(s) - {'ε'}
                if 'ε' not in FIRST(s):
                    break
            else:
                fset.add(s)
                break
        else:
            fset.add('ε')

        for t in fset - {'ε'}:
            table[(A, t)] = prod

        if 'ε' in fset:
            for t in follow[A]:
                table[(A, t)] = prod

# ---------- DISPLAY ----------
print("\nGRAMMAR:")
for A in grammar:
    for p in grammar[A]:
        print(A, "->", " ".join(p))

print("\nFIRST:")
for i in grammar:
    print(i, FIRST(i))

print("\nFOLLOW:")
for i in grammar:
    print(i, follow[i])

print("\nPARSING TABLE:")
for k, v in table.items():
    print(k, "->", v)

# ---------- PARSING ----------
inp = input("\nEnter input string (space separated): ").split() + ['$']
stack = ['$', start]

print("\nSTACK\tINPUT\tACTION")

i = 0
while stack:
    top = stack.pop()
    cur = inp[i]

    print(stack, inp[i:], top)

    if top not in grammar:
        if top == cur:
            i += 1
        else:
            print("Rejected ❌")
            break
    else:
        if (top, cur) not in table:
            print("Rejected ❌")
            break

        prod = table[(top, cur)]

        if prod != ['ε']:
            for s in reversed(prod):
                stack.append(s)

    if top == '$':
        print("Accepted ✅")
        break