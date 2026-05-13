from collections import defaultdict

grammar = defaultdict(list)

n = int(input("Number of productions: "))

print("Enter productions (A -> BC | d):")
for _ in range(n):
    left, right = input().split("->")
    grammar[left.strip()] = [p.strip().split() for p in right.split("|")]

start = input("Start symbol: ")

# FIRST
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

# FOLLOW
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
                        next_part = prod[i+1:]

                        temp = set()
                        if next_part:
                            for s in next_part:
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

# OUTPUT
print("\nFIRST Sets:")
for i in grammar:
    print(i, "=", FIRST(i))

print("\nFOLLOW Sets:")
for i in grammar:
    print(i, "=", follow[i])